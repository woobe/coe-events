#!/usr/bin/env python3
"""Prune Dublin's merged registry layer to 32 comparison ids plus IE."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

CITY = Path(__file__).resolve().parent
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/school_holidays-eee7c8a6.json')
EDITION_REL = 'references/editions/school_holidays-eee7c8a6.json'
BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['IE']

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    edition = json.loads(EDITION.read_text(encoding='utf-8'))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding='utf-8'))
    keep = set(BASE_IDS) | set(HOST_IDS)
    missing = sorted(keep - set(edition.get('jurisdiction_ids') or []))
    assert not missing, 'edition missing jurisdictions: {}'.format(missing)
    host_rows = [r for r in edition['holidays'] if r['jurisdiction_id'] in HOST_IDS]
    host_cov = [r for r in edition['coverage'] if r['jurisdiction_id'] in HOST_IDS]
    if args.check:
        rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
        cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
        reg = store['holiday_registry']
        side_digest = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
        checks = {
            'holidays_pruned': len(store['holidays']) == len(rows) == reg['holiday_rows'],
            'coverage_pruned': len(store['coverage']) == len(cov) == reg['coverage_rows'],
            'jurisdiction_ids': sorted(reg['jurisdiction_ids']) == sorted(keep),
            'base_ids_32': sorted(reg['base_jurisdiction_ids']) == sorted(BASE_IDS),
            'host_rows': reg['holiday_rows'] - reg['base_holiday_rows'] == len(host_rows),
            'host_coverage': reg['coverage_rows'] - reg['base_coverage_rows'] == len(host_cov),
            'supplement_digest': side_digest == reg['supplement']['sha256'],
            'edition_digest': reg['sha256'] == ed_sha and reg['path'] == EDITION_REL,
        }
        for name, ok in checks.items(): print('{:20s} {}'.format(name, 'OK' if ok else 'FAIL'))
        raise SystemExit(0 if all(checks.values()) else 1)
    if not BACKUP.exists(): shutil.copyfile(STORE, BACKUP)
    rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
    cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
    base_rows = [r for r in rows if r['jurisdiction_id'] in set(BASE_IDS) - set(HOST_IDS)]
    base_cov = [r for r in cov if r['jurisdiction_id'] in set(BASE_IDS) - set(HOST_IDS)]
    sidecar = {
        'schema_version': 'city-holiday-supplement/1',
        'city_slug': store['city_slug'],
        'checked_on': '2026-12-05',
        'base_registry': {
            'path': EDITION_REL, 'sha256': ed_sha,
            'note': ('The pinned edition carries the 32 comparison jurisdictions plus '
                     'Ireland (IE). The base rows and IE host rows are copied from the '
                     'edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('IE is the national Ireland school-holiday scope. The 2027 standardised '
                 'Christmas, February mid-term, Easter and October mid-term rows are '
                 'from the pinned edition. Summer 2027 is not standardised; no summer '
                 'end date is asserted, and that unknown is recorded in the research '
                 'declared gap.'),
    }
    SIDECAR.write_text(canonical(sidecar), encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL, 'sha256': ed_sha, 'host_jurisdiction_id': 'IE',
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS) + [x for x in HOST_IDS if x not in BASE_IDS],
        'base_holiday_rows': len(base_rows), 'holiday_rows': len(rows),
        'base_coverage_rows': len(base_cov), 'coverage_rows': len(cov),
        'supplement': {'path': SIDECAR.name, 'sha256': side_sha,
                       'jurisdiction_ids': HOST_IDS, 'holiday_rows': len(host_rows),
                       'coverage_rows': len(host_cov),
                       'note': 'Ireland national school-holiday layer, copied from the pinned registry edition.'},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)

if __name__ == '__main__': main()
