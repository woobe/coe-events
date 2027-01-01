#!/usr/bin/env python3
"""Prune the merged Brussels store's holiday layer to the keep-set.

The converter copies the whole pinned edition (138 scopes). This step keeps
the 32 comparison ids every published city carries as its base, plus the two
Belgian host scopes (`BE` and `BE:brussels`), and records the host rows
verbatim in holiday-supplement.json with its own digest.

`BE` (11 public_holiday rows) and `BE:brussels` (6 school_holiday rows) are
both outside the 32 comparison ids, so the union is 34 unique scopes. The
host tab carries both layers: BE public holidays and BE:brussels school breaks,
with the authority's own French break names and their English glosses.
Belgium prints no make-up workdays.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/brussels/city"
STORE = CITY / "city.json"
MERGED = CITY / "build/merged-closed.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-e7ab171b.json")
EDITION_REL = "references/editions/school_holidays-e7ab171b.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["BE", "BE:brussels"]
HOST_SCHOOL_SCOPE = "BE:brussels"
CHECKED_ON = "2026-12-29"
EDITION_NOTE = ("The live registry edition school_holidays-e7ab171b.json "
                "(sha256 e7ab171bdda4ca0c1d1c2887b93e9f12fe7d9c26b9051cc6342d63249e4c7257; "
                "ledger 152 scopes / 748 rows, ledger_revision 2) carries 138 jurisdiction "
                "ids including BE and BE:brussels. The store keeps the 32 comparison ids "
                "as its base and both Belgian host scopes in this sidecar; every base row "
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
                                and {r["jurisdiction_id"] for r in host_public} == {"BE"},
            "host_school_lane": bool(host_school)
                                and {r["jurisdiction_id"] for r in host_school} == {HOST_SCHOOL_SCOPE},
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
        "note": EDITION_NOTE + (" BE:brussels school breaks are the French-language "
                                "authority's own names (Vacances d'hiver (de Noël), "
                                "Vacances de détente (de Carnaval), Vacances de printemps "
                                "(Pâques), Vacances d'été, Vacances d'automne (Toussaint)), "
                                "each with its English gloss; Belgium prints no make-up "
                                "workdays. The summer break row BE-BRU-SCH-04 carries "
                                "needs_human_verify from the approved fragment."),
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
            "note": ("The Belgian national public-holiday layer (BE, 11 rows) and "
                     "the Brussels city school layer (BE:brussels, 6 rows) copied "
                     "verbatim from the pinned registry edition e7ab171b. Neither "
                     "scope is among the 32 comparison ids, so the union is 34 "
                     "unique scopes and both host layers are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()
