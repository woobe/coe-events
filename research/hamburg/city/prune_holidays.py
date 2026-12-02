#!/usr/bin/env python3
"""Prune the merged Hamburg store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (86 scopes, 957 holiday rows, 207
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two German host scopes (DE and DE:hamburg), and
records the host rows in holiday-supplement.json with its own digest.

`DE` is already one of the 32 comparison ids, so the store's `jurisdiction_ids`
union is 33 unique scopes: 32 base + `DE:hamburg`; the sidecar still names both
host scopes so the host public layer and the Land school layer are separable.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/hamburg/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-9be2c344.json")
EDITION_REL = "references/editions/school_holidays-9be2c344.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["DE", "DE:hamburg"]


def canonical(store):
    return json.dumps(store, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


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

    host_rows = [r for r in edition["holidays"] if r["jurisdiction_id"] in HOST_IDS]
    host_cov = [r for r in edition["coverage"] if r["jurisdiction_id"] in HOST_IDS]
    keep = set(BASE_IDS) | set(HOST_IDS)

    if args.check:
        rows = [r for r in store["holidays"] if r["jurisdiction_id"] in keep]
        cov = [r for r in store["coverage"] if r["jurisdiction_id"] in keep]
        reg = store["holiday_registry"]
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"],
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"],
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep),
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] ==
                         len([r for r in rows if r["jurisdiction_id"] == "DE:hamburg"]),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] ==
                             len([r for r in cov if r["jurisdiction_id"] == "DE:hamburg"]),
            "supplement_digest": hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
                                 == reg["supplement"]["sha256"],
            "edition_digest": reg["sha256"] == ed_sha and reg["path"] == EDITION_REL,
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
        "checked_on": "2026-12-02",
        "base_registry": {
            "path": EDITION_REL,
            "sha256": ed_sha,
            "note": ("The shared registry carries 86 scopes (957 holiday rows, 207 "
                     "coverage rows), including the DE and DE:hamburg layers. This "
                     "store keeps the 32 comparison ids as its base and the two "
                     "German host scopes in this sidecar; both the base rows and "
                     "the host rows are copied from the pinned edition without "
                     "rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": (
            "Germany national public holidays (DE, 10 rows: New Year's Day 1 "
            "January; Good Friday 26 March; Easter Monday 29 March; Labour Day 1 "
            "May; Ascension 6 May; Whit Monday 17 May; German Unity Day 3 October; "
            "Christmas 25 and 26 December 2027, plus the 2028 New Year's Day tail "
            "inside the coverage window) and the Hamburg Land school layer "
            "(DE:hamburg, 7 rows): Weihnachtsferien 21 December 2026-1 January "
            "2027, the one-day Halbjahrespause 29 January 2027, Frühjahrsferien "
            "1-12 March 2027, Himmelfahrt/Pfingsten 7-14 May 2027, Sommerferien "
            "1 July-11 August 2027, Herbstferien 11-22 October 2027 and "
            "Weihnachtsferien 20-31 December 2027. Coverage is two rows "
            "(2027-01-01..2028-01-07 for each scope) and attested with no unknown "
            "span. Hamburg prints no Osterferien: Good Friday and Easter Monday "
            "are public holidays in the DE layer, not Land break days. The summer "
            "window is the KMK-agreed rolling schedule; Hamburg's 1 July-11 August "
            "2027 differs from Berlin's 1 July-14 August and Bavaria's 2 "
            "August-13 September 2027. German names carry their English gloss as "
            "name_en."),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                       encoding="utf-8")
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store["holidays"] = rows
    store["coverage"] = cov
    store["holiday_registry"] = {
        "path": EDITION_REL,
        "sha256": ed_sha,
        "host_jurisdiction_id": "DE:hamburg",
        "base_jurisdiction_ids": list(BASE_IDS),
        "jurisdiction_ids": list(BASE_IDS) + ["DE:hamburg"],
        "base_holiday_rows": len(base_rows),
        "holiday_rows": len(rows),
        "base_coverage_rows": len(base_cov),
        "coverage_rows": len(cov),
        "supplement": {
            "path": SIDECAR.name,
            "sha256": side_sha,
            "jurisdiction_ids": HOST_IDS,
            "holiday_rows": len(host_rows),
            "coverage_rows": len(host_cov),
            "note": ("Germany national public holidays and the Hamburg Land school "
                     "calendar, kept out of base_jurisdiction_ids so the base stays "
                     "the 32 comparison ids the other cities carry. DE is also one "
                     "of those comparison ids, so the union is 33 unique scopes and "
                     "the DE rows are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]))
    print("sidecar sha256", side_sha)


if __name__ == "__main__":
    main()
