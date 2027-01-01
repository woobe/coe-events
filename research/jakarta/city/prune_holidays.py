#!/usr/bin/env python3
"""Prune the merged Jakarta store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (122 scopes, 1388 holiday rows,
428 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Indonesian host scopes (ID national public
holidays and ID:jakarta city school breaks), and records the host rows in
holiday-supplement.json with its own digest.

The Indonesia registry lane is TWO-tier: the national `ID` public-holiday
layer (25 rows, ID-PUB-01..25, the SKB 3 Menteri combined decree
1205/2026, 3/2026, 2/2026 2027 national-holiday and collective-leave list)
and the `ID:jakarta` city school layer (14 rows, JKT-SCH-01..14, the Kepdi
346/2026 Lampiran I school-year calendar). No intermediate state/region scope
exists in the pinned edition (unlike the Berlin three-layer
DE + DE-BE + DE:berlin lane). `ID` and `ID:jakarta` are NOT among the 32
comparison base ids, so the store's `jurisdiction_ids` union is 34 unique
scopes: 32 base + ID + ID:jakarta. The sidecar names both host scopes so the
national public layer and the city school layer are separable.

`host_jurisdiction_id` is the city school scope `ID:jakarta`. The host school
lane carries the ID:jakarta breaks (Libur Semester 1 Tahun Ajaran 2026/2027,
Libur Semester 2 Tahun Ajaran 2026/2027 and the twelve single-day national-
holiday closures); the national ID public rows are the host's public layer.
One school authority (ID:jakarta) publishes the city breaks — ID publishes no
school_holiday rows — so the same-stage >=75% merge rule has no board pair to
merge and every break prints as its own named bar keeping the authority's own
break name; the identical-date national/city single-day pairs render one bar
per class, each naming its own authority and source. The edition's 5
substitute_workday (调休) rows are all CN (2027-01-31, 2027-02-14, 2027-05-08,
2027-09-26, 2027-10-09) and sit outside the keep-set, so no make-up workday
enters a Jakarta holiday span; the ID host calendar prints none (the SKB
prints no substitution rule).

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/jakarta/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-b96a040f.json")
EDITION_REL = "references/editions/school_holidays-b96a040f.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["ID", "ID:jakarta"]
HOST_SCHOOL_SCOPE = "ID:jakarta"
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
                         len([r for r in rows if r["jurisdiction_id"] in HOST_IDS]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] in HOST_IDS]),
            "host_school_lane": len(host_school) > 0
                                and all(r["jurisdiction_id"] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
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
            "note": ("The shared registry carries 122 scopes (1388 holiday rows, 428 "
                     "coverage rows), including the ID and ID:jakarta layers. This "
                     "store keeps the 32 comparison ids as its base and the two "
                     "Indonesian host scopes in this sidecar; both the base rows and "
                     "the host rows are copied from the pinned edition without "
                     "rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Jakarta's host lane is ID + ID:jakarta under the shared "
                 "host_scope_ids rule. ID (the Indonesian national public-holiday "
                 "layer, 25 public_holiday rows ID-PUB-01..25 from the SKB 3 Menteri "
                 "combined decree 1205/2026, 3/2026, 2/2026 about the 2027 national "
                 "holidays and collective leave) and ID:jakarta (the city school "
                 "layer, 14 school_holiday rows JKT-SCH-01..14 from the Kepdi "
                 "346/2026 Lampiran I school-year calendar) are NOT among the 32 "
                 "comparison ids, so the store keeps exactly 34 unique scopes: the "
                 "32 base ids plus ID plus ID:jakarta. The registry's ID lane is "
                 "two-tier — no intermediate state/region scope exists in the "
                 "pinned edition (unlike Berlin's DE + DE-BE + DE:berlin "
                 "three-layer lane). The host school lane carries the ID:jakarta "
                 "breaks (Libur Semester 1 Tahun Ajaran 2026/2027 "
                 "2026-12-19..2027-01-02, Libur Semester 2 Tahun Ajaran 2026/2027 "
                 "2027-06-26..2027-07-10, and the twelve single-day national-"
                 "holiday closures); the national ID public rows are the host's "
                 "public layer. One school authority (ID:jakarta) publishes the "
                 "city breaks — ID publishes no school_holiday rows — so the "
                 "same-stage >=75% merge rule has no board pair to merge and every "
                 "break prints as its own named bar keeping the authority's own "
                 "break name. The edition's 5 substitute_workday (调休) rows are "
                 "all CN (2027-01-31, 2027-02-14, 2027-05-08, 2027-09-26, "
                 "2027-10-09) and sit outside the keep-set, so no make-up workday "
                 "enters a Jakarta holiday span; the ID host calendar prints none "
                 "(the SKB prints no substitution rule). All host rows are copied "
                 "verbatim from the pinned edition; no date was invented and no ID "
                 "row is re-graded."),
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
            "note": ("The Indonesian national public-holiday layer (ID) and the "
                     "Jakarta city school layer (ID:jakarta, host_jurisdiction_id) "
                     "copied verbatim from the pinned registry edition. Neither is "
                     "among the 32 comparison ids, so the union is 34 unique scopes "
                     "and both host layers are stored once each."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()