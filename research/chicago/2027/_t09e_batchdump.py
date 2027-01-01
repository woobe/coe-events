#!/usr/bin/env python3
"""T09e: print ONLY batch-4 venue records from the liveness manifest."""
import json

VENUES = ["wndr-museum", "mhub", "pianoforte-chicago",
          "worklife-meetings-at-the-mart", "chicago-cultural-center"]

man = json.load(open("captures/photos/liveness-manifest.json"))
recs = man if isinstance(man, list) else man.get("records", man.get("photos", []))
print("total records:", len(recs))
batch = [r for r in recs if r.get("venue_slug") in VENUES]
print("batch records:", len(batch))
for r in batch:
    print(json.dumps(r, ensure_ascii=False))
# also show which venue has the non-200 status overall, to check batch membership
bad = [r for r in recs if str(r.get("status")) != "200"]
print("non-200 overall:", [(r.get("idx"), r.get("venue_slug"), r.get("status")) for r in bad])
