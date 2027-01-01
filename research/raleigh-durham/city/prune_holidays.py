#!/usr/bin/env python3
"""Prune the merged Raleigh-Durham store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (132 scopes, 1511 holiday rows,
468 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the host scopes, and records the host rows in
`holiday-supplement.json` with its own digest.

HOST LANE — two layers, the Portland shape
------------------------------------------
Raleigh-Durham's host lane is:

* `US`                 — the US federal public-holiday layer (12 public_holiday
                         rows + 1 public_holiday_coverage row), already among
                         the 32 comparison ids;
* `US-NC:raleigh-durham` — the Wake County Public School System (WCPSS) school
                         layer (18 school_holiday rows + 3 substitute_workday
                         rows + 3 school_holiday_coverage rows), the
                         host_jurisdiction_id.

The card body names "32 comparison ids as base plus `US` and
`US-NC:raleigh-durham` (34 ids)". The parenthetical double-counts `US`: US is
one of the 32 base ids, and the pinned edition e03d9ce2 carries NO `US-NC`
state public scope (its jurisdiction list has `US-NC:raleigh-durham` only), so
the deduplicated keep-set is the exact Portland two-tier shape: **33
deduplicated unique scopes** — the 32 base ids plus `US-NC:raleigh-durham`.
The Portland store (portland-or-us, host `US-OR:portland`, same two-tier shape,
same edition) keeps 33 scopes, 354 holiday rows (344 base + 10 host) and 89
coverage rows (88 base + 1 host); this store keeps 33 scopes, 365 holiday rows
(344 base + 21 host) and 91 coverage rows (88 base + 3 host). The DFW store
reached 34 scopes only because the registry DOES carry the `US-TX` state layer
for that host; no `US-NC` layer exists here. `city_store.host_scope_ids()`
derives {US, US-NC, US-NC:raleigh-durham} from `host_jurisdiction_id`
`US-NC:raleigh-durham`, and the kept set is exactly that intersection with the
base — the US rows are stored once. No `US` row is re-graded and no row is
reworded.

MAKE-UP WORKDAYS (the 调休 analogue)
-----------------------------------
The WCPSS calendars print three `substitute_workday` rows — WCPSS-SCH-04
(2027-02-15), WCPSS-SCH-08 (2027-04-05) and WCPSS-SCH-16 (2027-10-11), all
weather make-up reserves. All three are kept VERBATIM in the store but are
excluded from every rendered span: the host tab's lanes filter by kind
(`public_holiday` / `school_holiday` only), so a designated workday is never
painted as a closure (the Portland PPS-SCH-09/10, DFW DISD-SCH-07/08 and CN
调休上班日 precedent). The render-side probe asserts all three row ids are
absent from the painted spans.

COMPARISON WITH BERLIN (card item 2)
------------------------------------
Berlin keeps 33 scopes (32 base + DE:berlin), 352 holiday rows (344 base + 8
host) and 89 coverage rows (88 base + 1) on edition b96a040f. Raleigh keeps
the SAME 33-scope shape (32 base + US-NC:raleigh-durham), 365 holiday rows
(344 base + 21 host) and 91 coverage rows (88 base + 3) on edition e03d9ce2.
The base-32 rows are identical in count (344 holiday + 88 coverage). The host
school lanes differ entirely — Berlin's DE:berlin (SenBJF Ferienordnung)
publishes 8 school_holiday rows (Weihnachtsferien x2, Winterferien,
Osterferien, the AZVO teacher-free day, Pfingstferien, Sommerferien,
Herbstferien); Raleigh's US-NC:raleigh-durham (WCPSS traditional calendars
2026-27 and 2027-28) publishes 18 school_holiday rows (winter recess, MLK Day,
eight teacher workdays, the unnamed 2027-03-26 closure, spring recess,
Memorial Day, the derived summer break, Labor Day, Veterans Day, Thanksgiving
recess, winter break) plus 3 substitute_workday rows. Every WCPSS break
differs from every Berlin break (different countries and authorities); the
WCPSS rows coinciding with US federal holidays (MLK 2027-01-18, Memorial Day
2027-05-31, Labor Day 2027-09-06, Veterans Day 2027-11-11, the
Thanksgiving-week closure 2027-11-25..26, the winter break straddling
Christmas) are school-layer closures on top of the federal public layer, never
re-graded US rows.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/raleigh-durham/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-e03d9ce2.json")
EDITION_REL = "references/editions/school_holidays-e03d9ce2.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["US", "US-NC:raleigh-durham"]
HOST_SCHOOL_SCOPE = "US-NC:raleigh-durham"
# the host scopes that are NOT already among the 32 comparison ids
NON_BASE_HOST_IDS = ["US-NC:raleigh-durham"]
SUBSTITUTE_ROW_IDS = ["WCPSS-SCH-04", "WCPSS-SCH-08", "WCPSS-SCH-16"]
CHECKED_ON = "2026-12-14"


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding="utf-8"))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding="utf-8"))

    missing = sorted((set(BASE_IDS) | set(HOST_IDS)) -
                     set(edition.get("jurisdiction_ids") or []))
    assert not missing, "the pinned edition does not carry: {}".format(missing)
    assert "US-NC" not in set(edition.get("jurisdiction_ids") or []), \
        "the edition carries a US-NC state scope after all"

    keep = set(BASE_IDS) | set(HOST_IDS)
    host_rows = [r for r in edition["holidays"] if r["jurisdiction_id"] in HOST_IDS]
    host_cov = [r for r in edition["coverage"] if r["jurisdiction_id"] in HOST_IDS]

    if args.check:
        rows = [r for r in store["holidays"] if r["jurisdiction_id"] in keep]
        cov = [r for r in store["coverage"] if r["jurisdiction_id"] in keep]
        reg = store["holiday_registry"]
        side = json.loads(SIDECAR.read_text(encoding="utf-8"))
        side_digest = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
        host_school = [r for r in host_rows if r.get("kind") == "school_holiday"]
        substitutes = [r for r in host_rows if r.get("kind") == "substitute_workday"]
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"],
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"],
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep),
            "scopes_33": len(reg["jurisdiction_ids"]) == 33,
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] in NON_BASE_HOST_IDS]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] in NON_BASE_HOST_IDS]),
            "host_school_lane": len(host_school) > 0
                                and all(r["jurisdiction_id"] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
            "substitute_workdays_kept": len(substitutes) == 3
                                        and sorted(r["row_id"] for r in substitutes)
                                        == sorted(SUBSTITUTE_ROW_IDS),
            "substitutes_not_painted": all(
                r["kind"] == "substitute_workday"
                for r in store["holidays"] if r.get("row_id") in SUBSTITUTE_ROW_IDS),
            "us_rows_verbatim": all(canonical(r) in
                                    {canonical(x) for x in edition["holidays"]}
                                    for r in store["holidays"]
                                    if r["jurisdiction_id"] in ("US", HOST_SCHOOL_SCOPE)),
            "supplement_verbatim": all(canonical(r) in
                                       {canonical(x) for x in edition["holidays"]}
                                       for r in side["holidays"])
                                  and all(canonical(r) in
                                          {canonical(x) for x in edition["coverage"]}
                                          for r in side["coverage"]),
            "supplement_digest": side_digest == reg["supplement"]["sha256"],
            "edition_digest": reg["sha256"] == ed_sha and reg["path"] == EDITION_REL
                              and reg.get("edition_copy") == EDITION_REL
                              and reg.get("edition_copy_sha256") == ed_sha,
        }
        for name, ok in checks.items():
            print("{:24s} {}".format(name, "OK" if ok else "FAIL"))
        raise SystemExit(0 if all(checks.values()) else 1)

    if not BACKUP.exists():
        shutil.copyfile(STORE, BACKUP)
    rows = [r for r in store["holidays"] if r["jurisdiction_id"] in keep]
    cov = [r for r in store["coverage"] if r["jurisdiction_id"] in keep]
    base_rows = [r for r in rows if r["jurisdiction_id"] in set(BASE_IDS)]
    base_cov = [r for r in cov if r["jurisdiction_id"] in set(BASE_IDS)]

    sidecar = {
        "schema_version": "city-holiday-supplement/1",
        "city_slug": store["city_slug"],
        "checked_on": CHECKED_ON,
        "base_registry": {
            "path": EDITION_REL,
            "sha256": ed_sha,
            "note": ("The shared registry carries 132 scopes (1511 holiday rows, "
                     "468 coverage rows), including the US federal public layer "
                     "and the US-NC:raleigh-durham WCPSS school layer the "
                     "HOL-US-NC card t_41d07635 added and the wave-1 merge card "
                     "landed in edition e03d9ce2. The registry carries no US-NC "
                     "state public scope for this host. This store keeps the 32 "
                     "comparison ids as its base and the host scopes in this "
                     "sidecar; both the base rows and the host rows are copied "
                     "from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": (
            "Raleigh-Durham's host lane is US + US-NC:raleigh-durham under the "
            "shared host_scope_ids rule. US (the US federal public-holiday "
            "layer, 12 public_holiday rows + 1 coverage row) is already among "
            "the 32 comparison ids; US-NC:raleigh-durham (the Wake County "
            "Public School System school layer, 18 school_holiday rows + 3 "
            "substitute_workday rows + 3 coverage rows) is kept out of "
            "base_jurisdiction_ids so the base stays the 32 comparison ids "
            "every other city carries. The registry carries NO US-NC state "
            "public scope, so this is the Portland two-tier shape (US + the "
            "district school scope), NOT the DFW/Austin three-layer shape: the "
            "store therefore keeps exactly 33 deduplicated unique scopes — the "
            "32 base ids plus US-NC:raleigh-durham — 365 holiday rows (344 base "
            "+ 21 host) and 91 coverage rows (88 base + 3 host). The card "
            "body's '(34 ids)' parenthetical double-counts US; the Portland "
            "store (portland-or-us, host US-OR:portland, same two-tier shape, "
            "same edition) keeps the same 33 scopes. host_jurisdiction_id is "
            "US-NC:raleigh-durham.\n"
            "COMPARISON WITH BERLIN (scopes and rows): Berlin keeps 33 scopes "
            "(32 base + DE:berlin), 352 holiday rows (344 base + 8 host) and 89 "
            "coverage rows (88 base + 1) on edition b96a040f. Raleigh keeps the "
            "SAME 33-scope shape and the SAME base rows (344 holiday + 88 "
            "coverage), but 344 base + 21 host = 365 holiday rows and 88 base + "
            "3 host = 91 coverage rows — thirteen more host holiday rows and "
            "two more host coverage rows, because the school layers differ: the "
            "Berlin Senate Department (SenBJF Ferienordnung) publishes 8 "
            "school_holiday rows and Wake County (WCPSS traditional calendars "
            "2026-27 and 2027-28) publishes 18 school_holiday rows plus 3 "
            "substitute_workday rows and 3 coverage rows.\n"
            "DIFFERING SCHOOL BREAKS (named, WCPSS vs Berlin Senate): (1) WCPSS "
            "prints EIGHT TEACHER WORKDAYS as student closures (2027-01-19, "
            "2027-03-10, 2027-05-17, 2027-06-10..11, 2027-08-16..20, "
            "2027-09-27, 2027-11-02, 2027-11-24) — Berlin has no teacher-"
            "workday rows; its nearest analogue is the single AZVO "
            "Unterrichtsfreier Tag 2027-05-07. (2) WCPSS prints THREE WEATHER "
            "MAKE-UP RESERVES as substitute_workday rows (2027-02-15, "
            "2027-04-05, 2027-10-11) — Berlin prints none. (3) The WINTER "
            "BREAK bounds differ: WCPSS 2027-12-20..2028-01-03 (plus the "
            "2026-12-21..2027-01-01 winter-recess tail) vs Berlin "
            "Weihnachtsferien 2027-12-22..31 and 2026-12-23..2027-01-02. (4) "
            "The SPRING recess differs: WCPSS 2027-03-29..04-02 (grid V "
            "markers, no break name printed) vs Berlin Osterferien "
            "2027-03-22..04-02. (5) Berlin publishes Winterferien "
            "2027-02-01..06, Pfingstferien 2027-05-18..19, Sommerferien "
            "2027-07-01..08-14 and Herbstferien 2027-10-11..23; WCPSS "
            "publishes none of these four under those names — its summer break "
            "2027-06-10..08-22 is a DERIVED COMPLEMENT (WCPSS-COV-02, "
            "needs_human_verify true, the declared provisional span), never a "
            "printed table. (6) WCPSS prints US-federal-observance closures "
            "(MLK Day 2027-01-18, Memorial Day 2027-05-31, Labor Day "
            "2027-09-06, Veterans Day 2027-11-11, Thanksgiving recess "
            "2027-11-25..26) and an unnamed closure 2027-03-26; Berlin prints "
            "none of these. SHARED observance across the two host lanes: none "
            "on identical dates — every WCPSS break differs from every Berlin "
            "break.\n"
            "MAKE-UP WORKDAYS: WCPSS-SCH-04 (2027-02-15), WCPSS-SCH-08 "
            "(2027-04-05) and WCPSS-SCH-16 (2027-10-11) are kept verbatim in "
            "the store but excluded from every rendered span — the host tab's "
            "lanes filter by kind (public_holiday / school_holiday only), so a "
            "designated workday is never painted as a closure (the Portland "
            "PPS-SCH-09/10, DFW DISD-SCH-07/08 and CN 调休上班日 precedent).\n"
            "All host rows are copied verbatim from the pinned edition; no date "
            "was invented and no existing US row was re-graded."),
    }
    SIDECAR.write_text(canonical(sidecar), encoding="utf-8")
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store["holidays"] = rows
    store["coverage"] = cov
    store["holiday_registry"] = {
        "path": EDITION_REL,
        "sha256": ed_sha,
        "host_jurisdiction_id": HOST_SCHOOL_SCOPE,
        "base_jurisdiction_ids": list(BASE_IDS),
        "jurisdiction_ids": list(BASE_IDS) + [x for x in HOST_IDS if x not in BASE_IDS],
        "base_holiday_rows": len(base_rows),
        "holiday_rows": len(rows),
        "base_coverage_rows": len(base_cov),
        "coverage_rows": len(cov),
        "edition_copy": EDITION_REL,
        "edition_copy_sha256": ed_sha,
        "supplement": {
            "path": SIDECAR.name,
            "sha256": side_sha,
            "jurisdiction_ids": HOST_IDS,
            "holiday_rows": len(host_rows),
            "coverage_rows": len(host_cov),
            "note": ("The US federal public-holiday layer (US) and the Wake "
                     "County Public School System school layer "
                     "(US-NC:raleigh-durham) copied verbatim from the pinned "
                     "registry edition. US is also among the 32 comparison ids, "
                     "so the union is 33 unique scopes and the US rows are "
                     "stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    raise SystemExit(main())
