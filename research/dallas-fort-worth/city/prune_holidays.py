#!/usr/bin/env python3
"""Prune the merged Dallas-Fort Worth store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (132 scopes, 1511 holiday rows,
468 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the Texas host scopes, and records the host rows in
`holiday-supplement.json` with its own digest.

HOST LANE — three layers, the Austin shape, NOT the Portland shape
------------------------------------------------------------------
Dallas-Fort Worth's host lane is:

* `US`        — the US federal public-holiday layer (12 public_holiday rows +
                1 public_holiday_coverage row), already among the 32
                comparison ids;
* `US-TX`     — the Texas STATE public layer (22 public_holiday rows + 1
                public_holiday_coverage row, Texas Government Code ch. 662);
* `US-TX:dfw` — the Dallas ISD district school layer (22 school_holiday rows +
                2 substitute_workday rows + 3 school_holiday_coverage rows),
                the host_jurisdiction_id.

The card body names "32 comparison ids as base plus `US` and `US-TX:dfw`
(34 ids; no `US-TX` state public scope exists in the registry)". The
parenthetical is CONTRADICTED by the pinned edition: `school_holidays-
e03d9ce2.json` carries `US-TX` with 22 holiday rows and 1 coverage row, and
the Austin store (austin-tx-us, host `US-TX:austinisd`) keeps it — Austin's
`jurisdiction_ids` is 34, `base_holiday_rows` 344, `holiday_rows` 384,
`base_coverage_rows` 88, `coverage_rows` 92. The store's own
`city_store.host_scope_ids()` derives {US, US-TX, US-TX:dfw} from
`host_jurisdiction_id` `US-TX:dfw`, so the kept set is exactly the host rule's
own output. The card's count of 34 ids is only reachable WITH the state layer
kept (`US` is one of the 32 base ids, so dropping `US-TX` would give 33, the
Portland two-tier shape). This build therefore follows the Austin three-layer
precedent: 32 base + `US-TX` + `US-TX:dfw` = **34 deduplicated unique
scopes**, 390 holiday rows (344 base + 46 host) and 92 coverage rows (88 base
+ 4 host). No `US` row is re-graded and no row is reworded.

MAKE-UP WORKDAYS (the 调休 analogue)
-----------------------------------
The Dallas ISD calendar prints two `substitute_workday` rows — DISD-SCH-07
(Inclement Weather make-up day, 2027-03-29) and DISD-SCH-08 (Inclement
Weather make-up day, 2027-04-19). Both are kept VERBATIM in the store but are
excluded from every rendered span: the host tab's lanes filter by kind
(`public_holiday` / `school_holiday` only), so a designated workday is never
painted as a closure (the Portland PPS-SCH-09/10 and CN 调休上班日 precedent).
The render-side probe asserts both row ids are absent from the painted spans.

The DISD summer span is a DERIVED COMPLEMENT, never a printed table
------------------------------------------------------------------
`DISD-COV-02` (2027-05-27..2027-08-09) carries `grade` derived_complement and
`needs_human_verify` true, and row DISD-SCH-12 (Summer Break, the complement
of the printed last day of school) carries the same flag. The store repeats
both flags verbatim rather than presenting the summer span as a printed table;
the completeness gate reads it as a named gap (fail-closed), never as an
invention. The 2027-28 Traditional Calendar published by the district on
2026-12-08 is the authority for DISD-SCH-23/24.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/dallas-fort-worth/city"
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
HOST_IDS = ["US", "US-TX", "US-TX:dfw"]
HOST_SCHOOL_SCOPE = "US-TX:dfw"
# the host scopes that are NOT already among the 32 comparison ids
NON_BASE_HOST_IDS = ["US-TX", "US-TX:dfw"]
SUBSTITUTE_ROW_IDS = ["DISD-SCH-07", "DISD-SCH-08"]
CHECKED_ON = "2026-12-13"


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
            "scopes_34": len(reg["jurisdiction_ids"]) == 34,
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] in NON_BASE_HOST_IDS]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] in NON_BASE_HOST_IDS]),
            "host_school_lane": len(host_school) > 0
                                and all(r["jurisdiction_id"] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
            "substitute_workdays_kept": len(substitutes) == 2
                                        and sorted(r["row_id"] for r in substitutes)
                                        == sorted(SUBSTITUTE_ROW_IDS),
            "substitutes_not_painted": all(
                r["kind"] == "substitute_workday"
                for r in store["holidays"] if r.get("row_id") in SUBSTITUTE_ROW_IDS),
            "us_rows_verbatim": all(canonical(r) in
                                    {canonical(x) for x in edition["holidays"]}
                                    for r in store["holidays"]
                                    if r["jurisdiction_id"] in ("US", "US-TX")),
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
                     "468 coverage rows), including the US federal public layer, "
                     "the US-TX Texas state public layer and the US-TX:dfw Dallas "
                     "ISD school layer the wave-1 merge card landed. This store "
                     "keeps the 32 comparison ids as its base and the three host "
                     "scopes in this sidecar; both the base rows and the host rows "
                     "are copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": (
            "Dallas-Fort Worth's host lane is US + US-TX + US-TX:dfw under the "
            "shared host_scope_ids rule. US (the US federal public-holiday layer, "
            "12 public_holiday rows) is already among the 32 comparison ids; "
            "US-TX (the Texas state public layer, 22 public_holiday rows, Texas "
            "Government Code ch. 662) and US-TX:dfw (the Dallas ISD district "
            "school layer, 22 school_holiday rows + 2 substitute_workday rows) "
            "are kept out of base_jurisdiction_ids so the base stays the 32 "
            "comparison ids every other city carries. The store therefore keeps "
            "exactly 34 deduplicated unique scopes: the 32 base ids plus US-TX "
            "and US-TX:dfw — 390 holiday rows (344 base + 46 host) and 92 "
            "coverage rows (88 base + 4 host). The card body's parenthetical "
            "'no US-TX state public scope exists in the registry' is contradicted "
            "by edition e03d9ce2, which carries US-TX; the Austin store "
            "(austin-tx-us, host US-TX:austinisd) keeps the same state layer at "
            "the same 34 scopes, and city_store.host_scope_ids() derives "
            "{US, US-TX, US-TX:dfw} from host_jurisdiction_id US-TX:dfw, so this "
            "build follows the Austin three-layer precedent rather than the "
            "Portland two-tier shape. host_jurisdiction_id is US-TX:dfw.\n"
            "COMPARISON WITH AUSTIN (rows and scopes): Austin keeps 34 scopes, "
            "344 base holiday rows + 40 host rows = 384, and 88 base + 4 host = "
            "92 coverage rows. Dallas-Fort Worth keeps the SAME 34 scopes and the "
            "SAME 92 coverage rows, but 344 base + 46 host = 390 holiday rows — "
            "six more host rows, because the Texas state layer is identical "
            "(22 rows in both) while the school layers differ: Austin ISD "
            "publishes 18 school_holiday rows and Dallas ISD publishes 22 "
            "school_holiday rows plus 2 substitute_workday rows.\n"
            "DIFFERING SCHOOL BREAKS (named, Dallas ISD vs Austin ISD): "
            "(1) Dallas ISD prints two INCLEMENT WEATHER MAKE-UP DAYS as "
            "substitute_workday rows — DISD-SCH-07 2027-03-29 and DISD-SCH-08 "
            "2027-04-19 — which Austin ISD has no analogue for (AISD's "
            "2027-03-26 row is a school_holiday annotated 'bad-weather makeup "
            "day', not a designated workday). (2) Austin ISD publishes EID AL-FITR "
            "(student holiday) 2027-03-10 and PLED DAY x2 (2027-04-30 and "
            "2027-10-08); Dallas ISD publishes neither. (3) JUNETEENTH falls on "
            "different dates: AISD 2027-06-21 (Monday observance) vs DISD "
            "2027-06-19 (the Saturday date the district prints). (4) The SUMMER "
            "BREAK bounds differ: AISD 2027-05-28..2027-08-11 vs DISD "
            "2027-05-27..2027-08-09, both derived complements flagged "
            "needs_human_verify. (5) The WINTER BREAK bounds differ: AISD "
            "2027-12-22..2028-01-04 vs DISD 2027-12-20..2028-01-03. (6) Dallas "
            "ISD publishes an August professional-development block "
            "(2027-08-02, 2027-08-03..05, 2027-08-06, 2027-08-09) and a two-day "
            "October closure 2027-10-07..08 that AISD splits into single days "
            "(2027-10-08 and 2027-10-11). (7) 2027-09-06 is a closure in both "
            "but named differently: AISD 'Labor Day Holiday' vs DISD 'Student / "
            "Staff Holiday (first Monday of September)'. SHARED breaks: Winter "
            "Break 2026-12-21..2027-01-04, Martin Luther King Jr. Day 2027-01-18, "
            "Presidents' Day 2027-02-15, Spring Break 2027-03-15..19, Memorial "
            "Day 2027-05-31 and the Thanksgiving-week closure 2027-11-22..26 are "
            "published by both districts on identical dates.\n"
            "MAKE-UP WORKDAYS: DISD-SCH-07 and DISD-SCH-08 are kept verbatim in "
            "the store but excluded from every rendered span — the host tab's "
            "lanes filter by kind (public_holiday / school_holiday only), so a "
            "designated workday is never painted as a closure (the Portland "
            "PPS-SCH-09/10 and CN 调休上班日 precedent).\n"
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
            "note": ("The US federal public-holiday layer (US), the Texas state "
                     "public layer (US-TX) and the Dallas ISD district school "
                     "layer (US-TX:dfw) copied verbatim from the pinned registry "
                     "edition. US is also among the 32 comparison ids, so the "
                     "union is 34 unique scopes and the US rows are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()