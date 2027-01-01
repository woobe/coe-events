#!/usr/bin/env python3
"""Build captures/MANIFEST.json — SHA-256 of every file under captures/ (card t_ceb7d20a)."""
import hashlib, json, os

root = "captures"
files = {}
for dirpath, dirnames, filenames in os.walk(root):
    for fn in sorted(filenames):
        p = os.path.join(dirpath, fn)
        rel = os.path.relpath(p, root)
        if rel == "MANIFEST.json":
            continue  # the manifest never indexes itself
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        files[rel] = h

note = ("SHA-256 of every file captured for research/doha/2027 (DOHA R1 events card t_ceb7d20a, run 1614, "
        "accessed 2026-12-12). _fetchlog.jsonl (46 entries) holds the curl batch logs for batches 1-3 "
        "(_fetch1.sh, _fetch2.sh, _fetch3.sh); inline curl/Wayback/jina fetches are appended post-hoc and "
        "marked \"logged\":\"post-hoc\". _fetcherr.txt holds curl stderr. captures/text/*.txt are "
        "whitespace-normalised derivatives of the HTML captures used to extract quoted spans verbatim at "
        "build time (build_doha.py asserts every quote against its capture). Error/block shells "
        "(403/404/402/CAPTCHA) are retained as blocked-source evidence, not deleted. Discovery ran through "
        "web_search; every INCLUDED event's source was captured with curl (or the documented Wayback/jina "
        "fallback) under captures/. DOHA V2 venue depth (card t_ac57226c, accessed 2026-12-12) adds "
        "captures/venues/** (operator/venue pages, curl + jina-reader fallbacks where the live page returned "
        "502/403; _fetchlog_venues.jsonl logs every batch) and captures/geo/nominatim_*.json "
        "(Nominatim responses incl. failed/empty lookups; _fetchlog_geo.jsonl). Venue quotes are replayed by "
        "_venues_gates.py against these captures with the R1 to_text normalisation.")

man = {
    "manifest": "captures/1",
    "generated_on": "2026-12-12",
    "note": note,
    "files": files,
}
json.dump(man, open(os.path.join(root, "MANIFEST.json"), "w"), indent=2, ensure_ascii=False)
print("MANIFEST.json:", len(files), "files indexed")
