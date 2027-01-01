#!/usr/bin/env python3
"""Prune the merged Shenzhen store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (123 scopes, 1392 holiday rows,
430 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Chinese host scopes the registry actually
prints for Shenzhen — `CN` (the national public-holiday layer, 13 rows: 8
public_holiday + 5 substitute_workday 调休 rows, 2 coverage rows) and
`CN:shenzhen` (the city school layer, 4 school_holiday rows SZ-SCH-01..04 +
2 school_holiday_coverage rows SZ-COV-01..02). The registry carries NO
Guangdong intermediate row for Shenzhen, so none is added: the keep-set is
the 32 comparison ids + CN + CN:shenzhen = 34 unique scopes, and
`host_jurisdiction_id` is the city school scope `CN:shenzhen`.

`CN` and `CN:shenzhen` are both OUTSIDE the 32 comparison ids (the GENEVA S1
pattern: when the host country scope is not among the 32, the keep-set is
32 + country + city-school = 34 and the supplement carries BOTH host layers),
so the store's union is 34 unique scopes and the sidecar names both host
scopes so the national public layer and the city school layer are separable.

The five 调休 substitute_workday rows (2027-01-31, 2027-02-14, 2027-05-08,
2027-09-26, 2027-10-09) are copied verbatim as rows of their own kind and are
never painted as holiday spans: none falls inside any CN public_holiday span,
and two of them (31 January, 14 February) fall inside the Shenzhen winter
school break rows SZ-SCH-01/SZ-SCH-02, which print their own spans over the
same dates — the workday rows add no span of their own.

SZ-SCH-03, SZ-SCH-04 and SZ-COV-02 are honestly needs_human_verify pending
the unpublished 2027-2028学年 校历; those disclosures pass through verbatim
from the pinned edition and are never upgraded to verified, and no
replacement calendar is invented.

Comparison with Berlin (33 scopes, 352 holiday rows, 89 coverage rows, host
DE:berlin with 8 rows): Shenzhen carries 34 scopes, 361 holiday rows
(344 base + 13 CN + 4 CN:shenzhen), 92 coverage rows (88 base + 2 CN + 2
CN:shenzhen). Berlin's Land/City year prints six multi-day breaks
(Herbst-, Weihnachts-, Winter-, Oster-, Pfingst- and Sommerferien, plus the
school-free day after Ascension); Shenzhen's 校历 prints two breaks — 寒假
(Winter break: 义务教育阶段学校 from 2027-01-23, 普通高中学校 from
2027-01-30, both to 2027-02-21) and 暑假 (Summer break: 义务教育阶段学校
from 2027-07-10, 普通高中学校 from 2027-07-17, both to the edition's printed
end 2027-07-31). Berlin's Oster-/Pfingst-/Herbst-/Weihnachtsferien have no
Shenzhen row, and Shenzhen's stage-split 寒假/暑假 rows differ from every
Berlin break.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/shenzhen/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-f8744935.json")
EDITION_REL = "references/editions/school_holidays-f8744935.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["CN", "CN:shenzhen"]
HOST_SCHOOL_SCOPE = "CN:shenzhen"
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
            "host_flags_verbatim": all(
                r.get("needs_human_verify") == next(
                    (e.get("needs_human_verify") for e in edition["holidays"] + edition["coverage"]
                     if r.get("row_id") and e.get("row_id") == r.get("row_id")), None)
                for r in host_rows if r.get("row_id")),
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
            "note": ("The shared registry carries 123 scopes (1392 holiday rows, "
                     "430 coverage rows), including the CN and CN:shenzhen layers. "
                     "This store keeps the 32 comparison ids as its base and the two "
                     "Chinese host scopes in this sidecar; both the base rows and the "
                     "host rows are copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Shenzhen's host lane is CN + CN:shenzhen under the shared "
                 "host_scope_ids rule (the GENEVA S1 pattern: the host country "
                 "scope is outside the 32 comparison ids, so the store keeps "
                 "exactly 34 unique scopes: the 32 base ids plus CN and "
                 "CN:shenzhen). CN is the national public-holiday layer the State "
                 "Council 2027 arrangement prints (国办发明电〔2026〕10号): 8 "
                 "public_holiday rows (元旦 01-01..01-03, 春节 02-05..02-13, "
                 "清明节 04-03..04-05, 劳动节 05-01..05-05, 端午节 06-09, "
                 "中秋节 09-15, 国庆节 10-01..10-07, 元旦 2028-01-01) plus 5 "
                 "substitute_workday 调休 rows (01-31, 02-14, 05-08, 09-26, "
                 "10-09) and 2 coverage rows. CN:shenzhen is the city school "
                 "scope (host_jurisdiction_id): the 4 school_holiday rows "
                 "(SZ-SCH-01 寒假义务教育阶段 2027-01-23..02-21 attested; "
                 "SZ-SCH-02 寒假普通高中 2027-01-30..02-21 attested; "
                 "SZ-SCH-03 暑假义务教育阶段 from 2027-07-10 needs_human_verify; "
                 "SZ-SCH-04 暑假普通高中 from 2027-07-17 needs_human_verify) and "
                 "2 school_holiday_coverage rows (SZ-COV-01 2027-01-01..07-31 "
                 "attested; SZ-COV-02 2027-08-01..2028-01-07 needs_human_verify) "
                 "the HOL-SHENZHEN layer card t_cc1cd589 added from the 深圳市教育 "
                 "局 2026-2027学年 校历. The 2027-2028学年 校历 is unpublished at "
                 "the access date, so SZ-SCH-03, SZ-SCH-04 and SZ-COV-02 stay "
                 "needs_human_verify verbatim and no replacement calendar is "
                 "invented. The registry carries no Guangdong intermediate row, "
                 "so none is added. All host rows are copied verbatim from the "
                 "pinned edition; no date was invented."),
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
            "note": ("China national public-holiday layer (CN, 8 public_holiday "
                     "rows + 5 substitute_workday 调休 rows + 2 coverage rows) and "
                     "the Shenzhen city school layer (CN:shenzhen, 4 school_holiday "
                     "rows + 2 coverage rows) copied verbatim from the pinned "
                     "registry edition. Neither host scope is among the 32 "
                     "comparison ids, so the union is 34 unique scopes."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()