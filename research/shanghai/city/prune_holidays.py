#!/usr/bin/env python3
"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (86 scopes, 957 holiday rows, 207
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Chinese host scopes (CN, CN:shanghai), and
records the host rows in holiday-supplement.json with its own digest.

Same shape as the Hanoi, Taipei and Sydney stores: base rows and host rows both
live in `holidays`; the sidecar repeats the host rows so the pin is
self-checking. The five 调休上班日 rows are `substitute_workday`, never
`public_holiday`, so the renderer's public layer never paints them.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/shanghai/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-3778bbbb.json')
EDITION_REL = 'references/editions/school_holidays-3778bbbb.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['CN', 'CN:shanghai']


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
                     'coverage rows), including the CN and CN:shanghai layers. This '
                     'store keeps the 32 comparison ids as its base and the two '
                     'Chinese host scopes in this sidecar; both the base rows and '
                     'the host rows are copied from the pinned edition without '
                     'rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('China national public holidays (CN, 13 rows from the 国务院办公厅 '
                 '关于2027年部分节假日安排的通知, 国办发明电〔2026〕10号, 5 November '
                 '2026): New Year 1-3 January; the Spring Festival block 5-13 February '
                 '(nine printed days, 农历除夕 5 February through 正月初八 13 February, '
                 'the 正月初一 Lunar New Year day being Saturday 6 February); Qingming '
                 '3-5 April; Labour Day 1-5 May; Dragon Boat 9 June; Mid-Autumn 15 '
                 'September; National Day 1-7 October; and New Year\'s Day 2028 on '
                 '1 January, rule-derived at the window edge. Five compensatory '
                 'workdays are stored as `substitute_workday`, never as holidays: '
                 'Sunday 31 January (Spring Festival), Sunday 14 February (Spring '
                 'Festival), Saturday 8 May (Labour Day), Sunday 26 September (National '
                 'Day) and Saturday 9 October (National Day). The Northbound 调休 day '
                 'is a working day; it is never painted on the holiday layer. '
                 'Shanghai school layer (CN:shanghai, 2 rows): winter break '
                 '23 January-21 February 2027 and summer break 1 July-31 August 2027, '
                 'both from the Shanghai Municipal Education Commission\'s 2026/27 '
                 '校历; the 2027/28 school year is not published at the access date, '
                 'so the September 2027 onward coverage row is an explicit pending '
                 'bracket rather than an inferred break.'),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True,
                                  indent=2) + '\n', encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'CN:shanghai',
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
            'note': ('China national and Shanghai school rows published for Shanghai, '
                     'kept out of base_jurisdiction_ids so the base stays the 32 '
                     'comparison ids the other cities carry. The five 调休 days are '
                     '`substitute_workday` rows inside this supplement and are never '
                     'painted on the holiday layer.'),
        },
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(store['holiday_registry']['jurisdiction_ids']))
    print('sidecar sha256', side_sha)


if __name__ == '__main__':
    main()
