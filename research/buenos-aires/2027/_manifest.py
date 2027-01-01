#!/usr/bin/env python3
"""_manifest.py — build captures/MANIFEST.json (sha256 of every capture file)."""
import hashlib
import json
from datetime import date
from pathlib import Path

CAP = Path(__file__).resolve().parent / "captures"
files = {}
for p in sorted(CAP.iterdir()):
    if p.is_file() and p.name != "MANIFEST.json":
        files[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()

manifest = {
    "manifest": "captures/1",
    "generated_on": str(date.today()),
    "note": ("SHA-256 of every live source captured for research/buenos-aires/2027 "
             "(BUENOS AIRES R1 events card t_9d0cd08f). Access date 2026-12-12 (UTC). "
             "ospina_ba_feed.xml is the andresospina.co/eventos-ia Buenos Aires RSS feed "
             "(curator lead source). sub0_luma.html is the luma.com/Sub0Symbiosis page "
             "(2025 edition, stale). devconnect_ba_marketperiodical.html is the "
             "themarketperiodical.com listing that conflicts with official Ethereum "
             "Foundation sources (no Buenos Aires 2027 edition announced). "
             "feriadellibro_snap.html is a Wayback snapshot (2026-04-09) of the official "
             "Feria page; the live www.feriadellibro.ar returned HTTP 403 at access date, "
             "so the 2027 dates rest on the editoresmadrid + niovela captures."),
    "files": files,
}
out = CAP / "MANIFEST.json"
out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"MANIFEST.json written: {len(files)} files hashed.")
for name, digest in files.items():
    print(f"  {name} {digest[:16]}...")