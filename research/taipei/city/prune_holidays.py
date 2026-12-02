"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (83 scopes, 905 holiday rows, 199
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Taiwanese host scopes (TW, TW:taipei), and
records the host rows in holiday-supplement.json with its own digest.

Same shape as the Hanoi, Sydney, Athens, Rome, Milan and Ho Chi Minh City
stores: base rows and host rows both live in `holidays`; the sidecar repeats
the host rows so the pin is self-checking.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/taipei/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-3ae3ddec.json')
EDITION_REL = 'references/editions/school_holidays-3ae3ddec.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['TW', 'TW:taipei']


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
            'note': ('The shared registry carries 83 scopes (905 holiday rows, 199 '
                     'coverage rows), including the TW and TW:taipei layers. This '
                     'store keeps the 32 comparison ids as its base and the two '
                     'Taiwanese host scopes in this sidecar; both the base rows and '
                     'the host rows are copied from the pinned edition without '
                     'rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Taiwan national public holidays (TW, 22 rows from the 行政院 函 '
                 '院授人培字第1153026132號 of 21 May 2026, which approves the 116年 '
                 '(2027) government office calendar, read with the 紀念日及節日實施條例): '
                 'opening day 1 January; the Lunar New Year block 4-10 February (小年夜 '
                 '4 February, 除夕 5 February, 春節 6-8 February, and the 9-10 February '
                 '補假 for the 初一/初二 weekend); Peace Memorial Day 28 February with '
                 'its 1 March 補假; Children\'s Day 4 April with its 6 April 補假 and '
                 'Qingming 5 April; Labour Day 1 May with its 30 April 補假; Dragon Boat '
                 '9 June; Mid-Autumn 15 September; Teachers\' Day 28 September; National '
                 'Day 10 October with its 11 October 補假; Retrocession Day 25 October; '
                 'Constitution Day 25 December with its 24 December 補假; and 31 December '
                 'as the 補假 for 1 January 2028. No 補行上班 (make-up workday) row is '
                 'printed, so none is stored. The Taipei school layer (TW:taipei, 2 '
                 'rows) is 寒假 21 January-10 February 2027, which overlaps the Lunar '
                 'New Year block, and 暑假 1 July-29 August 2027; the summer end is the '
                 '教育部 辦法 第4條 principle, not a city-printed date, and the row is '
                 'flagged for confirmation. The 116學年度 (2027/28) calendar is not '
                 'published, so its second semester is a pending coverage row.'),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + '\n',
                       encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'TW:taipei',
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
            'note': ('Taiwan national and Taipei school rows published for Taipei, kept '
                     'out of base_jurisdiction_ids so the base stays the 32 comparison '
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
