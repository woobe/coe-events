#!/usr/bin/env python3
"""Prune the merged Portland store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (132 scopes, 1511 holiday rows,
468 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the host school scope US-OR:portland, and records the
host rows in holiday-supplement.json with its own digest.

Portland's host lane is US (federal public) + US-OR:portland (city school) —
the registry carries NO US-OR state layer, so none is invented. US is already
among the 32 comparison ids (the Seattle/Atlanta base carries it), so the
store's `jurisdiction_ids` union is 33 unique scopes: the 32 base ids plus
US-OR:portland. The card body names "32 comparison ids as base plus US and
US-OR:portland (34 ids)"; US is one of the 32 base ids, so the deduplicated
union is 33 — the same relationship Seattle's US/US-WA/US-WA:sps layers have
to the base, and the Atlanta three-layer shape minus the state layer.

The sidecar still names BOTH host scopes (US + US-OR:portland) so the federal
public layer and the city school layer are separable. `host_jurisdiction_id`
is the city school scope US-OR:portland (the 8 school_holiday rows PPS-SCH-01
..08 + 2 substitute_workday rows PPS-SCH-09..10 the HOL-US-OR card t_a2ebce38
added; the wave-1 merge card landed them in edition e03d9ce2).

The 2 substitute_workday rows (Possible Snow Make-up Day 2027-06-09..11
PPS-SCH-09; the February compound marker 2027-02-15 PPS-SCH-10) are kept
verbatim in the store but are excluded from every rendered span: the host tab's
lanes filter by kind (public_holiday / school_holiday only), so a designated
workday is never painted as a closure (the CN 调休上班日 precedent).

The PPS 2027-28 District Calendar is unpublished at the access date: the
summer-break end, the 2027-28 autumn break and the 2027-28 winter break are a
pending gap (PPS-COV-02, absence_kind 'pending'), never inferred. The pinned
edition's coverage array carries PPS-COV-01 (attested, 2027-01-01..2027-06-11)
for US-OR:portland; PPS-COV-02 lives in the coverage ledger, not the edition's
coverage array, so the completeness gate reads the pending breaks as a named
gap (fail-closed).

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/portland/city"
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
HOST_IDS = ["US", "US-OR:portland"]
HOST_SCHOOL_SCOPE = "US-OR:portland"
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
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"],
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"],
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep),
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] == HOST_SCHOOL_SCOPE]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] == HOST_SCHOOL_SCOPE]),
            "host_school_lane": len(host_school) > 0
                                and all(r["jurisdiction_id"] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
            "substitute_workdays_kept": len([r for r in host_rows
                                             if r.get("kind") == "substitute_workday"]) == 2,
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
            print("{:22s} {}".format(name, "OK" if ok else "FAIL"))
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
                     "and the US-OR:portland city school layer the wave-1 merge "
                     "card landed. This store keeps the 32 comparison ids as its "
                     "base and the two host scopes in this sidecar; both the base "
                     "rows and the host rows are copied from the pinned edition "
                     "without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Portland's host lane is US + US-OR:portland under the shared "
                 "host_scope_ids rule. US (the US federal public-holiday layer, "
                 "12 public_holiday rows) is already among the 32 comparison ids, "
                 "so the store keeps exactly 33 unique scopes: the 32 base ids "
                 "plus US-OR:portland. The US-OR:portland layer is the city school "
                 "scope (host_jurisdiction_id): the 8 school_holiday rows "
                 "(PPS-SCH-01..08) and 2 substitute_workday rows (PPS-SCH-09..10) "
                 "the HOL-US-OR card t_a2ebce38 added from the PPS 2026-27 "
                 "District Calendar (board-adopted 2026-02-10), landed in edition "
                 "e03d9ce2 by the wave-1 merge card. The registry carries no US-OR "
                 "state layer, so none is invented. The host school lane carries "
                 "the district US-OR:portland; the national US rides the public "
                 "lane; a single-authority school lane publishes no cross-authority "
                 "same-stage pair, so the >=75% merge rule folds nothing here — the "
                 "US federal holidays PPS also closes on (Martin Luther King Jr. "
                 "Day 2027-01-18, Presidents' Day 2027-02-15, Memorial Day "
                 "2027-05-31) are separate public and school bars, each named by "
                 "its own authority. The 2 substitute_workday rows (Possible Snow "
                 "Make-up Day 2027-06-09..11 PPS-SCH-09; the February compound "
                 "marker 2027-02-15 PPS-SCH-10) are kept verbatim in the store but "
                 "excluded from every rendered span (the host tab's lanes filter by "
                 "kind: public_holiday / school_holiday only — a designated "
                 "workday is never painted as a closure, the CN 调休上班日 "
                 "precedent). Compared with Seattle (US-WA:sps, 7 school rows: "
                 "Thanksgiving & Native American Heritage Day x2, Winter Break x2, "
                 "Mid-Winter Break, Spring Break, Summer Break), the differing PPS "
                 "school breaks are: PPS publishes Martin Luther King Jr. Day, "
                 "Staff Days (Grading and Planning) x2, Presidents' Day and "
                 "Memorial Day as student closures plus 2 snow make-up substitute "
                 "workdays, which SPS does not; SPS instead publishes Mid-Winter "
                 "Break and Thanksgiving & Native American Heritage Day x2, which "
                 "PPS does not in the 2027 window (the PPS 2027-28 calendar is "
                 "unpublished). Spring Break (PPS 2027-03-22..26 vs SPS "
                 "2027-04-12..16), Summer Break (PPS 2027-06-12..end pending vs "
                 "SPS 2027-06-24..2027-08-25) and the Winter Break bounds differ. "
                 "All host rows are copied verbatim from the pinned edition; no "
                 "date was invented and no US row was re-graded."),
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
            "note": ("The US federal public-holiday layer (US) and the Portland "
                     "city school layer (US-OR:portland, the PPS 2026-27 District "
                     "Calendar) copied verbatim from the pinned registry edition. "
                     "US is also among the 32 comparison ids, so the union is 33 "
                     "unique scopes and the US rows are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()