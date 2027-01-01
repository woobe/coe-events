#!/usr/bin/env python3
"""Prune the merged Edmonton store's holiday layer to the three-layer set.

The converter copies the whole pinned edition (135 scopes, 1550 holiday rows,
474 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the Alberta host scopes, and records the host rows in
`holiday-supplement.json` with its own digest.

HOST LANE — three layers, the Dallas-Fort Worth / Austin shape
---------------------------------------------------------------
Edmonton's host lane is:

* `CA`             — the Canada federal public-holiday layer (10 public_holiday
                     rows + 2 public_holiday_coverage rows), already among the
                     32 comparison ids;
* `CA-AB`          — the Alberta STATE public layer (14 public_holiday rows +
                     1 public_holiday_coverage row, Employment Standards Act —
                     Alberta general holidays), NOT among the 32 base ids;
* `CA-AB:edmonton` — the Edmonton Public Schools (EPSB) district school layer
                     (17 school_holiday rows + 3 school_holiday_coverage rows),
                     the host_jurisdiction_id, NOT among the 32 base ids.

The card body names "exactly the 34-id set — 32 comparison ids as base plus
`CA-AB` and `CA-AB:edmonton` (`CA` is already in the base)". `city_store.host_scope_ids()`
derives {CA, CA-AB, CA-AB:edmonton} from host_jurisdiction_id `CA-AB:edmonton`, so
the kept set is exactly the host rule's own output: 32 base + 2 non-base host
scopes = **34 deduplicated unique scopes**, 375 holiday rows (344 base + 31 host)
and 92 coverage rows (88 base + 4 host). No CA / CA-AB / CA-AB:edmonton row is
re-graded and no row is reworded.

MAKE-UP WORKDAYS (the 调休 analogue)
------------------------------------
The Alberta and EPSB calendars print NO `substitute_workday` rows: the CA family
carries zero of them. The pinned edition does carry 12 designated workdays, all
outside the Edmonton keep-set and therefore pruned out of this store —
CN x5 (row_id null), US-OR:portland PPS-SCH-09 and PPS-SCH-10, US-TX:dfw
DISD-SCH-07 and DISD-SCH-08, US-NC:raleigh-durham WCPSS-SCH-04, WCPSS-SCH-08
and WCPSS-SCH-16. The render-side probe asserts none of those row ids is painted
in any Edmonton span, and that no Edmonton span carries kind
`substitute_workday`.

AB-EDM-SCH-04 "Teachers' Convention (no students)" (2027-02-25..26, kind
`school_holiday`, grade `dated_table`) is NOT a make-up workday: it is a staff
workday on which students are off, so the board prints it as a school closure and
it is correctly painted as one. Its English gloss carries the distinction
("Teachers' Convention (staff workday; students off)").

The EPSB summer span is a DERIVED COMPLEMENT, never a printed table
-------------------------------------------------------------------
`CA-AB:edmonton` coverage row 2027-06-30..2027-08-29 carries
`needs_human_verify` true, and holiday row AB-EDM-SCH-09 (Summer Break) carries
`grade` rule_derived with the same flag. The store repeats both flags verbatim
rather than presenting the summer span as a printed table; the completeness gate
reads it as a named gap (fail-closed), never as an invention.

COMPARISON WITH VANCOUVER
--------------------------
Vancouver (vancouver-ca, host `CA-BC:vsb`) keeps 32 scopes, 339 holiday rows and
83 coverage rows, pinned to the OLDER edition `a573c1a2`, and carries NO
supplement — because both of its host scopes (`CA-BC` and `CA-BC:vsb`) are
already among the 32 comparison ids. Edmonton keeps the SAME 32-id base but adds
two host scopes that the base does not carry, so 34 scopes; 344 base + 31 host =
375 holiday rows and 88 base + 4 host = 92 coverage rows, pinned to the current
frozen edition `07e70224`. The 344/88 base figures are identical to Toronto's
(host `CA-ON:tdsb`, edition `3778bbbb`), so the base is stable and the whole
difference against Vancouver is the Alberta host lane plus five base rows of
edition drift (339 -> 344) between `a573c1a2` and `07e70224`.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/edmonton/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-07e70224.json")
EDITION_REL = "references/editions/school_holidays-07e70224.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["CA", "CA-AB", "CA-AB:edmonton"]
HOST_SCHOOL_SCOPE = "CA-AB:edmonton"
# the host scopes that are NOT already among the 32 comparison ids
NON_BASE_HOST_IDS = ["CA-AB", "CA-AB:edmonton"]
# the edition's designated workdays, all outside the Edmonton keep-set
FOREIGN_SUBSTITUTE_ROW_IDS = ["PPS-SCH-09", "PPS-SCH-10", "DISD-SCH-07", "DISD-SCH-08",
                              "WCPSS-SCH-04", "WCPSS-SCH-08", "WCPSS-SCH-16"]
CHECKED_ON = "2026-12-14"

DIFFERING_BREAKS = (
    "DIFFERING SCHOOL BREAKS (named, EPSB `CA-AB:edmonton` vs Vancouver School Board "
    "`CA-BC:vsb`): (1) EPSB publishes FOURTEEN single-day and two-day closures that "
    "VSB does not publish as school rows at all — VSB prints only the three "
    "multi-day breaks. The EPSB-only rows are AB-EDM-SCH-02 New Year's Day "
    "2027-01-01, AB-EDM-SCH-03 Family Day 2027-02-15, AB-EDM-SCH-04 Teachers' "
    "Convention (no students) 2027-02-25..26, AB-EDM-SCH-05 Good Friday "
    "2027-03-26, AB-EDM-SCH-06 Easter Monday 2027-03-29, AB-EDM-SCH-08 Victoria "
    "Day 2027-05-24, AB-EDM-SCH-10 Labour Day 2027-09-06, AB-EDM-SCH-11 National "
    "Day for Truth and Reconciliation 2027-09-30, AB-EDM-SCH-12 Thanksgiving "
    "2027-10-11, AB-EDM-SCH-13 Remembrance Day 2027-11-11, AB-EDM-SCH-14 "
    "Christmas Day 2027-12-25, AB-EDM-SCH-15 Boxing Day 2027-12-26 and "
    "AB-EDM-SCH-17 New Year's Day 2028-01-01. (2) SPRING BREAK bounds differ: "
    "EPSB AB-EDM-SCH-07 2027-03-30..2027-04-02 vs VSB 2027-03-15..2027-03-25, and "
    "VSB publishes a 2028 Spring Break 2028-03-13..24 that the kept EPSB rows do "
    "not carry. (3) SUMMER BREAK bounds differ: EPSB AB-EDM-SCH-09 "
    "2027-06-30..2027-08-29 (grade rule_derived, needs_human_verify true, a "
    "derived complement of the printed operational-day bounds) vs VSB "
    "2027-07-01..2027-09-05 (needs_human_verify true). (4) EPSB publishes "
    "Teachers' Convention (no students) 2027-02-25..26, a staff workday with "
    "students off; VSB has no analogue. SHARED breaks: Winter Break "
    "2026-12-21..2026-12-31 (EPSB AB-EDM-SCH-01) and Winter Break "
    "2027-12-20..2027-12-31 (EPSB AB-EDM-SCH-16) are published by BOTH boards on "
    "identical dates.\n"
    "DIFFERING PROVINCIAL PUBLIC LAYERS (named, `CA-AB` Alberta vs `CA-BC` British "
    "Columbia): CA-AB prints 14 rows against CA-BC's 11. CA-AB names "
    "'Alberta Family Day' 2027-02-15 where CA-BC names 'Family Day' on the same "
    "date; CA-AB marks Heritage Day 2027-08-02, Easter Monday 2027-03-29, National "
    "Day for Truth and Reconciliation 2027-09-30 and Boxing Day 2027-12-26 as "
    "OPTIONAL general holidays, none of which CA-BC marks optional; CA-BC prints "
    "'B.C. Day' 2027-08-02 where CA-AB prints 'Heritage Day' on the same date. "
    "The Canada federal `CA` layer (10 rows) is identical in both stores."
)

NOTE = (
    "Edmonton's host lane is CA + CA-AB + CA-AB:edmonton under the shared "
    "host_scope_ids rule. CA (the Canada federal public-holiday layer, 10 "
    "public_holiday rows + 2 public_holiday_coverage rows) is already among the "
    "32 comparison ids; CA-AB (the Alberta state public layer, 14 public_holiday "
    "rows + 1 public_holiday_coverage row, Employment Standards Act — Alberta "
    "general holidays) and CA-AB:edmonton (the Edmonton Public Schools district "
    "school layer, 17 school_holiday rows + 3 school_holiday_coverage rows, EPSB "
    "2026-27 School Year Calendar) are kept out of base_jurisdiction_ids so the "
    "base stays the 32 comparison ids every other city carries. The store "
    "therefore keeps exactly 34 deduplicated unique scopes: the 32 base ids plus "
    "CA-AB and CA-AB:edmonton — 375 holiday rows (344 base + 31 host) and 92 "
    "coverage rows (88 base + 4 host). host_jurisdiction_id is CA-AB:edmonton.\n"
    + DIFFERING_BREAKS + "\n"
    "MAKE-UP WORKDAYS: the CA family prints none. The edition's 12 "
    "substitute_workday rows all sit outside the keep-set and are pruned out of "
    "this store — CN x5 (row_id null), US-OR:portland PPS-SCH-09/PPS-SCH-10, "
    "US-TX:dfw DISD-SCH-07/DISD-SCH-08, US-NC:raleigh-durham WCPSS-SCH-04/"
    "WCPSS-SCH-08/WCPSS-SCH-16. The host tab's lanes filter by kind "
    "(public_holiday / school_holiday only), so a designated workday would never "
    "be painted as a closure even if one were kept (the Portland PPS-SCH-09/10 "
    "and CN 调休上班日 precedent).\n"
    "All host rows are copied verbatim from the pinned edition 07e70224; no date "
    "was invented and no existing CA / CA-AB / CA-AB:edmonton row was re-graded."
)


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
        ca_family_substitutes = [r for r in edition["holidays"]
                                if r.get("kind") == "substitute_workday"
                                and str(r.get("jurisdiction_id") or "").startswith("CA")]
        foreign = sorted(r.get("row_id") for r in edition["holidays"]
                         if r.get("kind") == "substitute_workday"
                         and r.get("row_id"))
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
            "no_ca_family_substitutes": len(ca_family_substitutes) == 0,
            "foreign_substitutes_pruned": sorted(foreign) == sorted(FOREIGN_SUBSTITUTE_ROW_IDS)
                                          and not any(
                                              r.get("row_id") in FOREIGN_SUBSTITUTE_ROW_IDS
                                              for r in store["holidays"]),
            "ca_rows_verbatim": all(canonical(r) in
                                    {canonical(x) for x in edition["holidays"]}
                                    for r in store["holidays"]
                                    if r["jurisdiction_id"] in ("CA", "CA-AB",
                                                                "CA-AB:edmonton")),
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
            print("{:28s} {}".format(name, "OK" if ok else "FAIL"))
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
            "note": ("The shared registry carries 135 scopes (1550 holiday rows, "
                     "474 coverage rows), including the Canada federal public "
                     "layer, the CA-AB Alberta state public layer and the "
                     "CA-AB:edmonton EPSB school layer. This store keeps the 32 "
                     "comparison ids as its base and the three host scopes in "
                     "this sidecar; both the base rows and the host rows are "
                     "copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": NOTE,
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
            "note": ("The Canada federal public-holiday layer (CA), the Alberta "
                     "state public layer (CA-AB) and the EPSB district school "
                     "layer (CA-AB:edmonton) copied verbatim from the pinned "
                     "registry edition. CA is also among the 32 comparison ids, "
                     "so the union is 34 unique scopes and the CA rows are "
                     "stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()