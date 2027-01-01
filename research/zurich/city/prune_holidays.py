#!/usr/bin/env python3
"""Prune the merged Zurich store's holiday layer to the 35-id set.

The converter copies the whole pinned edition (134 scopes). This step keeps the 32
comparison ids every published city carries as its base, plus the three Swiss host /
comparison scopes, and records the Swiss rows in `holiday-supplement.json` with its
own digest.

HOST LANE — the card's Do-2 / Do-6 set
---------------------------------------
The card names "exactly the 35-id set — 32 comparison ids as base plus `CH`,
`CH:geneva` and `CH:zurich` (Geneva precedent had 34 with CH + CH:geneva; Zurich adds
CH:zurich)". Under the shared `city_store.host_scope_ids()` rule the host of
`CH:zurich` keeps its country `CH` and the `CH:`-prefixed scopes that publish
non-school rows — which includes `CH:geneva` (it publishes cantonal public holidays).
So the kept set is exactly:

* the 32 comparison BASE_IDS (unchanged from every published wave city);
* `CH`        — the Swiss federal public layer (1 public_holiday row, Bundesfeiertag
                1 August 2027, the only national holiday under SR 101 Art. 110 Abs. 3);
* `CH:geneva` — the canton of Geneva layer (11 public_holiday + 9 school_holiday rows),
                carried as a COMPARISON scope: Do-6 keeps it comparison-only on the page;
* `CH:zurich` — the Stadt Zürich Volksschule school layer (10 school_holiday rows,
                ZUR-SCH-01..10), the host_jurisdiction_id and the host school scope.

32 + 3 = **35 deduplicated unique scopes**. No CH / CH:geneva / CH:zurich row is
re-graded and no row is reworded — all are verbatim edition `a7ca434d` rows.

MAKE-UP WORKDAYS (the 调休 analogue)
------------------------------------
The Swiss family prints NO `substitute_workday` rows. The pinned edition does carry 12
designated workdays, all outside the Zurich keep-set and therefore pruned out of this
store — CN x5 (row_id null), US-OR:portland PPS-SCH-09/PPS-SCH-10, US-TX:dfw
DISD-SCH-07/DISD-SCH-08, US-NC:raleigh-durham WCPSS-SCH-04/WCPSS-SCH-08/WCPSS-SCH-16.
The render-side probe asserts none of those row ids is painted in any Zurich span.

COMPARISON WITH GENEVA (Do-2)
-----------------------------
Geneva (geneva-ch, host `CH:geneva`, edition `a149ef49`) keeps 34 scopes / 365 holiday
rows / 91 coverage rows. Zurich keeps the SAME 32-id base but adds three Swiss scopes
the base does not carry (`CH`, `CH:geneva`, `CH:zurich`) -> 35 scopes; the CH family
adds 31 holiday rows (1 `CH` + 20 `CH:geneva` + 10 `CH:zurich`) and 13 coverage rows
(1 `CH` + 2 `CH:geneva` + 10 `CH:zurich`). The differing school breaks are named below.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path("/home/joe/repo_dev/coe-events")
CITY = ROOT / "research/zurich/city"
STORE = CITY / "city.json"
BACKUP = CITY / "city.pre-holiday-prune.json"
SIDECAR = CITY / "holiday-supplement.json"
EDITION = Path("/home/joe/.hermes/skills/plan-event/references/editions/"
               "school_holidays-a7ca434d.json")
EDITION_REL = "references/editions/school_holidays-a7ca434d.json"
EDITION_SHA = "a7ca434d6b1a00b0451a232dbcc61a4f25e04596e2ffe1eacade7e649fb60f8e"

BASE_IDS = [
    "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb", "CA-QC", "CA-QC:cssdm",
    "CA-QC:cssmb", "CA-QC:csspi", "CA-QC:emsb", "CA-QC:lbpsb", "CA-QC:montreal",
    "DE", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY", "US-NY:nyc", "US-NY:nycps", "US-WA",
    "US-WA:sps",
]
HOST_IDS = ["CH", "CH:geneva", "CH:zurich"]
HOST_SCHOOL_SCOPE = "CH:zurich"
HOST_JURISDICTION_ID = "CH:zurich"
# the edition's designated workdays, all outside the Zurich keep-set
FOREIGN_SUBSTITUTE_ROW_IDS = ["PPS-SCH-09", "PPS-SCH-10", "DISD-SCH-07", "DISD-SCH-08",
                              "WCPSS-SCH-04", "WCPSS-SCH-08", "WCPSS-SCH-16"]
CHECKED_ON = "2026-12-14"

DIFFERING_BREAKS = (
    "DIFFERING SCHOOL BREAKS (named, Stadt Zürich Volksschule `CH:zurich` ZUR-SCH-01..10 vs "
    "canton of Geneva `CH:geneva`): the two calendars are printed by different authorities in "
    "different languages (German vs French) and their breaks do NOT line up. (1) Zurich "
    "publishes TEN school breaks; Geneva publishes NINE. (2) ZURICH-ONLY breaks with no Geneva "
    "analogue: ZUR-SCH-02 Sportferien 2027-02-15..26 (Geneva's Vacances de février runs "
    "2027-02-15..19 — same start, five days shorter), ZUR-SCH-04 Sechseläuten 2027-04-19 and "
    "ZUR-SCH-08 Knabenschiessen 2027-09-13 (both Zurich civic school holidays Geneva does not "
    "print). (3) Bounds differ on the shared seasons: Christmas ZUR-SCH-01 2026-12-21..2027-01-01 "
    "vs Geneva 2026-12-24..2027-01-08 and ZUR-SCH-10 2027-12-20..31 vs Geneva 2027-12-24..2028-01-07; "
    "Easter ZUR-SCH-03 Gründonnerstag/Ostern 2027-03-25..29 vs Geneva Vacances de Pâques "
    "2027-03-26..04-09; Spring ZUR-SCH-05 Frühlingsferien 2027-04-26..05-07 vs Geneva Pont de "
    "l'Ascension 2027-05-06..07; Summer ZUR-SCH-07 Sommerferien 2027-07-19..08-20 vs Geneva "
    "Vacances d'été 2027-07-05..08-25; Autumn ZUR-SCH-09 Herbstferien 2027-10-11..22 vs Geneva "
    "Vacances d'automne 2027-10-25..29. (4) SHARED date: ZUR-SCH-06 Pfingstmontag 2027-05-17 = "
    "Geneva Pentecôte 2027-05-17 (identical). (5) The Christmas end-date discrepancy "
    "(ZUR-SCH-01 ends 1.1.2027 / ZUR-SCH-10 ends 31.12.2027 vs the canton Mittelschulen table "
    "2.1.2027 / 1.1.2028) is carried as verification questions on ZUR-SCH-01 and ZUR-SCH-10, "
    "never silently merged (evidence_summary.md gap 3).\n"
    "PUBLIC LAYERS (named, `CH` federal vs `CH:geneva` cantonal): CH prints exactly one federal "
    "public holiday, Bundesfeiertag 2027-08-01. CH:geneva prints eleven cantonal public holidays "
    "(Nouvel An, Vendredi-Saint, Lundi de Pâques, Jeudi de l'Ascension, Lundi de Pentecôte, "
    "Fête nationale, Fête nationale substitut, Jeûne genevois, Noël, Restauration de la "
    "République, Nouvel An 2028). Zurich cantonal public holidays (Berchtoldstag 2 Jan, "
    "Stephanstag 26 Dec, etc.) are NOT in the registry — a declared gap, never invented rows."
)

NOTE = (
    "Zurich's host lane is CH + CH:geneva + CH:zurich under the shared host_scope_ids rule. "
    "CH (the Swiss federal public layer, 1 public_holiday row, Bundesfeiertag 1 August 2027), "
    "CH:geneva (the canton of Geneva layer, 11 public_holiday + 9 school_holiday rows — a "
    "COMPARISON scope per Do-6, kept comparison-only on the page) and CH:zurich (the Stadt "
    "Zürich Volksschule school layer, 10 school_holiday rows ZUR-SCH-01..10, the "
    "host_jurisdiction_id) are none of them among the 32 comparison base ids, so the store "
    "keeps exactly 35 deduplicated unique scopes: 32 base + CH + CH:geneva + CH:zurich. The "
    "host tab's school lane carries CH:zurich; the public lane carries CH (national) with "
    "CH:geneva's cantonal public rows. All three Swiss layers are copied verbatim from the "
    "pinned edition a7ca434d; no row is re-graded or reworded.\n"
    + DIFFERING_BREAKS + "\n"
    "MAKE-UP WORKDAYS: the Swiss family prints none. The edition's 12 substitute_workday rows "
    "all sit outside the keep-set and are pruned out of this store — CN x5 (row_id null), "
    "US-OR:portland PPS-SCH-09/PPS-SCH-10, US-TX:dfw DISD-SCH-07/DISD-SCH-08, "
    "US-NC:raleigh-durham WCPSS-SCH-04/WCPSS-SCH-08/WCPSS-SCH-16. The host tab's lanes filter "
    "by kind (public_holiday / school_holiday only), so a designated workday would never be "
    "painted as a closure even if one were kept."
)


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding="utf-8"))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    assert ed_sha == EDITION_SHA, "edition sha drift: %s" % ed_sha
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
        ch_family_substitutes = [r for r in edition["holidays"]
                                 if r.get("kind") == "substitute_workday"
                                 and str(r.get("jurisdiction_id") or "").startswith("CH")]
        foreign = sorted(r.get("row_id") for r in edition["holidays"]
                         if r.get("kind") == "substitute_workday" and r.get("row_id"))
        checks = {
            "holidays_pruned": len(store["holidays"]) == len(rows) == reg["holiday_rows"],
            "coverage_pruned": len(store["coverage"]) == len(cov) == reg["coverage_rows"],
            "jurisdiction_ids": sorted(reg["jurisdiction_ids"]) == sorted(keep),
            "scopes_35": len(reg["jurisdiction_ids"]) == 35,
            "base_ids_32": sorted(reg["base_jurisdiction_ids"]) == sorted(BASE_IDS),
            "host_rows": reg["holiday_rows"] - reg["base_holiday_rows"] == len(host_rows),
            "host_coverage": reg["coverage_rows"] - reg["base_coverage_rows"] == len(host_cov),
            "host_school_scope_chzurich": any(r["jurisdiction_id"] == HOST_SCHOOL_SCOPE
                                              for r in host_school),
            "no_ch_family_substitutes": len(ch_family_substitutes) == 0,
            "foreign_substitutes_pruned": sorted(foreign) == sorted(FOREIGN_SUBSTITUTE_ROW_IDS)
                                          and not any(
                                              r.get("row_id") in FOREIGN_SUBSTITUTE_ROW_IDS
                                              for r in store["holidays"]),
            "ch_rows_verbatim": all(canonical(r) in
                                    {canonical(x) for x in edition["holidays"]}
                                    for r in store["holidays"]
                                    if r["jurisdiction_id"] in ("CH", "CH:geneva", "CH:zurich")),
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
            print("{:30s} {}".format(name, "OK" if ok else "FAIL"))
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
            "note": ("The pinned edition a7ca434d carries the 32 comparison jurisdictions plus "
                     "the Swiss layers CH (federal public holidays: 1 August 2027), CH:geneva "
                     "(cantonal public holidays + school vacations) and CH:zurich (Stadt Zürich "
                     "Volksschule school holidays). This store keeps the 32 comparison ids as its "
                     "base and the three Swiss scopes in this sidecar; both the base rows and the "
                     "Swiss rows are copied from the pinned edition without rewording."),
        },
        "jurisdiction_ids": HOST_IDS,
        "holidays": host_rows,
        "coverage": host_cov,
        "note": NOTE,
    }
    SIDECAR.write_text(canonical(sidecar), encoding="utf-8")
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store["holidays"] = rows
    store["coverage"] = cov
    store["holiday_registry"] = {
        "path": EDITION_REL,
        "sha256": ed_sha,
        "host_jurisdiction_id": HOST_JURISDICTION_ID,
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
            "note": ("The Swiss federal public layer (CH), the canton of Geneva layer "
                     "(CH:geneva) and the Stadt Zürich Volksschule school layer (CH:zurich) "
                     "copied verbatim from the pinned registry edition a7ca434d. None of the "
                     "three is among the 32 comparison base ids, so the union is 35 unique "
                     "scopes. CH:geneva is a comparison-only scope on the page (Do-6); "
                     "CH:zurich is the host school scope."),
        },
    }
    STORE.write_text(canonical(store), encoding="utf-8")
    print("base rows", len(base_rows), "host rows", len(host_rows), "total", len(rows))
    print("base coverage", len(base_cov), "host coverage", len(host_cov), "total", len(cov))
    print("scopes", len(store["holiday_registry"]["jurisdiction_ids"]),
          "sidecar sha256", side_sha)


if __name__ == "__main__":
    main()