import re
from pathlib import Path

base = Path('.')
rows = {}
for line in (base / 'captures/fetch_status.txt').read_text().splitlines():
    parts = line.split()
    if len(parts) >= 4 and parts[0].isidentifier():
        name, code, size, url = parts[0], parts[1], parts[2], parts[3]
        rows[name] = (code, size, url)
    elif len(parts) >= 4 and parts[1] == 'CHROME':
        pass

lines = []
lines.append("# Capture index — Miami 2027 deep research run (accessed 2026-12-01)\n")
lines.append("Every page cited in `venues.raw.json`, `venues.closed.json`, `calendar_conflicts.json`, `communities.raw.json` and `reviewed-inputs.json` is saved here, plus the US Census geocoder responses behind each coordinate and the record of hosts that refused or returned nothing. Fetches used `curl -L --compressed` with a desktop browser user agent; JavaScript pages that curl could not render were retried with the Playwright headless shell (`chromium_headless_shell-1255`). Files are UTF-8 HTML unless noted; `*.txt` is a text extraction and `*.pdf` files are the operator's own downloads (with pypdf text extractions in `*.pdf.txt`).\n")
lines.append("## Coordinates\n")
lines.append("`geo/` holds 19 US Census Geocoder responses (`*_census.json`) plus `summary.tsv` with the query, matched address string and interpolated latitude/longitude for each address. All pins are `address_range_interpolation` tier. `actors_miracle_census.json` is the refused query for 280 Miracle Mile (no match), kept as the record of the failed geocode.\n")
lines.append("## Every capture\n")
for name in sorted(rows):
    code, size, url = rows[name]
    lines.append(f"- `{name}` — HTTP {code} — {url}")
lines.append("\n## Calendar pages\n")
for name in ['ev_emerge','ev_consensus','ev_aiengineer','ev_ultra','ev_miamiopen','ev_marathon','ev_israeltech','ev_aidigital']:
    code, size, url = rows.get(name, ('?', '?', ''))
    lines.append(f"- `{name}` — HTTP {code} — {url}")
lines.append("\n## Closed-venue pages\n")
for name in ['closed_delacruz_site','closed_delacruz','closed_ocinema_home','closed_ocinema_fb']:
    code, size, url = rows.get(name, ('?', '?', 'manual'))
    lines.append(f"- `{name}` — HTTP {code} — {url}")
lines.append("\n## Blocked or refused lanes\n")
lines.append("- `pamm_spaces` / `pamm_spaces_hs` — HTTP 403 Cloudflare challenge on curl and an empty challenge on headless shell — https://www.pamm.org/en/event-spaces/")
lines.append("- `mbcc_rentals` / `mbcc_rentals_hs` — HTTP 403 — https://www.miamibeachconvention.com/plan-an-event/venue-rentals/")
lines.append("- `cg_museum_hs` — reCAPTCHA 'Bot Verification' shell — https://coralgablesmuseum.org/weddingsandprivateevents/")
lines.append("- `books_events_hs` — HTTP 403 — https://www.booksandbooks.com/events/")
lines.append("- `ev_aiweek` / `ev_aiweek_hs` — Cloudflare challenge — https://miamiaiweek.co/ (Miami AI Week 20-22 Aug 2027 is therefore an unverified lead, not a row)")
lines.append("- `colony_hs`, `ocinema_hs`, `um_studentcenter_hs`, `moore_hs` — empty responses / dead hosts")
lines.append("- `lowe_hs` — 325-byte empty shell — https://www.lowemuseum.org/venue-rental/")
lines.append("- `museum of graffiti` — HTTP 403 on curl; the headless capture is an ecommerce shell with no event terms")
lines.append("\n## PDFs\n")
lines.append("- `um_newman_rates.pdf` — Newman Alumni Center capacity and rate sheet (1 page; text in `um_newman_rates.pdf.txt`)")
lines.append("- `miamidda_downtown.pdf` — Miami Downtown Development Authority, Downtown Miami Venues, January 2025 (62 pages; text in `miamidda_downtown.pdf.txt`)")
lines.append("- `frost_catalog.pdf` — Frost Science Meeting & Event Rentals catalogue 2025 (15 pages; text in `frost_catalog.pdf.txt`)")
lines.append("- `lincoln_ratecard.pdf` — 1111 Lincoln Road rate card and event policies (6 pages; text in `lincoln_ratecard.pdf.txt`)")
lines.append("\n## Text extractions\n")
lines.append("Every HTML capture has a sibling `*.html.txt` produced by the local `extract.py`; PDFs have `*.pdf.txt` produced by `pdf_extract.py` under `uv run --with pypdf`.")
lines.append("")
(base / 'captures/INDEX.md').write_text("\n".join(lines))
print("wrote captures/INDEX.md with", len(rows), "fetch rows")
