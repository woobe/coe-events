#!/usr/bin/env python3
"""T09e preflight: strict PIL decode + sha256/bytes check vs manifest for batch-4 captures."""
import hashlib, json, os
from PIL import Image

VENUES = ["wndr-museum", "mhub", "pianoforte-chicago",
          "worklife-meetings-at-the-mart", "chicago-cultural-center"]

man = json.load(open("captures/photos/liveness-manifest.json"))
recs = man if isinstance(man, list) else man.get("records", man.get("photos", []))
batch = [r for r in recs if r.get("venue_slug") in VENUES]

out = []
for r in batch:
    row = {"idx": r["idx"], "venue_slug": r["venue_slug"]}
    lp = r.get("local_path")
    if not lp or not os.path.exists(lp):
        row["preflight"] = "NO LOCAL FILE (manifest status %s, error %s)" % (r.get("status"), r.get("error"))
        out.append(row); continue
    data = open(lp, "rb").read()
    row["bytes_on_disk"] = len(data)
    row["sha256_on_disk"] = hashlib.sha256(data).hexdigest()
    row["sha_match"] = row["sha256_on_disk"] == r.get("sha256")
    row["bytes_match"] = row["bytes_on_disk"] == r.get("bytes")
    try:
        im = Image.open(lp); im.verify()  # structural verify
        im2 = Image.open(lp); im2.load()  # full pixel decode
        row["format"] = im2.format; row["size"] = list(im2.size); row["mode"] = im2.mode
        row["decode"] = "strict PIL decode OK"
    except Exception as e:
        row["decode"] = "DECODE FAIL: %r" % (e,)
    out.append(row)
    print(json.dumps(row))

json.dump(out, open("_t09e_preflight.json", "w"), indent=1)
print("saved _t09e_preflight.json:", len(out), "rows")
