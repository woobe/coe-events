#!/usr/bin/env python3
"""Prune the merged Berlin store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (122 scopes, 1388 holiday rows,
428 coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the three German host scopes (DE, DE-BE and
DE:berlin), and records the host rows in holiday-supplement.json with its own
digest.

`DE` and `DE-BE` are already among the 32 comparison ids, so the store's
`jurisdiction_ids` union is 33 unique scopes: 32 base + `DE:berlin`. The
sidecar still names all three host scopes so the federal public layer, the
Berlin Land public + school layer and the city school layer are separable.

The host school lane carries BOTH the region-wide `DE-BE` scope (the Land
Ferienordnung via the KMK grid, the Berlin land page and the Senate ICS feed)
and the district `DE:berlin` scope (the binding SenBJF Ferienordnung ordinance,
the 8 school_holiday rows the HOL-BERLIN card t_12e62e7a added). `host_jurisdiction_id`
is the city school scope `DE:berlin`.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/berlin/city"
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
HOST_IDS = ["DE", "DE-BE", "DE:berlin"]
HOST_SCHOOL_SCOPE = "DE:berlin"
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
                                and all(r["jurisdiction_id"] in ("DE-BE", HOST_SCHOOL_SCOPE)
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
                     "coverage rows), including the DE, DE-BE and DE:berlin layers. "
                     "This store keeps the 32 comparison ids as its base and the three "
                     "German host scopes in this sidecar; both the base rows and the "
                     "host rows are copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Berlin's host lane is DE + DE-BE + DE:berlin under the shared "
                 "host_scope_ids rule. DE (the German federal public-holiday layer, "
                 "10 public_holiday rows plus 1 public_holiday_coverage row) and "
                 "DE-BE (the Berlin Land layer: 11 public_holiday rows including the "
                 "Berlin-only Frauentag, 14 school_holiday rows and 4 coverage rows) "
                 "are already among the 32 comparison ids, so the store keeps exactly "
                 "33 unique scopes: the 32 base ids plus DE:berlin. The DE:berlin "
                 "layer is the city school scope (host_jurisdiction_id): the 8 "
                 "school_holiday rows (BE-SCH-01..08) and 1 school_holiday_coverage "
                 "row (BE-COV-01) the HOL-BERLIN card t_12e62e7a added from the "
                 "binding SenBJF Ferienordnung fuer das Land Berlin 2024/25-2029/30. "
                 "The host school lane carries BOTH the region-wide DE-BE scope and "
                 "the district DE:berlin scope; the two publish the same Berlin "
                 "breaks on identical dates (Weihnachtsferien 23.12.2026-02.01.2027, "
                 "Winterferien 01.02.-06.02.2027, Osterferien 22.03.-02.04.2027, the "
                 "school-free day after Ascension 07.05.2027, Pfingstferien "
                 "18.05.-19.05.2027, Sommerferien 01.07.-14.08.2027, Herbstferien "
                 "11.10.-23.10.2027 and Weihnachtsferien 22.12.-31.12.2027), so each "
                 "pair merges into one bar whose details name both authorities and "
                 "keeps the authority's own break name. Berlin's 2027 summer break "
                 "(01.07.-14.08.2027) differs from Hamburg's (01.07.-11.08.2027) and "
                 "from Bavaria's/Munich's (02.08.-13.09.2027). All host rows are "
                 "copied verbatim from the pinned edition; no date was invented."),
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
            "note": ("Germany federal public-holiday layer (DE), the Berlin Land "
                     "public + school layer (DE-BE) and the Berlin city school layer "
                     "(DE:berlin, the SenBJF Ferienordnung) copied verbatim from the "
                     "pinned registry edition. DE and DE-BE are also among the 32 "
                     "comparison ids, so the union is 33 unique scopes and the DE/DE-BE "
                     "rows are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()