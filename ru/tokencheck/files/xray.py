import json, glob, os, datetime as dt
from collections import Counter

def read_price(model):
    """Чтение кэша относительно входа, прайс Anthropic на 24.12.2026."""
    if any(k in model for k in ("fable-5-1", "fable-5-2", "mythos-5-1", "mythos-5-2")):
        return 0.025
    return 0.05 if any(k in model for k in ("opus-5-5", "opus-5-6", "sonnet-5-5", "sonnet-5-6")) else 0.1

start = dt.datetime.now() - dt.timedelta(days=30)
since = start.date().isoformat()
calls, out_chars, pauses, misses = Counter(), Counter(), Counter(), Counter()
images, seen, tok, eq = 0, set(), Counter(), Counter()
bucket = lambda g: "<5 мин" if g < 5 else "5-60 мин" if g < 60 else ">1 часа"
for f in glob.glob(os.path.expanduser("~/.claude/projects/**/*.jsonl"), recursive=True):
    if "/subagents/" in f.replace("\\", "/") or os.path.getmtime(f) < start.timestamp() - 86400:
        continue
    names, prev = {}, None
    for line in open(f, errors="ignore"):
        try:
            e = json.loads(line)
            m, ts = e["message"], e["timestamp"]
        except Exception:
            continue
        if e.get("entrypoint") == "sdk-cli":  # автозапуски claude -p не считаем
            break
        if ts[:10] < since or not isinstance(m, dict):
            continue
        for b in m.get("content") if isinstance(m.get("content"), list) else []:
            key = (b.get("type"), b.get("id") or b.get("tool_use_id")) if isinstance(b, dict) else None
            if not key or key[1] and key in seen:  # копии после resume и fork считаем один раз
                continue
            if key[1]:
                seen.add(key)
            if b.get("type") == "tool_use":  # какой тул вызван
                names[b.get("id")] = b.get("name", "?")
                calls[b.get("name", "?")] += 1
            elif b.get("type") == "tool_result":  # сколько он вернул в контекст
                c = b.get("content")
                if isinstance(c, list):
                    images += sum(isinstance(i, dict) and i.get("type") == "image" for i in c)
                    c = "".join(i.get("text", "") for i in c if isinstance(i, dict))
                out_chars[names.get(b.get("tool_use_id"), "?")] += len(c or "")
            elif b.get("type") == "image":
                images += 1
        u = m.get("usage")
        if not isinstance(u, dict) or m.get("id") in seen:
            continue
        seen.add(m.get("id"))
        for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
            tok[k] += u.get(k, 0)
        read = read_price(m.get("model", ""))
        w = u.get("cache_creation") or {"ephemeral_5m_input_tokens": u.get("cache_creation_input_tokens", 0)}
        eq["out"] += 5 * u.get("output_tokens", 0)
        eq["all"] += (5 * u.get("output_tokens", 0) + u.get("input_tokens", 0)
                      + 1.25 * w.get("ephemeral_5m_input_tokens", 0) + 2 * w.get("ephemeral_1h_input_tokens", 0)
                      + read * u.get("cache_read_input_tokens", 0))
        t = u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
        now = dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if prev and t > 30_000:  # промах кэша: больше половины контекста записано заново
            g = bucket((now - prev).total_seconds() / 60)
            pauses[g] += 1
            misses[g] += u.get("cache_creation_input_tokens", 0) > t / 2
        prev = now

print("Промахи кэша по длине паузы перед ходом:")
for g in ("<5 мин", "5-60 мин", ">1 часа"):
    print(f"  {g:9} ходов {pauses[g]:6}  промахов {misses[g]:5}")
total = sum(tok.values())
print(f"Выход модели: {100*tok['output_tokens']/total:.1f}% токенов,"
      f" по ценам API примерно {100*eq['out']/eq['all']:.0f}% расхода")
print(f"Картинок и скриншотов в контексте: {images}")
print("Кто больше всех пишет в контекст (тыс. символов, вызовов):")
for n, c in out_chars.most_common(10):
    print(f"  {n:45} {c/1000:8.0f} {calls[n]:6}")
print(f"Все вызванные тулы за 30 дней ({len(calls)}), с числом вызовов:")
print(", ".join(f"{n} {c}" for n, c in calls.most_common()))
print("Чего нет в списке, но есть в /context, кандидат на проверку."
      " Скиллы видны здесь как Skill, субагенты как Agent, хуки и правила не видны.")
