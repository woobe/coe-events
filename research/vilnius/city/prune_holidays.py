#!/usr/bin/env python3
"""Prune the merged Vilnius store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (134 scopes, 1539 holiday rows,
472 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Lithuanian host scopes (`LT` and
`LT:vilnius`), and records the host rows in holiday-supplement.json with its
own digest.

Neither `LT` nor `LT:vilnius` is among the 32 comparison ids, so the store's
`jurisdiction_ids` union is 34 unique scopes: 32 base + `LT` + `LT:vilnius`
(the Geneva S1 two-layer-outside-base pattern). The sidecar names both host
scopes so the national public layer and the city school layer are separable.

The host tab carries BOTH Lithuanian layers: the national `LT` public layer
(the Darbo kodeksas 123 straipsnis 'Švenčių dienos' rows the HOL-LT national
public layer card t_ee590343 added: 15 public_holiday rows LT-PUB-01..15 plus
2 public_holiday_coverage rows) and the city `LT:vilnius` school layer (the
approved fragment references/holiday-fragments/lt-vilnius.json, card
t_b4beea8c APPROVED round 1: 7 school_holiday rows LT-VIL-SCH-01..07 plus 1
school_holiday_coverage row LT-VIL-COV-01). `host_jurisdiction_id` is the
city school scope `LT:vilnius`. The engine's merge rules apply unchanged:
same-authority overlapping school rows are one break period (one bar on the
union, every component in `variants`), and same-country same-stage spans
overlapping >=75% of their union merge into one bar naming every authority
(SPANS_SCHOOL_MERGE_OVERLAP = 0.75). Vilnius's school lane carries one
authority (LT:vilnius), so its overlapping grade-band rows (the three summer
variants, the two spring Easter variants) merge within the authority; no
cross-authority pair exists to merge.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/vilnius/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-a7ca434d.json")
EDITION_REL = "references/editions/school_holidays-a7ca434d.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["LT", "LT:vilnius"]
HOST_SCHOOL_SCOPE = "LT:vilnius"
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
                                and {r["jurisdiction_id"] for r in host_public} == {"LT"},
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
            "note": ("The shared registry carries 134 scopes (1539 holiday rows, 472 "
                     "coverage rows), including the LT and LT:vilnius layers. "
                     "This store keeps the 32 comparison ids as its base and the two "
                     "Lithuanian host scopes in this sidecar; both the base rows and "
                     "the host rows are copied from the pinned edition without "
                     "rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Vilnius's host lane is LT + LT:vilnius under the shared "
                 "host_scope_ids rule. LT (the Lithuanian national public-holiday "
                 "layer — the Darbo kodeksas 123 straipsnis 'Švenčių dienos' rows "
                 "the HOL-LT national public layer card t_ee590343 added: 15 "
                 "public_holiday rows LT-PUB-01..15 plus 2 public_holiday_coverage "
                 "rows LT-COV-01/02) and LT:vilnius (the Vilnius city school layer: "
                 "7 school_holiday rows LT-VIL-SCH-01..07 plus 1 "
                 "school_holiday_coverage row LT-VIL-COV-01, the approved fragment "
                 "references/holiday-fragments/lt-vilnius.json, card t_b4beea8c "
                 "APPROVED round 1) are both outside the 32 comparison ids, so the "
                 "store keeps exactly 34 unique scopes: the 32 base ids plus LT and "
                 "LT:vilnius (the Geneva S1 two-layer-outside-base pattern). The "
                 "host tab carries both layers: the national LT public rows and the "
                 "city LT:vilnius school rows. Vilnius's 2027 school breaks "
                 "(Žiemos (Kalėdų) atostogos / Winter (Christmas) Break "
                 "21.12.2026-03.01.2027, Žiemos atostogos / Winter Break (February) "
                 "15-21.02.2027, Pavasario (Velykų) atostogos 0-8 kl. + I-III G kl. "
                 "/ Spring (Easter) Break grades 0-8 and gymnasium I-II "
                 "22-29.03.2027, Pavasario (Velykų) atostogos III-IV G kl. / Spring "
                 "(Easter) Break gymnasium III-IV 29.03-04.04.2027, Vasaros "
                 "atostogos 0-4 kl. / Summer Break grades 0-4 05.06-31.08.2027, "
                 "Vasaros atostogos 5-8 kl. + I-III G kl. / Summer Break grades 5-8 "
                 "and gymnasium I-III 12.06-31.08.2027, Vasaros atostogos IV G kl. / "
                 "Summer Break gymnasium IV 29.05-31.08.2027) differ from every "
                 "Berlin break (Weihnachtsferien 23.12.2026-02.01.2027, Winterferien "
                 "01.02-06.02.2027, Osterferien 22.03-02.04.2027, the school-free "
                 "day after Ascension 07.05.2027, Pfingstferien 18.19.05.2027, "
                 "Sommerferien 01.07-14.08.2027, Herbstferien 11.10-23.10.2027, "
                 "Weihnachtsferien 22.12-31.12.2027) — different country, different "
                 "authority, no shared break period. The engine's merge rules apply "
                 "unchanged: same-authority overlapping school rows are one break "
                 "period (one bar on the union, every component record in "
                 "variants), and same-country same-stage spans overlapping >=75% of "
                 "their union merge into one bar naming every authority "
                 "(SPANS_SCHOOL_MERGE_OVERLAP = 0.75). Vilnius's school lane carries "
                 "one authority (LT:vilnius), so its overlapping grade-band rows "
                 "(the three summer variants, the two spring Easter variants) merge "
                 "within the authority and keep the authority's own break name; no "
                 "cross-authority pair exists to merge. All host rows are copied "
                 "verbatim from the pinned edition; no date was invented and no "
                 "existing LT:vilnius row was re-graded."),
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
            "note": ("The Lithuanian national public-holiday layer (LT, the "
                     "Darbo kodeksas 123 straipsnis rows) and the Vilnius city "
                     "school layer (LT:vilnius, the approved fragment rows) copied "
                     "verbatim from the pinned registry edition. Neither scope is "
                     "among the 32 comparison ids, so the union is 34 unique "
                     "scopes and both host layers are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()