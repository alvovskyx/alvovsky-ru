import json, glob, os, statistics, datetime as dt
from collections import defaultdict

def read_price(model):
    """Чтение кэша относительно входа, прайс Anthropic на 24.12.2026."""
    if any(k in model for k in ("fable-5-1", "fable-5-2", "mythos-5-1", "mythos-5-2")):
        return 0.025
    return 0.05 if any(k in model for k in ("opus-5-5", "opus-5-6", "sonnet-5-5", "sonnet-5-6")) else 0.1

def price(u, model):
    """Чтение кэша, запись, выход в эквиваленте API: цены относительно токена входа."""
    read = read_price(model)
    w = u.get("cache_creation") or {"ephemeral_5m_input_tokens": u.get("cache_creation_input_tokens", 0)}
    write = w.get("ephemeral_5m_input_tokens", 0) * 1.25 + w.get("ephemeral_1h_input_tokens", 0) * 2
    # вход мимо кэша мал, относим его к записи
    return (u.get("cache_read_input_tokens", 0) * read, write + u.get("input_tokens", 0),
            u.get("output_tokens", 0) * 5)

W = defaultdict(lambda: {"starts": [], "ctx": [], "eq": [0, 0, 0], "sub": 0})
seen = set()
for f in glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True):
    sub = "/subagents/" in f.replace("\\", "/")
    first = True
    for line in open(f, errors="ignore"):
        if '"usage"' not in line:  # остальные строки не нужны, так в разы быстрее
            continue
        try:
            e = json.loads(line)
            m, ts = e.get("message", {}), e["timestamp"]
        except Exception:
            continue
        if e.get("entrypoint") == "sdk-cli":  # автозапуски claude -p не считаем
            break
        u = m.get("usage") if isinstance(m, dict) else None
        if not isinstance(u, dict):
            continue
        t = (u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
             + u.get("cache_read_input_tokens", 0))
        if t == 0:  # служебные ответы без токенов
            continue
        d = dt.date.fromisoformat(ts[:10])
        w = W[d - dt.timedelta(days=d.weekday())]  # неделя с понедельника
        if first and not sub:  # старт = первый ответ в файле, даже если он копия
            w["starts"].append(t)
        first = False
        if m.get("id") in seen:  # один ответ модели пишется несколькими строками
            continue
        seen.add(m.get("id"))
        eq = price(u, m.get("model", ""))
        if sub:
            w["sub"] += sum(eq)
            continue
        w["ctx"].append(t)
        w["eq"] = [a + b for a, b in zip(w["eq"], eq)]

print("неделя      сессий  ходов  старт  контекст  ход,экв  чтение/запись/выход,%  основная  субагенты  всего,экв")
for k in sorted(W):
    w = W[k]
    if w["ctx"]:
        eq = sum(w["eq"])
        parts = "/".join(f"{100*x/eq:.0f}" for x in w["eq"])
        print(f"{k}  {len(w['starts']):6} {len(w['ctx']):6} {statistics.median(w['starts'])/1e3:5.0f}k"
              f" {statistics.mean(w['ctx'])/1e3:7.0f}k {eq/len(w['ctx'])/1e3:7.0f}k {parts:>22}"
              f" {eq/1e6:8.0f}M {w['sub']/1e6:9.0f}M {(eq+w['sub'])/1e6:9.0f}M")
