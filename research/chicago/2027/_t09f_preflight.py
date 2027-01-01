#!/usr/bin/env python3
"""T09f preflight: strict-decode all 36 batch-5 captures with PIL, verify
sha256 + bytes against the liveness manifest. Writes _t09f_preflight.json."""
import json, os, hashlib, sys

BASE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")
BATCH5 = [
    "logan-center-for-the-arts", "hotel-505-river-north",
    "harold-washington-library-center", "chicago-architecture-center",
    "dusable-black-history-museum", "the-wheeler-mansion",
    "two-thirty", "iit-event-services",
    "platform-conference-center-320-s-canal",
]

man = json.load(open(MANIFEST))
recs = [r for r in man["records"] if r["venue_slug"] in BATCH5]
recs.sort(key=lambda r: (BATCH5.index(r["venue_slug"]), r["idx"]))
print("records:", len(recs))

from PIL import Image
results = []
for r in recs:
    lp = os.path.join(BASE, r["local_path"])
    entry = {"idx": r["idx"], "venue_slug": r["venue_slug"], "local_path": r["local_path"],
             "sha256_manifest": r["sha256"], "bytes_manifest": r["bytes"],
             "content_type_manifest": r["content_type"]}
    if not os.path.exists(lp):
        entry["ok"] = False
        entry["error"] = "local file missing"
        results.append(entry)
        print(f"FAIL idx={r['idx']} {r['local_path']}: missing")
        continue
    raw = open(lp, "rb").read()
    entry["bytes_actual"] = len(raw)
    entry["sha256_actual"] = hashlib.sha256(raw).hexdigest()
    entry["bytes_ok"] = len(raw) == r["bytes"]
    entry["sha_ok"] = entry["sha256_actual"] == r["sha256"]
    try:
        im = Image.open(lp)
        im.load()  # strict decode
        entry["decode"] = "strict PIL decode OK"
        entry["format"] = im.format
        entry["size"] = list(im.size)
        entry["ok"] = True
    except Exception as e:
        entry["decode"] = f"DECODE FAIL: {type(e).__name__}: {e}"
        entry["ok"] = False
    results.append(entry)
    flag = "OK " if entry["ok"] else "FAIL"
    print(f"{flag} idx={r['idx']:3d} {r['venue_slug'][:32]:32s} {r['local_path']:28s} "
          f"bytes={entry.get('bytes_actual')}/{r['bytes']} sha={'match' if entry.get('sha_ok') else 'MISMATCH'} "
          f"decode={entry.get('format', '?')} {entry.get('size', '')} {entry.get('decode', '')[:60]}")

n_ok = sum(1 for e in results if e["ok"])
print(f"\nSUMMARY: {n_ok}/{len(results)} captures passed preflight")
json.dump({"preflight_on": "2026-12-07", "python": sys.version.split()[0],
           "results": results}, open(os.path.join(BASE, "_t09f_preflight.json"), "w"), indent=1)
print("wrote _t09f_preflight.json")