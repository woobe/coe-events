import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
CAP = BASE / 'captures'
rows = {}
for line in (CAP / 'fetch_status.txt').read_text().splitlines():
    parts = line.split()
    if len(parts) >= 4:
        rows[parts[0]] = (parts[1], parts[2], parts[3])

G = json.loads((CAP / 'geo/summary.json').read_text())

out = []
out.append('# Capture index — Athens 2027 deep research run (accessed 2026-12-01)')
out.append('')
out.append('Every page cited in `venues.raw.json`, `calendar_conflicts.json`, `communities.raw.json`, `reviewed-inputs.json` and '
           '`photos.raw.json` is saved here, plus the Photon geocoder responses behind each coordinate and the pages that were read '
           'but did not become records. Files are UTF-8 HTML unless noted; `*.pdf` are the originals and `*.pdf.txt` their pypdf text '
           'extractions. Fetches used `curl -L --compressed` with a desktop browser user agent and English/Greek `Accept-Language`.')
out.append('')
out.append('## Coordinates')
out.append('')
out.append('`geo/` holds one Photon (Komoot/OpenStreetMap) response per query plus `summary.json` with the query, matched label, '
           'coordinates and tier. 13 queries were run for 23 venue records (one query was a discarded candidate, '
           'Σεράφειο Πειραιώς 144). In the venue set, 20 records resolved to an address or venue point and 3 to a street '
           'centroid (Patmou 14 Marousi; Ag. Dimitriou 41 Piraeus, which carries two rooms). Nominatim was attempted first and returned HTTP 403 for every query; '
           'the 403 responses are not kept because no JSON was returned. Photon returned a wrong village match for the Marousi '
           'address on the first English query; the Greek street query replaced it and both the failed and the accepted response '
           'shape are described in `../source_uncertainty_notes.md`.')
out.append('')
out.append('## Captured files (top level)')
out.append('')
for name in sorted(rows):
    code, size, url = rows[name]
    out.append(f'- `{name}` — HTTP {code} — {url}')
out.append('')
out.append('## Blocked or refused lanes')
out.append('')
out.append('- `acropolis_hire` / `acropolis_hire2` — HTTP 403 Cloudflare challenge on curl — https://www.theacropolismuseum.gr/en/venue-hire')
out.append('- `acropolis_hire_hs` — Cloudflare "Just a moment" shell on the Playwright headless shell (`chromium_headless_shell-1255`) — same URL')
out.append('- `benaki_pireos` — HTTP 403 — https://www.benaki.org/index.php?option=com_buildings&view=building&id=13&lang=en')
out.append('- `onassis_venue` — HTTP 403 — https://www.onassis.org/el/whats-on/venues')
out.append('- `snfcc_home` — HTTP 403 on the first attempt, 200 on the second but the page carries no venue-hire terms; not used')
out.append('- `zappeion` — HTTP 403 — https://zappeion.gr/')
out.append('- `gdgathens.gr`, `thecubeathens.com`, `seedathens.com`, `romantso.gr`, `bios.gr`, `impacthubathens.com`, `suihub.athens` — DNS failure / host does not resolve. `stonesoup.gr` resolves and redirects to the same site as `www.stonesoup.io`. SuiHub\'s real host `suihubathens.io` resolves and is captured (`com_suihub_*`).')
out.append('- `megaron_rentals`, `hau_venue` — HTTP 404 (no venue-rental page at the guessed path)')
out.append('- `foundation.gr` — HTTP 200 but the domain is parked for sale; no community content')
out.append('')
out.append('## PDFs')
out.append('')
out.append('- `tech_catalog.pdf` — Technopolis City of Athens, Event venues for lease (68 pages; text in `tech_catalog.pdf.txt`)')
out.append('- `cycladic_brochure.pdf` — Museum of Cycladic Art corporate and special events brochure 2025 (18 pages; text in `cycladic_brochure.pdf.txt`)')
out.append('- `cycladic_av.pdf` — Museum of Cycladic Art audiovisual and technical equipment per space (2 pages; text in `cycladic_av.pdf.txt`)')
out.append('')
out.append('## Text extractions')
out.append('')
out.append('Every HTML capture has a sibling `*.html.txt` produced by the local `extract.py`; PDFs have `*.pdf.txt` produced under '
           '`uv run --with pypdf`. The `fetch_status.txt` file is the append-only status log from the five fetch rounds.')
(CAP / 'INDEX.md').write_text('\n'.join(out) + '\n')
print('wrote INDEX.md with', len(rows), 'rows')
