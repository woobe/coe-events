"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (67 scopes, 745 holiday rows, 154
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Greek host scopes (GR, GR:attica), and records
the host rows in holiday-supplement.json with its own digest.

Same shape as the Milan, Stockholm, Madrid and Rome stores: base rows and host
rows both live in `holidays`; the sidecar repeats the host rows so the pin is
self-checking.

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path('/home/joe/repo_dev/coe-events')
CITY = ROOT / 'research/athens/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-a76f6ff1.json')
EDITION_REL = 'references/editions/school_holidays-a76f6ff1.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['GR', 'GR:attica']


def canonical(store):
    return json.dumps(store, ensure_ascii=False, sort_keys=True, indent=2) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    edition = json.loads(EDITION.read_text(encoding='utf-8'))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding='utf-8'))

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
        'checked_on': '2026-12-01',
        'base_registry': {
            'path': EDITION_REL,
            'sha256': ed_sha,
            'note': ('The shared registry carries 67 scopes (745 holiday rows, 154 '
                     'coverage rows), including the rebuilt GR and GR:attica layers. '
                     'This store keeps the 32 comparison ids as its base and the two '
                     'Greek host scopes in this sidecar; both the base rows and the '
                     'host rows are copied from the pinned edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Greek national public holidays (GR, 11 rows: the 9 2027 '
                 'observances and New Year and Epiphany 2028-01-01/06, which fall '
                 'inside the coverage window) and the Attica school calendar '
                 'published for GR:attica (3 rows: Christmas 2026-12-24..2027-01-07, '
                 'Orthodox Easter 2027-04-26..2027-05-07 and summer '
                 '2027-06-22..2027-08-31), copied from the pinned registry edition '
                 'a76f6ff1. The GR coverage row spans 2027-01-01..2028-01-07. The '
                 'GR:attica rows carry three coverage entries: the published 2026/27 '
                 'school year to 2027-06-21, the rule-derived summer to 2027-08-31, '
                 'and a 2027-09-01..2028-01-07 row whose absence_breaks/'
                 'absence_kind=pending declares the 2027/28 Christmas, Easter and '
                 'summer breaks as not yet published, not filled.'),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + '\n',
                       encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'GR:attica',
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
            'note': ('Greek national public holidays and the Attica school calendar '
                     'published for Athens, kept out of base_jurisdiction_ids so the '
                     'base stays the 32 comparison ids the other cities carry.'),
        },
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(store['holiday_registry']['jurisdiction_ids']))
    print('sidecar sha256', side_sha)


if __name__ == '__main__':
    main()
