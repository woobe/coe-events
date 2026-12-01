"""Prune the merged Seattle store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (67 scopes, 742 holiday rows, 151
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base and nothing else: the three host layers this city shows —
US national, US-WA state and US-WA:sps school — are already members of that
32-id base, so the union neither grows nor needs a supplement. That is the
Vancouver / Los Angeles shape, not the Milan / Stockholm shape (two host ids
outside the base, 34 scopes).

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/seattle/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-6fa2f1a3.json')
EDITION_REL = 'references/editions/school_holidays-6fa2f1a3.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['US', 'US-WA', 'US-WA:sps']


def canonical(store):
    return json.dumps(store, ensure_ascii=False, sort_keys=True, indent=2) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding='utf-8'))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding='utf-8'))
    keep = set(BASE_IDS)

    if args.check:
        rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
        cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
        reg = store['holiday_registry']
        checks = {
            'holidays_pruned': len(store['holidays']) == len(rows) == reg['holiday_rows'],
            'coverage_pruned': len(store['coverage']) == len(cov) == reg['coverage_rows'],
            'jurisdiction_ids': sorted(reg['jurisdiction_ids']) == sorted(keep),
            'base_ids_32': sorted(reg['base_jurisdiction_ids']) == sorted(BASE_IDS),
            'host_ids_in_base': set(HOST_IDS) <= keep,
            'host_rows': reg['holiday_rows'] == reg['base_holiday_rows'],
            'host_coverage': reg['coverage_rows'] == reg['base_coverage_rows'],
            'edition_digest': reg['sha256'] == ed_sha and reg['path'] == EDITION_REL,
            'edition_has_all_ids': not (keep - set(edition.get('jurisdiction_ids') or [])),
        }
        for name, ok in checks.items():
            print('{:22s} {}'.format(name, 'OK' if ok else 'FAIL'))
        raise SystemExit(0 if all(checks.values()) else 1)

    if not BACKUP.exists():
        shutil.copyfile(STORE, BACKUP)
    rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
    cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'US-WA:sps',
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS),
        'base_holiday_rows': len(rows),
        'holiday_rows': len(rows),
        'base_coverage_rows': len(cov),
        'coverage_rows': len(cov),
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('rows', len(rows), 'coverage', len(cov), 'scopes', len(BASE_IDS))
    print('host layers inside base:', ', '.join(HOST_IDS))


if __name__ == '__main__':
    main()
