#!/usr/bin/env python3
"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (86 scopes, 957 holiday rows, 207
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Romanian host scopes (RO, RO:bucuresti), and
records the host rows in holiday-supplement.json with its own digest.

Same shape as the Prague, Krakow, Hanoi, Sydney, Athens, Rome, Milan, Stockholm
and Taipei stores: base rows and host rows both live in `holidays`; the sidecar
repeats the host rows so the pin is self-checking.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/bucharest/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-9be2c344.json')
EDITION_REL = 'references/editions/school_holidays-9be2c344.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['RO', 'RO:bucuresti']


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
        'checked_on': '2026-12-02',
        'base_registry': {
            'path': EDITION_REL,
            'sha256': ed_sha,
            'note': ('The shared registry carries 86 scopes (957 holiday rows, 207 '
                     'coverage rows), including the RO and RO:bucuresti layers. This '
                     'store keeps the 32 comparison ids as its base and the two '
                     'Romanian host scopes in this sidecar; both the base rows and '
                     'the host rows are copied from the pinned edition without '
                     'rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Romania national public holidays (RO, 21 rows: the seventeen 2027 '
                 'occurrences from Codul muncii article 139 - Anul Nou 1 and 2 '
                 'January, Botezul Domnului 6 January, Soborul Sfântului Ioan '
                 'Botezătorul 7 January, Ziua Unirii Principatelor Române 24 '
                 'January, Vinerea Mare 30 April, Ziua Muncii 1 May, Easter Sunday 2 '
                 'May, Easter Monday 3 May, Ziua Copilului 1 June, Pentecost 20 June, '
                 'Whit Monday 21 June, Adormirea Maicii Domnului 15 August, Sfântul '
                 'Apostol Andrei 30 November, Ziua Națională a României 1 December, '
                 'Prima zi de Crăciun 25 December, A doua zi de Crăciun 26 December - '
                 'plus the 1, 2, 6 and 7 January 2028 tail inside the coverage '
                 'window) and the Bucharest school layer (RO:bucuresti, 4 rows): '
                 'winter 23 December 2026-10 January 2027, the February movable break '
                 '22-27 February 2027, the Orthodox Easter break 24 April-4 May 2027 '
                 'and summer 19 June-5 September 2027. Coverage is three rows '
                 '(2027-01-01..2027-02-14, 2027-02-15..2027-03-07 unknown because the '
                 'county decides that week, 2027-03-08..2027-09-05); the 2027/28 '
                 'school framework is unpublished, so no later 2027 school date is '
                 'asserted. Romanian names carry their English gloss as name_en.'),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + '\n',
                       encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'RO:bucuresti',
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
            'note': ('Romania national public holidays and the Bucharest school '
                     'calendar, kept out of base_jurisdiction_ids so the base stays '
                     'the 32 comparison ids the other cities carry.'),
        },
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(store['holiday_registry']['jurisdiction_ids']))
    print('sidecar sha256', side_sha)


if __name__ == '__main__':
    main()
