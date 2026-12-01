"""Prune the merged store's holiday layer to the six-layer set.

The converter copies the whole pinned edition (62 scopes, 696 holiday rows, 145
coverage rows). This step keeps the 32 comparison ids every published city
carries as its base, plus the two Italian host scopes (IT, IT:roma), and records
the host rows in holiday-supplement.json with its own digest.

Same shape as the Milan, Stockholm and Madrid stores: base rows and host rows
both live in `holidays`; the sidecar repeats the host rows so the pin is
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
CITY = ROOT / 'research/rome/city'
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-a573c1a2.json')
EDITION_REL = 'references/editions/school_holidays-a573c1a2.json'

BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['IT', 'IT:roma']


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
            'note': ('The shared registry carries 62 scopes (all 62 with rows; GR:attica '
                     'is present in this edition). This store keeps the 32 comparison ids '
                     'as its base and the two Italian host scopes in this sidecar; both the '
                     'base rows and the host rows are copied from the pinned edition '
                     'without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Italian public holidays (IT, 13 rows from the Presidenza del Consiglio '
                 'statutory list: the 11 2027 observances plus New Year and Epiphany '
                 '2028-01-01/06, which fall inside the coverage window) and the Lazio '
                 'school calendar published for Roma (IT:roma, 6 rows from Regione Lazio '
                 'Circolare n. 143880 of 11 February 2026 and D.Lgs. 297/1994 art. 74), '
                 'copied from the pinned registry edition a573c1a2. The IT coverage row '
                 'spans 2027-01-01..2028-01-07. The IT:roma rows carry three coverage '
                 'entries: the published 2026/27 school year to 2027-06-08, the rule-'
                 'derived summer to 2027-08-31, and a 2027-09-01..2028-01-07 row whose '
                 'absence_breaks/absence_kind=pending declares the 2027/28 Christmas, '
                 'Easter and summer breaks as not yet published, not filled.'),
    }
    SIDECAR.write_text(json.dumps(sidecar, ensure_ascii=False, sort_keys=True, indent=2) + '\n',
                       encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()

    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL,
        'sha256': ed_sha,
        'host_jurisdiction_id': 'IT:roma',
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
            'note': ('Italian national public holidays and the Lazio school calendar '
                     'published for Roma, kept out of base_jurisdiction_ids so the base '
                     'stays the 32 comparison ids the other cities carry.'),
        },
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(store['holiday_registry']['jurisdiction_ids']))
    print('sidecar sha256', side_sha)


if __name__ == '__main__':
    main()
