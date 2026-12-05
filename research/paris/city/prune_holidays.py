#!/usr/bin/env python3
"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (88 scopes, 971 holiday rows,
209 coverage rows). This step keeps the 32 comparison ids every published
city carries as its base, plus the two French host scopes (FR, FR:paris),
and records the host rows in holiday-supplement.json with its own digest.

Same shape as the Bucharest, Prague, Krakow, Hanoi, Sydney, Athens, Rome,
Milan, Stockholm and Taipei stores: base rows and host rows both live in
`holidays`; the sidecar repeats the host rows so the pin is self-checking.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/paris/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-eee7c8a6.json')
EDITION_REL = 'references/editions/school_holidays-eee7c8a6.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['FR', 'FR:paris']


def canonical(store):
    return json.dumps(store, ensure_ascii=False, sort_keys=True, indent=2) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding='utf-8'))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding='utf-8'))

    missing = sorted((set(BASE_IDS) | set(HOST_IDS)) -
                     set(edition.get('jurisdiction_ids') or []))
    assert not missing, ('the pinned edition does not carry: {}'.format(missing))

    host_rows = [r for r in edition['holidays'] if r['jurisdiction_id'] in HOST_IDS]
    host_cov = [r for r in edition['coverage'] if r['jurisdiction_id'] in HOST_IDS]
    keep = set(BASE_IDS) | set(HOST_IDS)

    if args.check:
        rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
        cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
        reg = store['holiday_registry']
        checks = {
            'holidays_pruned': len(store['holidays']) == len(rows) == reg['holiday_rows'],
            'coverage_pruned': len(store['coverage']) == len(cov) == reg['coverage_rows'],
            'jurisdiction_ids': sorted(reg['jurisdiction_ids']) == sorted(keep),
            'base_ids_32': sorted(reg['base_jurisdiction_ids']) == sorted(BASE_IDS),
            'host_rows': reg['holiday_rows'] - reg['base_holiday_rows'] == len(host_rows),
            'host_coverage': reg['coverage_rows'] - reg['base_coverage_rows'] == len(host_cov),
            'supplement_digest': hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
                                 == reg['supplement']['sha256'],
            'edition_digest': reg['sha256'] == ed_sha and reg['path'] == EDITION_REL,
        }
        for name, ok in checks.items():
            print('{:20s} {}'.format(name, 'OK' if ok else 'FAIL'))
        raise SystemExit(0 if all(checks.values()) else 1)

    if not BACKUP.exists():
        shutil.copyfile(STORE, BACKUP)
    rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
    cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
    base_rows = [r for r in rows if r['jurisdiction_id'] in set(BASE_IDS)]
    base_cov = [r for r in cov if r['jurisdiction_id'] in set(BASE_IDS)]

    sidecar = {
        'schema_version': 'city-holiday-supplement/1',
        'city_slug': store['city_slug'],
        'checked_on': '2026-12-05',
        'base_registry': {
            'path': EDITION_REL,
            'sha256': ed_sha,
            'note': ('The shared registry carries 88 scopes (971 holiday rows, 209 '
                     'coverage rows), including the FR and FR:paris layers. This '
                     'store keeps the 32 comparison ids as its base and the two '
                     'French host scopes in this sidecar; both the base rows and '
                     'the host rows are copied from the pinned edition without '
                     'rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        "note": ("France national public holidays (FR, 11 rows: the eleven 2027 "
                 "statutory dates printed by Service Public - Jour de l'an 1 "
                 "January, Lundi de Pâques 29 March, Fête du travail 1 May, "
                 "Ascension 6 May, Victoire 1945 8 May, Lundi de Pentecôte 17 "
                 "May, Fête nationale 14 July, Assomption 15 August, Toussaint 1 "
                 "November, Armistice 1918 11 November, Jour de Noël 25 December "
                 "- each carrying its English gloss as name_en. Vendredi Saint 26 "
                 "March appears only as an Alsace-Moselle communal holiday and the "
                 "source prints no substitute-day rule, so neither is asserted) "
                 "and the Paris school layer (FR:paris, 3 rows, Académie de Paris "
                 "Zone C: Vacances de Noël 19 December 2026-4 January 2027, "
                 "Vacances d'hiver 6-22 February 2027, Vacances de printemps 3-19 "
                 "April 2027). Coverage is two rows: FR 2027-01-01..2027-12-31 and "
                 "FR:paris 2027-01-01..2027-06-30. The Académie de Paris prints "
                 "Vacances d'été from Saturday 3 July 2027 with no end date, and "
                 "no 2027/2028 edition is published at the access date, so no "
                 "summer end, autumn, Christmas 2027 or other 2027/2028 school "
                 "date is asserted - that tail is the bundle's declared gap, not "
                 "invented here."),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + '\n',
                       encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'FR:paris',
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS) + HOST_IDS,
        'base_holiday_rows': len(base_rows),
        'holiday_rows': len(rows),
        'base_coverage_rows': len(base_cov),
        'coverage_rows': len(cov),
        'supplement': {
            'path': SIDECAR.name,
            'sha256': side_sha,
            'jurisdiction_ids': HOST_IDS,
            'holiday_rows': len(host_rows),
            'coverage_rows': len(host_cov),
            'note': ('France national public holidays and the Paris (Académie de '
                     'Paris, Zone C) school calendar, kept out of '
                     'base_jurisdiction_ids so the base stays the 32 comparison '
                     'ids the other cities carry.'),
        },
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(store['holiday_registry']['jurisdiction_ids']))
    print('sidecar sha256', side_sha)


if __name__ == '__main__':
    main()