#!/usr/bin/env python3
"""Prune the merged Zagreb store's holiday layer to the exact six-layer keep-set.

The converter copies the whole pinned edition (146 scopes). This step keeps the
32 comparison ids every published city carries as its base, plus the two
Croatian host scopes (`HR` public and `HR:zagreb` school) copied verbatim into
`holiday-supplement.json`. Union = 34 unique scopes (six-layer set: 32 base +
Croatian country public + Zagreb city school; no intermediate region scope
exists in the edition). The host tab carries both layers with the authority's
own Croatian names and their English glosses.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/zagreb/city"
STORE = CITY / "city.json"
MERGED = CITY / "build/merged.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-b10b4b74.json")
EDITION_REL = "references/editions/school_holidays-b10b4b74.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["HR", "HR:zagreb"]
HOST_SCHOOL_SCOPE = "HR:zagreb"
CHECKED_ON = "2026-12-30"
EDITION_NOTE = (
    "The live registry edition school_holidays-b10b4b74.json "
    "(sha256 b10b4b747a74bf65d3a604a73afcf29a5e06499f3071ee82a61c962936b150cb; "
    "ledger 160 scopes / 868 rows, ledger_revision 2) is the edition named by "
    "holiday-coverage-ledger.json registry_edition at build start. The store "
    "keeps the 32 comparison ids as its base and both Croatian host scopes in "
    "this sidecar; every base row and every host row is copied verbatim from "
    "the pinned edition without rewording or re-grading."
)


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding="utf-8"))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    if not STORE.is_file():
        shutil.copyfile(MERGED, STORE)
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
        ed_holidays = {canonical(r) for r in edition["holidays"]}
        ed_cov = {canonical(r) for r in edition["coverage"]}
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
                                and {r["jurisdiction_id"] for r in host_public} == {"HR"},
            "host_school_lane": bool(host_school)
                                and {r["jurisdiction_id"] for r in host_school} == {HOST_SCHOOL_SCOPE},
            "supplement_verbatim": all(canonical(r) in ed_holidays for r in side["holidays"])
                                   and all(canonical(r) in ed_cov for r in side["coverage"]),
            "supplement_digest": side_digest == reg["supplement"]["sha256"],
            "edition_digest": reg["sha256"] == ed_sha and reg["path"] == EDITION_REL
                              and reg.get("edition_copy") == EDITION_REL
                              and reg.get("edition_copy_sha256") == ed_sha,
            "counts_equal_arrays": len(store["holidays"]) == reg["holiday_rows"]
                                   and len(store["coverage"]) == reg["coverage_rows"]
                                   and len(rows) == reg["holiday_rows"]
                                   and len(cov) == reg["coverage_rows"],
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
    assert len(rows) == len([r for r in edition["holidays"] if r["jurisdiction_id"] in keep]), \
        "edition rows missing from the merged store"
    assert len(cov) == len(host_cov) + len(base_cov), \
        "edition coverage rows missing from the merged store"

    sidecar = {
        "schema_version": "city-holiday-supplement/1",
        "city_slug": store["city_slug"],
        "checked_on": CHECKED_ON,
        "base_registry": {"path": EDITION_REL, "sha256": ed_sha, "note": EDITION_NOTE},
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": EDITION_NOTE + (
            " HR public holidays (15 rows: 14 dated_table plus 1 rule_derived "
            "HR-VQ-01 for 2028-01-01 Nova godina) and HR:zagreb school breaks "
            "(3 school_holiday rows) carry the authority's own Croatian names "
            "with English glosses; every row prints 'original · English'. "
            "HR:zagreb has 11 coverage rows: 4 attested dated_table, 5 unknown "
            "printed_none (including the declared-absent autumn window) and 3 "
            "unknown pending (summer end, winter 2027-12-01..2028-01-07). "
            "HR-VQ-01 and the pending summer/winter windows carry open "
            "verification questions; 28 HR coverage rows complete the Croatian "
            "public layer."),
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
            "note": ("The Croatian national public-holiday layer (HR, 15 rows) "
                     "and the Zagreb city school layer (HR:zagreb, 3 "
                     "school_holiday rows and 11 coverage rows) copied verbatim "
                     "from the pinned registry edition b10b4b74. Neither scope "
                     "is among the 32 comparison ids, so the union is 34 unique "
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
