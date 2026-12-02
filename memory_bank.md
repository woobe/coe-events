# Project Memory Bank: coe-events
*Live state file. Historical entries live in `memory_archive.md`. Budget 15,000 chars.*

## Current status (2026-12-03, expansion wave complete)

**38 city pages are live — 12 Asia, 12 Europe, 12 North America, 2 Oceania — all verified by hash against the manifest, `city_index.py --check` clean.**

* **Asia:** Bangkok, Hanoi, Ho Chi Minh City, Hong Kong, Kyoto, Kuala Lumpur, Osaka, Seoul, Shanghai, Singapore, Taipei, Tokyo.
* **Europe:** Athens, Bucharest, Budapest, Hamburg, Krakow, Lisbon, Madrid, Milan, Oslo, Prague, Rome, Stockholm.
* **North America:** Austin, Boston, Denver, Los Angeles, Miami, Montreal, New York, San Diego, San Francisco, Seattle, Toronto, Vancouver.
* **Oceania:** Melbourne, Sydney.
* **Planned stubs left:** Geneva, Warsaw.
* **Last wave commits:** San Diego `da2cb35`, Denver `ead4b34`, Austin `f5953de`, Toronto `1c36ed2`, Shanghai `ac5c136`, Hamburg `5e2b212`, Prague `d4426c1`, Krakow `80c0940`, Bucharest `39b05c7`.
* **Open card:** `t_2abf5448` Osaka Golden Week (blocked on purpose until Joe asks; see Next actions).

## What the calendar must do (Joe's rules, all enforced in code)

1. Two-month view with arrows; one country per tab; plain short tab names — `US`, `UK`, `Canada`, `Germany`, `Ireland` — with the host tab first.
2. No stripes, no hatching, no "Mixed" blocks; pastel categorical fills, never all-grey.
3. One bar per break period per school stage. Spans in the same country and stage overlapping ≥75% merge into one bar, all authorities' dates in its details (summer and winter both do this).
4. **Every span paints a visible name on every week row, in every month it touches.** Ladder: pair → English-only → marker on 1–2-cell rows only. A painted cell with no name is a failure, never style.
5. Every non-English name carries a short plain English line beneath — German, French, Portuguese, Norwegian, Hungarian, Malay, Thai, Japanese, Korean, Chinese, Greek alike.
6. Multi-day events are one block; school breaks read simply ("Vacances d'hiver · Winter break").

## The gates that enforce it

* **Label gate** — `tests/calendar_label_gate.py --input-page … --city …`; derives what each page owes from its own store, audits G1–G6 over every rendered month at 1440 and 390. Needs `~/repo_dev/hermes-skills/.venv/bin/python` (system python lacks playwright).
* **Completeness gate** — `scripts/school_completeness.py`; breaks matched by overlap; absence only via `absence_breaks` + `absence_kind` (`printed_none` | `pending`), so prose can never flip a verdict. Shapes: north4, th2, it-lombardia, se, es, ch-geneva, gr-attica.
* **Legacy loophole to remember:** the old checker only proved *no clipping*, never that a name existed. Any new check must assert presence, not only an upper bound.

## Publishing (Joe's standing authority)

Render with the city profile → back up to `summary/previous/<city>-summary-<UTC>.html` → repin `store_sha256` and `page_sha256` in `research/published-cities.json` → `city_index.py` then `--check` → commit (create `.hermes-commit-approved`) → push (create `.hermes-push-approved`) → curl the live URL and compare sha256. Joe's standing permission covers any page that passed review; no ask needed. Pages needs 1–3 minutes.

## Per-city pipeline that works

1. **Research** (`research/<city>/2027/`): venues with capacity, price evidence, three separate food/drink checks (venue catering, delivery allowed, alcohol allowed), access/screen/wifi/recording, transit per record (station + source, or explicit unknown + question), photos with view kinds, coordinates at the right precision tier, closed venues kept, communities with contact routes, organiser-dated 2027 events only, declared gaps for a reader.
2. **Build**: converter → store; **exactly the six-layer holiday set** (32 comparison ids + host country/region/school); counts equal arrays; `city_store --check`; completeness gate; render; repin; label gate.
3. Publish, send Joe the URL.

Never import the whole registry into a store — that was Milan's round-1 defect (61 scopes instead of 34). Never recommend a date: 50 pax, 09:00–21:00 preferred, 09:00–17:00 acceptable, soft USD 5,000, 2027 only.

## Standing evidence rules

* A claim's cited line must contain the claimed value; a keyword match is not a locator, and every claim names its capture.
* A 12-hour window needs a published 09:00–21:00 interval; "runs into the evening" is unknown.
* Coordinates are JSON numbers derived after address verification; failed lookups are recorded.
* Photos: operator gallery first, Wikimedia only where it depicts the room, rights recorded, withheld records explicit, no placeholders.
* Alcohol is an event-licence question — a hotel bar is never a yes; state the route and the address's 所轄税務署, never a desk assignment.
* Platform lanes close only when opened, with URL, count and disposition.

## Disk protocol (this box)

`/` is an overlay filesystem shared with `/home/joe/data` and `~/.hermes`; its ~104 GB "used" is mostly the container base image, so free space settles around 17–22 GB. Run `bash /home/joe/repo_dev/local/cleanup-small-volume.sh` after every published city and report `df` in the status. It sweeps `/tmp/pt-*`, `/tmp/k8-review-tmp`, `~/repo_dev/local/pytest-tmp-*`, `~/.hermes/skills/plan-event/local/pytest-*` (reached 3.8 GB), profile scratch older than a day, `cache/tmp_no`, and terminal logs older than three days. Do **not** delete `~/.cache/uv` — the runtime interpreter can live there and the delete is hard-blocked.

## Operational gotchas (these cost hours)

* pytest needs `--basetemp` on the 932 GB disk with `-o tmp_path_retention_count=1`, deleted after; without it 600+ tests error on tmpdir ownership.
* Exit 1 with `Kanban owner refused: Kanban execution unknown` is a full disk (or a stale claim), not a card failure — check `df` first.
* Reviewer verdicts land in the review **comment**; the run summary often reads `placeholder` or a one-word stub. Read the comment.
* Cards must not edit this bank or run git; the manager does both. Blocked cards usually wait on a manager ruling — comment the ruling, then dispatch.
* Worker scratch is symlinked onto the data disk; a repo-owned worker still needs `dir:` on a workspace it can write.
* One worker per profile, one reviewer at a time; three research cards in flight means review queues, which is fine — but never stack a build card behind a review that will re-render the same file.

## Where things live

* Repo: `~/repo_dev/coe-events` (private, SSH alias `github.com-coe-events`). Pages `summary/`, stores `research/<city>/city/city.json`, manifest `research/published-cities.json`.
* Skill: `~/.hermes/skills/plan-event` (live, used by workers) and `~/repo_dev/hermes-skills/plan-event` (durable). The live copy is ahead on several files — sync live → repo before any commit touching the skill.
* Scratch and evidence: `~/repo_dev/local/hermes-scratch/` and per-card `local/` folders.
* Page rules of record: `~/.hermes/skills/permanent-city-pages/SKILL.md` carries owner rulings and hard-won defects (Links emoji, closed venues, store-derived notes, 09:00–21:00).

## Next actions for a fresh session

1. Ask Joe what he wants next; the 24-city set is complete and published.
2. **Held card `t_2abf5448` (Osaka Golden Week):** Joe reported that Tokyo and Kyoto show the full Golden Week 2027 span while Osaka's calendar looks empty. Blocked on purpose until the 14-city expansion wave finishes — unblock and dispatch it then, and diagnose store vs registry pin vs renderer.
3. For more cities: Geneva or Warsaw are already stubbed; a new host country needs its holiday and school layers collected before any city build.
4. If a page looks wrong: get city, tab and month, then run the label gate against the live page — it distinguishes missing, clipped and correctly-reduced labels.
5. When Joe says commit: sync the live skill tree into `~/repo_dev/hermes-skills` and commit it with the repo.
