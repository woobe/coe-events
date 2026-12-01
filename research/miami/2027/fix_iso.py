#!/usr/bin/env python3
import json
from pathlib import Path

p = Path("communities.raw.json")
data = json.loads(p.read_text())
iso = {
    "Miami AI Hub": "2026-10-23",
    "AI Tinkerers Miami": "2026-11-20",
    "Refresh Miami": "2026-12-01",
    "hello_miami": "2026-11-05",
    "Purple Horizons — South Miami Tech Tuesday": "2026-12-01",
    "CryptoMondays Miami": "2026-11-16",
}
for rec in data:
    d = iso.get(rec["group_name"])
    if d:
        rec["evidence"]["observed_facts"] = rec["evidence"]["observed_facts"].rstrip() + f" Activity date (ISO): {d}."
p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
print("added iso dates")
