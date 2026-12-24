// Claude Code log analyzer. Runs in the browser and in Node; reads local files only, no network calls.
// Units: API-price equivalent, 1 = one input token of the same model.
(function (root) {
  'use strict';
  var HOUR = 36e5, LONG = 150000;
  function readPrice(m) {
    if (/(fable|mythos)-5-[12]/.test(m)) return 0.025;
    return /(opus|sonnet)-5-[56]/.test(m) ? 0.05 : 0.1;
  }
  function median(a) {
    if (!a.length) return 0;
    var s = a.slice().sort(function (x, y) { return x - y; }), h = s.length >> 1;
    return s.length % 2 ? s[h] : (s[h - 1] + s[h]) / 2;
  }
  function monday(ts) {
    var d = new Date(ts.slice(0, 10) + 'T00:00:00Z');
    d.setUTCDate(d.getUTCDate() - (d.getUTCDay() + 6) % 7);
    return d.toISOString().slice(0, 10);
  }
  function Analyzer() {
    this.seen = new Set(); this.turns = []; this.starts = []; this.sub = []; this.out = {}; this.images = 0; this.files = 0;
  }
  // One file at a time: call the returned function per line.
  Analyzer.prototype.file = function (path) {
    var A = this, sub = /[\\/]subagents[\\/]/.test(path), first = true, prev = null, names = {}, stop = false;
    A.files++;
    return function (line) {
      if (stop || (line.indexOf('"usage"') < 0 && line.indexOf('"tool_result"') < 0)) return;
      var e; try { e = JSON.parse(line); } catch (x) { return; }
      if (e.entrypoint === 'sdk-cli') { stop = true; return; }   // automated `claude -p` runs have another profile
      var m = e.message, ts = e.timestamp;
      if (!m || typeof m !== 'object' || !ts) return;
      if (!sub && Array.isArray(m.content)) m.content.forEach(function (b) {
        if (!b || typeof b !== 'object') return;
        if (b.type === 'tool_use') { names[b.id] = b.name; return; }
        if (b.type !== 'tool_result' || A.seen.has('r' + b.tool_use_id)) return;
        A.seen.add('r' + b.tool_use_id);
        var n = 0, c = b.content;
        if (typeof c === 'string') n = c.length;
        else if (Array.isArray(c)) c.forEach(function (i) { if (i && i.type === 'image') A.images++; else if (i && i.text) n += i.text.length; });
        var k = names[b.tool_use_id] || '?', o = A.out[k] || (A.out[k] = { chars: 0, calls: 0 });
        o.chars += n; o.calls++;
      });
      var u = m.usage; if (!u || typeof u !== 'object') return;
      var cr = u.cache_read_input_tokens || 0, cw = u.cache_creation_input_tokens || 0, inp = u.input_tokens || 0, ctx = cr + cw + inp;
      if (!ctx) return;
      if (first && !sub) A.starts.push({ ts: ts, ctx: ctx });
      first = false;
      if (A.seen.has(m.id)) return;
      A.seen.add(m.id);
      var p = readPrice(m.model || ''), c2 = u.cache_creation || { ephemeral_5m_input_tokens: cw };
      var write = (c2.ephemeral_5m_input_tokens || 0) * 1.25 + (c2.ephemeral_1h_input_tokens || 0) * 2 + inp;
      var t = { ts: ts, ctx: ctx, read: cr * p, write: write, out: (u.output_tokens || 0) * 5, p: p, miss: 0, gap: 0 };
      if (sub) { A.sub.push({ ts: ts, eq: t.read + t.write + t.out }); return; }
      var now = Date.parse(ts);
      if (prev !== null) {
        t.gap = now - prev;
        // miss: more than half of the context was written again; overpay = write minus what a cached read would cost
        if (ctx > 30000 && cw > (cr + cw) / 2) t.miss = Math.max(0, write - (cw + inp) * p);
      }
      prev = now;
      A.turns.push(t);
    };
  };
  function sum(a, f) { return a.reduce(function (s, x) { return s + f(x); }, 0); }
  Analyzer.prototype.report = function (from, to) {
    var inR = function (x) { return (!from || x.ts.slice(0, 10) >= from) && (!to || x.ts.slice(0, 10) <= to); };
    var T = this.turns.filter(inR), S = this.starts.filter(inR), n = T.length;
    if (!n) return null;
    var read = sum(T, function (t) { return t.read; }), write = sum(T, function (t) { return t.write; }), out = sum(T, function (t) { return t.out; });
    var main = read + write + out, start = median(S.map(function (s) { return s.ctx; }));
    var pause = T.filter(function (t) { return t.gap > HOUR && t.ctx > 30000; });
    return {
      from: T.reduce(function (a, t) { return t.ts < a ? t.ts : a; }, T[0].ts).slice(0, 10), sessions: S.length, turns: n, start: start,
      ctx: sum(T, function (t) { return t.ctx; }) / n, turn: main / n, main: main, sub: sum(this.sub.filter(inR), function (s) { return s.eq; }),
      read: read / main, write: write / main, out: out / main,
      pauses: pause.length, pauseMiss: pause.filter(function (t) { return t.miss; }).length,
      // upper bounds, they overlap and do not add up
      leakPause: sum(pause, function (t) { return t.miss; }) / main,
      leakLong: sum(T, function (t) { return Math.max(0, t.ctx - LONG) * t.p; }) / main,
      leakStart: Math.max(0, start - 50000) * sum(T, function (t) { return t.p; }) / main,
      longShare: T.filter(function (t) { return t.ctx > LONG; }).length / n
    };
  };
  Analyzer.prototype.weeks = function () {
    var A = this, w = {};
    A.turns.forEach(function (t) { w[monday(t.ts)] = 1; });
    return Object.keys(w).sort().map(function (k) {
      var e = new Date(k + 'T00:00:00Z'); e.setUTCDate(e.getUTCDate() + 6);
      var r = A.report(k, e.toISOString().slice(0, 10)); r.week = k; return r;
    });
  };
  Analyzer.prototype.top = function (n) {
    var o = this.out;
    return Object.keys(o).map(function (k) { return { name: k, chars: o[k].chars, calls: o[k].calls }; }).sort(function (a, b) { return b.chars - a.chars; }).slice(0, n);
  };
  // Is /clear worth it? warm = one-off cost of a fresh session; saved = cheaper reads on every next turn.
  function clearOrStay(ctx, start, left, p) {
    var warm = start * 1.08, per = Math.max(0, ctx - start) * p;   // 65k for a 60k start, measured
    return { warm: warm, per: per, even: per ? Math.ceil(warm / per) : Infinity, net: per * left - warm };
  }
  var api = { Analyzer: Analyzer, clearOrStay: clearOrStay, readPrice: readPrice, median: median };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.TokenCheck = api;
})(this);
