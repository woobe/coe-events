#!/usr/bin/env python3
"""T09e: full batch record dump (all fields) from _t09_candidates.json + discovery file list."""
import json, os

VENUES = ["wndr-museum", "mhub", "pianoforte-chicago",
          "worklife-meetings-at-the-mart", "chicago-cultural-center"]

recs = json.load(open("_t09_candidates.json"))
batch = [r for r in recs if r.get("venue_slug") in VENUES]
# print full first record to learn schema, then compact provenance for all
print("FULL SAMPLE idx25:", json.dumps(batch[0], ensure_ascii=False)[:1200])
print()
for r in batch:
    ek = r.get("extra_keys") or {}
    print(json.dumps({
        "idx": r["idx"], "venue": r["venue_slug"], "venue_name": r.get("venue_name"),
        "gallery": r.get("gallery"), "record_view_kind": r.get("record_view_kind"),
        "record_rights": r.get("record_rights"), "record_capture": r.get("record_capture"),
        "extra_keys": ek,
    }, ensure_ascii=False)[:900])
print()
print("DISCOVERY FILES:")
for f in sorted(os.listdir("captures/discovery")):
    print(" ", f, os.path.getsize(os.path.join("captures/discovery", f)))
