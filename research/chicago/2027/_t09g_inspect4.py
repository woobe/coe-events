#!/usr/bin/env python3
"""T09g step 5: wrong_room detail provenance scan + idx154 excluded-record fields."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

parts = [load(os.path.join(BASE, f"photo-verdicts.part{i}.json")) for i in range(1, 6)]

carousel = other_wr = 0
for d in parts:
    for slug, vd in d.items():
        for e in vd.get("excluded", []):
            if e.get("reason") == "wrong_room":
                det = str(e.get("detail") or "").casefold()
                if "carousel" in det or "recommended rooms" in det or "recommended-rooms" in det:
                    carousel += 1
                else:
                    other_wr += 1
                    print("  wrong_room (no carousel marker):", slug, e.get("idx"), str(e.get("detail"))[:110])
print(f"wrong_room: carousel-provenance={carousel} other={other_wr}")

# idx 154 excluded record full field check
for d in parts:
    for slug, vd in d.items():
        for e in vd.get("excluded", []):
            if e.get("idx") == 154:
                print("idx154 record fields:")
                for k in sorted(e.keys()):
                    v = e[k]
                    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
                    print(f"  {k}: {s[:100]}{'...' if len(s) > 100 else ''}")

# 'other' reason records: confirm detail present
print("'other' records detail presence:")
for d in parts:
    for slug, vd in d.items():
        for e in vd.get("excluded", []):
            if e.get("reason") == "other":
                print(f"  {slug} idx={e.get('idx')} detail_len={len(str(e.get('detail') or ''))} observed_len={len(str(e.get('observed') or ''))}")