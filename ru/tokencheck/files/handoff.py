#!/usr/bin/env python3
# UserPromptSubmit: когда контекст дорос до LIMIT, один раз просит модель записать хендофф
import json, os, sys, tempfile
LIMIT = 100_000
d = json.load(sys.stdin)
flag = os.path.join(tempfile.gettempdir(), "handoff-" + d["session_id"])
if os.path.exists(flag):
    sys.exit(0)
tok = 0
for line in open(d["transcript_path"], errors="ignore"):
    try:
        u = json.loads(line).get("message", {}).get("usage")
    except Exception:
        continue
    if isinstance(u, dict):
        tok = (u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
               + u.get("cache_read_input_tokens", 0))
if tok >= LIMIT:
    open(flag, "w").close()
    print(f"Контекст {tok // 1000}k. Закончи текущий шаг, запиши work/Handoff.md "
          "(цель, сделано, следующий шаг, пути, как проверить; до 40 строк) и предложи /clear, если задача закончена или впереди много ходов.")
