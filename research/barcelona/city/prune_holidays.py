#!/usr/bin/env python3
"""Prune the merged Barcelona store's holiday layer to the keep-set.

Berlin/Tallinn-recipe copy (card t_66ddf638; the Tallinn S1 build t_f5896c27
shape). The converter copies the whole pinned edition (135 scopes, 1550 holiday
rows, 474 coverage rows). This step keeps the 32 comparison ids every published
city carries as its base, plus the two Spanish host scopes (`ES` and
`ES:barcelona`), and records the host rows in holiday-supplement.json with its
own digest.

Neither `ES` nor `ES:barcelona` is among the 32 comparison ids, so the store's
`jurisdiction_ids` union is 34 unique scopes: 32 base + `ES` + `ES:barcelona`
(the Geneva S1 two-layer-outside-base pattern, the Tallinn shape). The sidecar
names both host scopes so the national public layer and the city school layer
are separable.

The host tab carries BOTH Spanish layers: the national `ES` public layer (the
lukkeloven § 2 a rows — lov om detailsalg fra butikker m.v. § 2 a, as added by
lov nr. 1754 af 29. december 2025 in force 1 January 2027, the only law that
names Denmark's ten helligdage — added by the approved HOL-ES national public
layer card t_7f77b836: 11 public_holiday rows ES-PUB-01..11 (7 authority_flagged
movable 2027 dates read from the printed Skoleferiekalenderen/Ugenr.dk 2027
tables as estimates pending official confirmation + 4 rule_derived fixed dates)
plus 2 public_holiday_coverage rows) and the city `ES:barcelona` school layer
(the Københavns Kommune vejledende ferieplan for skoleåret: 10 school_holiday
rows ES-CPH-SCH-01..10, all authority_flagged provisional markers — the plan is
vejledende, each school finalises its own ferieplan — plus 10
school_holiday_coverage rows). `host_jurisdiction_id` is the city school scope
`ES:barcelona`. Every existing ES / ES:barcelona row is copied verbatim;
none is re-graded. The engine's merge rules apply unchanged: same-authority
overlapping school rows are one break period (one bar on the union, every
component in `variants`), and same-country same-stage spans overlapping >=75%
of their union merge into one bar naming every authority (SPANS_SCHOOL_MERGE_
OVERLAP = 0.75). Barcelona's school lane carries one authority (ES:barcelona)
and its ten printed breaks do not overlap one another, so no merge fires within
the authority; the national ES public rows are a different class (public vs
school), so no cross-authority pair exists to merge either.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/barcelona/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-07e70224.json")
EDITION_REL = "references/editions/school_holidays-07e70224.json"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["ES", "ES:barcelona"]
HOST_SCHOOL_SCOPE = "ES:barcelona"
CHECKED_ON = "2026-12-24"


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
                                and {r["jurisdiction_id"] for r in host_public} == {"ES"},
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
            "note": ("The shared registry carries 135 scopes (1550 holiday rows, "
                     "474 coverage rows), including the ES and ES:barcelona layers. "
                     "This store keeps the 32 comparison ids as its base and the two "
                     "Spanish host scopes in this sidecar; both the base rows and the "
                     "host rows are copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": ("Barcelona's host lane is ES + ES:barcelona under the shared "
                 "host_scope_ids rule. ES (the Spanish national public-holiday layer — "
                 "the lukkeloven § 2 a rows as added by lov nr. 1754 af 29. december "
                 "2025 in force 1 January 2027, the only law that names Denmark's ten "
                 "helligdage; added by the approved HOL-ES national public layer card "
                 "t_7f77b836: 11 public_holiday rows ES-PUB-01..11 — 7 authority_flagged "
                 "movable 2027 dates read from the printed Skoleferiekalenderen/Ugenr.dk "
                 "2027 tables as estimates pending official confirmation, plus 4 "
                 "rule_derived fixed dates — and 2 public_holiday_coverage rows) and "
                 "ES:barcelona (the Barcelona city school layer: the Københavns "
                 "Kommune vejledende ferieplan for skoleåret, 10 school_holiday rows "
                 "ES-CPH-SCH-01..10 all authority_flagged provisional markers — the plan "
                 "is vejledende, each school finalises its own ferieplan — plus 10 "
                 "school_holiday_coverage rows) are both outside the 32 comparison ids, "
                 "so the store keeps exactly 34 unique scopes: the 32 base ids plus ES "
                 "and ES:barcelona (the Geneva S1 two-layer-outside-base pattern, the "
                 "Tallinn shape). The host tab carries both layers: the national ES "
                 "public rows and the city ES:barcelona school rows. The research-time "
                 "edition a7ca434d the approved bundle cites declared the bare ES layer "
                 "ABSENT; the build pins the current frozen edition 07e70224, which "
                 "closes that gap. The engine's merge rules apply unchanged: "
                 "same-authority overlapping school rows are one break period (one bar "
                 "on the union, every component record in variants), and same-country "
                 "same-stage spans overlapping >=75% of their union merge into one bar "
                 "naming every authority (SPANS_SCHOOL_MERGE_OVERLAP = 0.75). "
                 "Barcelona's school lane carries one authority (ES:barcelona) and its "
                 "ten printed breaks do not overlap one another, so no merge fires "
                 "within the authority; the national ES public rows are a different "
                 "class (public vs school), so no cross-authority pair exists to merge "
                 "either. All host rows are copied verbatim from the pinned edition; no "
                 "date was invented and no existing ES / ES:barcelona row was "
                 "re-graded."),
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
            "note": ("The Spanish national public-holiday layer (ES, the lukkeloven rows) "
                     "and the Barcelona city school layer (ES:barcelona, the "
                     "Københavns Kommune vejledende ferieplan rows) copied verbatim from "
                     "the pinned registry edition 07e70224. Neither scope is among the 32 "
                     "comparison ids, so the union is 34 unique scopes and both host "
                     "layers are stored once."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()