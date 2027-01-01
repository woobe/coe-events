#!/usr/bin/env python3
"""_make_manifest_venues.py — SHA-256 manifest for the DC V2 venue-card captures.
Writes captures/MANIFEST_venues.json (the R1 events manifest MANIFEST.json is left untouched).
"""
import hashlib, json, os, datetime

files = {}
for root, dirs, names in os.walk("captures"):
    for n in sorted(names):
        p = os.path.join(root, n)
        rel = os.path.relpath(p, "captures")
        if rel in ("MANIFEST.json",) or rel.startswith("MANIFEST_venues"):
            continue
        if not (rel.startswith("venues/") or rel.startswith("geo/")
                or rel in ("_fetchlog_venues.jsonl", "_fetcherr_venues.txt")):
            continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        files[rel] = h

manifest = {
    "manifest": "captures/1",
    "generated_on": "2026-12-11",
    "card": "t_9c7d056d (DC V2 venue depth)",
    "note": ("SHA-256 of every file captured for the DC V2 venue card under "
             "research/washington-dc/2027/captures/ (venues/ and geo/ subdirs plus the "
             "venue fetch logs). The R1 events-card MANIFEST.json is unchanged. "
             "_fetchlog_venues.jsonl holds the curl batch logs (two batches plus individual "
             "retries); Wayback fallbacks are recorded with their web.archive.org URLs; "
             "error shells (403/429/SSL/DNS) are retained as blocked-source evidence, "
             "not deleted."),
    "files": files,
}
with open("captures/MANIFEST_venues.json", "w") as f:
    json.dump(manifest, f, indent=1)
print("WROTE captures/MANIFEST_venues.json with", len(files), "files")