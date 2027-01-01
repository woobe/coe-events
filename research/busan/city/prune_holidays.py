#!/usr/bin/env python3
"""Prune the merged Busan store's holiday layer to the exact six-layer set.

The converter copies the whole pinned edition (141 scopes). This step keeps
the 32 comparison ids every published city carries as its base, plus the two
Korean host scopes (`KR` public and `KR:busan` school/workday), and records the
host rows verbatim in holiday-supplement.json with its own digest.

`KR` (21 public_holiday rows) and `KR:busan` (1 school_holiday authority_flagged
+ 2 substitute_workday rows that are WORKDAYS and never painted as holidays)
are both outside the 32 comparison ids, so the union is 34 unique scopes and
both host layers are stored once. Coverage: 88 base + 13 host = 101 rows.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/busan/city"
STORE = CITY / "city.json"
MERGED = CITY / "build/merged.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-00fa3b37.json")
EDITION_REL = "references/editions/school_holidays-00fa3b37.json"
EDITION_SHA = "00fa3b376a4588ce617e5688c55a0a30611cec834578c4633dccf4630658bf71"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["KR", "KR:busan"]
HOST_SCHOOL_SCOPE = "KR:busan"
CHECKED_ON = "2026-12-30"
EDITION_NOTE = (
    "The live registry edition school_holidays-00fa3b37.json "
    "(sha256 00fa3b376a4588ce617e5688c55a0a30611cec834578c4633dccf4630658bf71; "
    "ledger 155 scopes / 796 rows, ledger_revision 2) carries 141 jurisdiction "
    "ids including KR and KR:busan. The store keeps the 32 comparison ids "
    "as its base and both Korean host scopes in this sidecar; every base row "
    "and every host row is copied verbatim from the pinned edition without "
    "rewording or re-grading.")


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding="utf-8"))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    assert ed_sha == EDITION_SHA, "edition sha drift: " + ed_sha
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
        host_workday = [r for r in host_rows if r.get("kind") == "substitute_workday"]
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"] == 368,
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"] == 101,
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep)
                                and len(reg["jurisdiction_ids"]) == 34,
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] in HOST_IDS]) == 24,
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] in HOST_IDS]) == 13,
            "host_public_lane": len(host_public) == 21
                                and {r["jurisdiction_id"] for r in host_public} == {"KR"},
            "host_school_lane": len(host_school) == 1
                                and {r["jurisdiction_id"] for r in host_school} == {HOST_SCHOOL_SCOPE},
            "host_workday_lane": len(host_workday) == 2
                                 and {r["jurisdiction_id"] for r in host_workday} == {HOST_SCHOOL_SCOPE},
            "supplement_verbatim": all(canonical(r) in ed_holidays for r in side["holidays"])
                                   and all(canonical(r) in ed_cov for r in side["coverage"]),
            "supplement_digest": side_digest == reg["supplement"]["sha256"],
            "edition_digest": reg["sha256"] == ed_sha and reg["path"] == EDITION_REL
                              and reg.get("edition_copy") == EDITION_REL
                              and reg.get("edition_copy_sha256") == ed_sha,
        }
        for name, ok in checks.items():
            print("{:20s} {}".format(name, "OK" if ok else "FAIL"))
        raise SystemExit(0 if all(checks.values()) else 1)

    if not STORE.is_file():
        shutil.copyfile(MERGED, STORE)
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
        "note": EDITION_NOTE + (" KR public rows carry the Korea Aerospace "
                                "Administration's own Korean names with their English "
                                "glosses; KR:busan carries the Busan Metropolitan City "
                                "Office of Education's authority-flagged school_holiday "
                                "2027-02-04 and two substitute_workday rows on 2027-01-09 "
                                "that are workdays, never painted as holidays. "
                                "KR:busan coverage has 1 attested and 10 pending rows."),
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
            "note": ("The Korean national public-holiday layer (KR, 21 rows) and "
                     "the Busan city school/workday layer (KR:busan, 3 rows: 1 "
                     "school_holiday + 2 substitute_workday workdays) copied verbatim "
                     "from the pinned registry edition 00fa3b37. Neither scope is among "
                     "the 32 comparison ids, so the union is 34 unique scopes and both "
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
