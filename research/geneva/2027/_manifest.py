#!/usr/bin/env python3
"""Build captures/MANIFEST.json — sha256 of every file in captures/ (run from research/geneva/2027/)."""
import hashlib, json, os, datetime

capdir = 'captures'
files = {}
for name in sorted(os.listdir(capdir)):
    p = os.path.join(capdir, name)
    if not os.path.isfile(p) or name == 'MANIFEST.json':
        continue
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    files[name] = h

manifest = {
    "manifest": "captures/1",
    "generated_on": "2026-12-12",
    "note": ("SHA-256 of every live source captured for research/geneva/2027 "
             "(GENEVA R1 events card t_dd38dd5c, session local-64bb2b0382295239d3deadc973932e5d2bbf115035106aa9fd433be0fce994bf). "
             ".txt files are tag-stripped derivatives of the .html captures produced by _extract.py; "
             "inventions_reglement2027.pdf is the organiser's PDF regulations document (quoted in source_title only). "
             "wsisforum2027_home.html is the ITU's WSIS Forum 2027 save-the-date page (its /net4/wsis/forum/2027 path 404s; "
             "the working URL is /net4/wsis/forum/2026/Home/2027). itu_digital_week.html is a 404 body recorded as a fetch failure. "
             "geas_linkedin.html is the organiser's LinkedIn company page (corroboration of the official-site capture). "
             "aiforgood2027_passes.html/.txt captured 2026-12-12 in the fix round (review round 1, finding F1): the "
             "AI for Good passes page printing 'The Geneva AI Summit 2027 is an invitation-only event and your AI for "
             "Good pass does not guarantee automatic access', cited verbatim in calendar_conflicts.json."),
    "files": files,
}
with open(os.path.join(capdir, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
print('MANIFEST.json written:', len(files), 'files hashed')
