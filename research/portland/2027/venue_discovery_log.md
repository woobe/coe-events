# Portland 2027 — venue discovery log

Access date 2026-12-13. Every fetch is logged in `captures/fetchlog_all.tsv` (slug, HTTP code, bytes, URL) and `captures/venues/fetchlog.tsv`. Captures are under `captures/venues/`; geocoder responses under `captures/geo/`.

## Search queries run

- "Portland event space rental 50 people capacity meeting room"
- "Portland meeting room rental downtown Pearl District venue"
- "Southeast Portland event space venue rental Portland OR"
- "Northwest Portland event space venue rental meeting room"
- "Portland community center room rental capacity Portland Parks"
- "Alberta Abbey Portland rental event space capacity"
- "OMSI Portland event space rental capacity price"
- "Revolution Hall Portland rental capacity price"
- "Portland State University event space room rental capacity price"
- "Multnomah County Library meeting room rental reservation capacity"
- "Portland Art Museum event rental spaces capacity price"
- "Leftbank Annex Portland event rental capacity price"
- "Portland Pittock Mansion event rental capacity price"
- "Lan Su Chinese Garden Portland rental capacity price"
- "The Den PDX / Taborspace Portland event space capacity price"

## Fetch strategy

- Desktop Chrome UA, `curl -sL --compressed --max-time 45-60`, `.err` sidecars on failure.
- JS-heavy or blocked pages retried through `https://r.jina.ai/<url>` and Wayback Machine.
- Cvent / Eventective aggregator pages used as secondary evidence where the venue page was thin.
- Rate charts and capacity one-sheets fetched as PDFs (`omsi_planning_guide_pdf`, `leftbank_cap_pdf` = `Greatroom_OneSheet_FullCapacity_jan2021.pdf`).

## Outcome

- **28 open venue records** (`venues.raw.json`) and **1 closed record** (`venues.closed.json`, Leftbank Annex / Greatroom).
- **21 unique addresses** geocoded via US Census `onelineaddress` (`Public_AR_Current`), all matched, saved under `captures/geo/` with a manifest.
- **62 HTML + 3 PDF captures** extracted to sibling `.txt` files; 7 files skipped (json/plain/.err).
- Printed rate evidence captured for OMSI ($550 Fishbowl 50 reception), SMILE (all-day rates), Taborspace ($40–160/h), Unity ($100–125), Everett West ($1,600 8h), PSU Smith 298 ($72/h, `psu_smith_pdf`), United Way 103 ($50/h, `unitedway_spaces`), Multnomah Central (free), and Alberta Abbey recording packages only ($75/$100/$200, `albertaabbey_tech_specs` — the room-rental rate is not printed). Portland Meeting Space, The Garden Tavern and Residence Inn Everett A carry `cost_unknown` — no printed rate on any captured page.
- Rooms with no printed rate are `cost_unknown` with a verification question; no figure is manufactured.
- `score_venues.py` produced `venues.shortlist.json`: 0 eligible / 19 shortlist_ready / 9 lead (md5 `b6f23d2b11e493810a1bae1787e10ef5`). `validate_schema.py venue` PASS exit 0 on both venue files.

## Platform lane

Portland is absent from `references/cities.json`; the platform-lane fallback path was used (same treatment as the Seattle bundle). `venue_platform_instructions.py --city portland-or-us` returned no registry entry.