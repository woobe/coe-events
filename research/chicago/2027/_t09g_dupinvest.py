#!/usr/bin/env python3
"""T09g: investigate the duplicate (venue,url) pair flagged by the merge gate."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

URL = "https://www.tagvenue.com/resize/202605-07-3a/fit-900-600;114053-ll-meetingevent-space-room-wsieL0B3.jpg"

man = load(os.path.join(BASE, "captures", "photos", "liveness-manifest.json"))
print("Manifest records with this URL:")
for r in man["records"]:
    if r.get("url") == URL:
        print(f"  idx={r['idx']} venue={r['venue_slug']} status={r['status']} file={r.get('file')} sha256={str(r.get('sha256'))[:16]} local_path={r.get('local_path')}")

# any other duplicate (venue,url) pairs in the manifest itself?
vu = collections.Counter((r["venue_slug"], r["url"]) for r in man["records"])
dups = {k: c for k, c in vu.items() if c > 1}
print(f"\nManifest duplicate (venue,url) pairs: {len(dups)}")
for (v, u), c in dups.items():
    idxs = [r["idx"] for r in man["records"] if r["venue_slug"] == v and r["url"] == u]
    print(f"  {v}: idx={idxs} url={u[:100]}")

# the two part3 records
d3 = load(os.path.join(BASE, "photo-verdicts.part3.json"))
vd = d3["association-forum"]
print("\nPart3 association-forum excluded records with this URL:")
for e in vd.get("excluded", []):
    if e.get("url") == URL:
        print(f"  idx={e['idx']} reason={e.get('reason')} http={e.get('http_status_at_verdict')} sha256={str(e.get('sha256'))[:16]} local_path={e.get('local_path')}")
        print(f"    detail: {str(e.get('detail'))[:200]}")
# and any allowed record with this url?
for a in vd.get("allowed", []):
    if a.get("url") == URL:
        print(f"  ALLOWED idx={a['idx']}")

# also check: duplicate (venue,url) among manifest records overall vs among parts' records
parts = [load(os.path.join(BASE, f"photo-verdicts.part{i}.json")) for i in range(1, 6)]
allrecs = []
for d in parts:
    for slug, vd in d.items():
        for kind, lst in (("allowed", vd.get("allowed", [])), ("excluded", vd.get("excluded", []))):
            for rec in lst:
                allrecs.append((kind, slug, rec.get("idx"), rec.get("url")))
vu2 = collections.Counter((s, u) for _, s, _, u in allrecs)
dups2 = {k: c for k, c in vu2.items() if c > 1}
print(f"\nParts duplicate (venue,url) pairs (any kind): {len(dups2)}")
for (v, u), c in dups2.items():
    rows = [(k, i) for k, s, i, uu in allrecs if s == v and uu == u]
    print(f"  {v}: {rows} url={u[:100]}")