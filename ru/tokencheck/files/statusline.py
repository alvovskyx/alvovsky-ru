#!/usr/bin/env python3
# строка статуса: размер контекста и расход недельного лимита
import json, sys
d = json.load(sys.stdin)
u = (d.get("context_window") or {}).get("current_usage") or {}
ctx = sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
week = ((d.get("rate_limits") or {}).get("seven_day") or {}).get("used_percentage")
print(f"контекст {ctx // 1000}k" + (f" · неделя {week:.0f}%" if week is not None else ""))
