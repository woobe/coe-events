#!/usr/bin/env python3
"""Prune the merged Tallinn store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (133 scopes, 1524 holiday rows,
470 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Estonian host scopes (`EE` and
`EE:tallinn`), and records the host rows in holiday-supplement.json with its
own digest.

Neither `EE` nor `EE:tallinn` is among the 32 comparison ids, so the store's
`jurisdiction_ids` union is 34 unique scopes: 32 base + `EE` + `EE:tallinn`
(the Geneva S1 two-layer-outside-base pattern). The sidecar names both host
scopes so the national public layer and the city school layer are separable.

The host tab carries BOTH Estonian layers: the national `EE` public layer (the
Pühade ja tähtpäevade seadus (PTS) rows the HOL-EE national public layer card
t_7b85b541 added: 13 public_holiday rows EE-PUB-01..13 plus 2
public_holiday_coverage rows EE-COV-01..02) and the city `EE:tallinn` school
layer (the approved fragment references/holiday-fragments/ee-tallinn.json,
card t_b1ee2234 APPROVED round 1: 6 school_holiday rows EE-TAL-SCH-01..06
plus 6 school_holiday_coverage rows EE-TAL-COV-01..06). `host_jurisdiction_id`
is the city school scope `EE:tallinn`. The engine's merge rules apply
unchanged: same-authority overlapping school rows are one break period (one
bar on the union, every component in `variants`), and same-country same-stage
spans overlapping >=75% of their union merge into one bar naming every
authority (SPANS_SCHOOL_MERGE_OVERLAP = 0.75). Tallinn's school lane carries
one authority (EE:tallinn) and its six printed breaks do not overlap one
another, so no merge fires within the authority; the national EE public rows
are a different class (public vs school), so no cross-authority pair exists to
merge either. Every existing EE:tallinn row is copied verbatim; none is
re-graded.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/tallinn/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-1838bd48.json")
EDITION_REL = "references/editions/school_holidays-1838bd48.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["EE", "EE:tallinn"]
HOST_SCHOOL_SCOPE = "EE:tallinn"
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

    keep = set(BASE_IDS) | set(HOST_IDS)
    host_rows = [r for r in edition["holidays"] if r["jurisdiction_id"] in HOST_IDS]
    host_cov = [r for r in edition["coverage"] if r["jurisdiction_id"] in HOST_IDS]

    if args.check:
        rows = [r for r in store["holidays"] if r["jurisdiction_id"] in keep]
        cov = [r for r in store["coverage"] if r["jurisdiction_id"] in keep]
        reg = store["holiday_registry"]
        side = json.loads(SIDECAR.read_text(encoding="utf-8"))
        side_digest = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
        host_public = [r for r in host_rows if r.get("kind") == "public_holiday"]
        host_school = [r for r in host_rows if r.get("kind") == "school_holiday"]
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"],
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"],
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep),
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] in HOST_IDS]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] in HOST_IDS]),
            "host_public_lane": bool(host_public)
                                and {r["jurisdiction_id"] for r in host_public} == {"EE"},
            "host_school_lane": bool(host_school)
                                and {r["jurisdiction_id"] for r in host_school} == {HOST_SCHOOL_SCOPE},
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
            print("{:20s} {}".format(name, "OK" if ok else "FAIL"))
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
            "note": ("The shared registry carries 133 scopes (1524 holiday rows, "
                     "470 coverage rows), including the EE and EE:tallinn layers. "
                     "This store keeps the 32 comparison ids as its base and the two "
                     "Estonian host scopes in this sidecar; both the base rows and "
                     "the host rows are copied from the pinned edition without "
                     "rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Tallinn's host lane is EE + EE:tallinn under the shared "
                 "host_scope_ids rule. EE (the Estonian national public-holiday "
                 "layer — the Pühade ja tähtpäevade seadus (PTS) rows the HOL-EE "
                 "national public layer card t_7b85b541 added: 13 public_holiday "
                 "rows EE-PUB-01..13 plus 2 public_holiday_coverage rows "
                 "EE-COV-01/02) and EE:tallinn (the Tallinn city school layer: "
                 "6 school_holiday rows EE-TAL-SCH-01..06 plus 6 "
                 "school_holiday_coverage rows EE-TAL-COV-01..06, the approved "
                 "fragment references/holiday-fragments/ee-tallinn.json, card "
                 "t_b1ee2234 APPROVED round 1) are both outside the 32 comparison "
                 "ids, so the store keeps exactly 34 unique scopes: the 32 base "
                 "ids plus EE and EE:tallinn (the Geneva S1 two-layer-outside-base "
                 "pattern). The host tab carries both layers: the national EE "
                 "public rows and the city EE:tallinn school rows. Tallinn's 2027 "
                 "school breaks (II vaheaeg 2026/2027. õppeaastal / Winter "
                 "(Christmas) Break 2026/2027 21.12.2026-03.01.2027, III vaheaeg "
                 "2026/2027. õppeaastal / Winter Break (February) 2027 "
                 "22-28.02.2027, IV vaheaeg (v.a 12. klass) 2026/2027. õppeaastal / "
                 "Spring Break 2027 (except grade 12) 12-18.04.2027, V vaheaeg "
                 "(v.a lõpuklassid) 2026/2027. õppeaastal / Summer Break 2027 "
                 "(except graduating classes) 09.06-31.08.2027, I vaheaeg "
                 "2027/2028. õppeaastal / Autumn Break 2027 25-31.10.2027, II "
                 "vaheaeg 2027/2028. õppeaastal / Winter (Christmas) Break "
                 "2027/2028 23.12.2027-09.01.2028) differ from every Berlin break "
                 "(Weihnachtsferien 23.12.2026-02.01.2027, Winterferien "
                 "01.02-06.02.2027, Osterferien 22.03-02.04.2027, the school-free "
                 "day after Ascension 07.05.2027, Pfingstferien 18.19.05.2027, "
                 "Sommerferien 01.07-14.08.2027, Herbstferien 11.10-23.10.2027, "
                 "Weihnachtsferien 22.12-31.12.2027) — different country, "
                 "different authority, no shared break period: the two German "
                 "host layers DE/DE-BE are already among the 32 comparison ids, "
                 "while EE and EE:tallinn are not. The engine's merge rules apply "
                 "unchanged: same-authority overlapping school rows are one break "
                 "period (one bar on the union, every component record in "
                 "variants), and same-country same-stage spans overlapping >=75% "
                 "of their union merge into one bar naming every authority "
                 "(SPANS_SCHOOL_MERGE_OVERLAP = 0.75). Tallinn's school lane "
                 "carries one authority (EE:tallinn) and its six printed breaks "
                 "do not overlap one another, so no merge fires within the "
                 "authority; the national EE public rows are a different class "
                 "(public vs school), so no cross-authority pair exists to merge "
                 "either. All host rows are copied verbatim from the pinned "
                 "edition; no date was invented and no existing EE:tallinn row "
                 "was re-graded."),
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
            "note": ("The Estonian national public-holiday layer (EE, the PTS "
                     "rows) and the Tallinn city school layer (EE:tallinn, the "
                     "approved fragment rows) copied verbatim from the pinned "
                     "registry edition 1838bd48. Neither scope is among the 32 "
                     "comparison ids, so the union is 34 unique scopes and both "
                     "host layers are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()