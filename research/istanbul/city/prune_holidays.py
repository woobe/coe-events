#!/usr/bin/env python3
"""Prune Istanbul's merged registry layer to the 32 comparison ids + host scopes.

Mirrors research/geneva/city/prune_holidays.py (and the Doha/São Paulo/DC/
Chicago/Munich/Dublin/Atlanta helpers). Istanbul's host scope is TR:istanbul
(the İstanbul İl MEM Çalışma Takvimi school layer); under the shared
host_scope_ids rule the host lane keeps TR (the national public-holiday layer:
21 rows under Law 2429 / the Diyanet dated table) and TR:istanbul (10 school
rows from the MEB 2026-2027 genelge and the İstanbul İl MEM working calendar).
The pinned edition f8744935 carries NO intermediate state/region scope for
Istanbul (Turkey is a unitary state; the MEB national calendar applies and no
TR-XX province scope exists in the registry), so the keep-set is 32 base ids +
the two non-base host scopes TR and TR:istanbul = 34 deduplicated ids (the
two-layer pattern; compare the three-layer pitfall: AU-QLD/US-GA stores carry a
state scope, Istanbul does not). TR is not among the 32 comparison base ids,
so both host layers are carried by the supplement.

The host layers are carried by the pinned edition's own TR and TR:istanbul rows,
so the revision-1 host-lane requirement (a public layer plus a school layer or
an evidenced no_applicable_days finding) is satisfied by the edition rows
themselves: no store-side finding is needed and none is invented. The TR +
TR:istanbul host rows are copied verbatim into holiday-supplement.json; the
declared gaps stay declared in the store. No existing TR row is re-graded.

The holiday_registry pin carries all four fields the card requires: path,
sha256, edition_copy, edition_copy_sha256 — all pinned to edition f8744935
(the registry layer whose live file references/school_holidays.json hashes to
the same edition sha f8744935a6f0978c2d8f563c36ee3f441abdb3702ddd313b4ccb15706019412b).

    python3 prune_holidays.py            # write
    python3 prune_holidays.py --check    # assert the counts already agree
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

CITY = Path(__file__).resolve().parent
STORE = CITY / 'city.json'
BACKUP = CITY / 'city.pre-holiday-prune.json'
SIDECAR = CITY / 'holiday-supplement.json'
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/school_holidays-f8744935.json')
EDITION_REL = 'references/editions/school_holidays-f8744935.json'
BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['TR', 'TR:istanbul']
HOST_SCHOOL_SCOPE = 'TR:istanbul'
HOST_JURISDICTION_ID = 'TR:istanbul'
CHECKED_ON = '2026-12-13'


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
    missing = sorted((set(BASE_IDS) | set(HOST_IDS)) - set(edition.get('jurisdiction_ids') or []))
    assert not missing, 'edition missing base/host jurisdictions: {}'.format(missing)
    host_rows = [r for r in edition['holidays'] if r['jurisdiction_id'] in HOST_IDS]
    host_cov = [r for r in edition['coverage'] if r['jurisdiction_id'] in HOST_IDS]
    host_school = [r for r in host_rows if r.get('kind') == 'school_holiday']
    if args.check:
        rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
        cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
        reg = store['holiday_registry']
        side = json.loads(SIDECAR.read_text(encoding='utf-8'))
        side_digest = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
        checks = {
            'holidays_pruned': len(store['holidays']) == len(rows) == reg['holiday_rows'],
            'coverage_pruned': len(store['coverage']) == len(cov) == reg['coverage_rows'],
            'jurisdiction_ids': sorted(reg['jurisdiction_ids']) == sorted(keep),
            'base_ids_32': sorted(reg['base_jurisdiction_ids']) == sorted(BASE_IDS),
            'host_rows': reg['holiday_rows'] - reg['base_holiday_rows'] == len(host_rows)
                         == len(side['holidays'])
                         and sorted(canonical(r) for r in host_rows)
                             == sorted(canonical(r) for r in side['holidays']),
            'host_coverage': reg['coverage_rows'] - reg['base_coverage_rows'] == len(host_cov)
                             == len(side['coverage']),
            'host_school_lane': len(host_school) > 0
                                and all(r['jurisdiction_id'] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
            'host_public_lane': any(r.get('kind') == 'public_holiday' for r in host_rows),
            'edition_cov_verbatim': all(r in side['coverage'] for r in host_cov),
            'supplement_digest': side_digest == reg['supplement']['sha256'],
            'edition_digest': reg['sha256'] == ed_sha and reg['path'] == EDITION_REL,
            'edition_copy_pin': reg.get('edition_copy') == EDITION_REL
                                and reg.get('edition_copy_sha256') == ed_sha,
        }
        for name, ok in checks.items():
            print('{:20s} {}'.format(name, 'OK' if ok else 'FAIL'))
        raise SystemExit(0 if all(checks.values()) else 1)
    if not BACKUP.exists():
        shutil.copyfile(STORE, BACKUP)
    rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
    cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
    base_rows = [r for r in rows if r['jurisdiction_id'] in set(BASE_IDS) - set(HOST_IDS)]
    base_cov = [r for r in cov if r['jurisdiction_id'] in set(BASE_IDS) - set(HOST_IDS)]
    n_tr_public = len([r for r in host_rows if r['jurisdiction_id'] == 'TR'
                       and r.get('kind') == 'public_holiday'])
    n_ist_school = len(host_school)
    sidecar = {
        'schema_version': 'city-holiday-supplement/1',
        'city_slug': store['city_slug'],
        'checked_on': CHECKED_ON,
        'base_registry': {
            'path': EDITION_REL, 'sha256': ed_sha,
            'note': ('The pinned edition carries the 32 comparison jurisdictions '
                     'plus the Turkish host layers TR (national public holidays: '
                     '{} rows under Law 2429 / the Diyanet dated table) and '
                     'TR:istanbul ({} school rows from the MEB 2026-2027 genelge '
                     'and the İstanbul İl MEM Çalışma Takvimi). The base rows and '
                     'the TR + TR:istanbul host rows are copied from the edition '
                     'without rewording; no existing TR row is re-graded.').format(
                         n_tr_public, n_ist_school),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Istanbul\'s host lane is TR + TR:istanbul under the shared '
                 'host_scope_ids rule (host_jurisdiction_id TR:istanbul; the pinned '
                 'edition carries no intermediate state/region scope for Istanbul — '
                 'Turkey is a unitary state and the MEB national calendar applies, '
                 'and TR is not among the 32 comparison base ids): the TR '
                 'public_holiday rows ({} national holidays) are the public layer, '
                 'and the TR:istanbul layer ({} school_holiday rows) is the host '
                 'school layer. The İstanbul İl MEM sets the school calendar for '
                 'Istanbul venues, so the TR:istanbul school rows are the host '
                 'school layer and the revision-1 host-lane requirement is met by '
                 'the edition rows themselves — no store-side finding is needed and '
                 'none was invented. The declared gaps stay declared in the store '
                 '(no venue selected; the edition\'s own coverage rows carry each '
                 'scope\'s status).').format(n_tr_public, n_ist_school),
    }
    SIDECAR.write_text(canonical(sidecar), encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL, 'sha256': ed_sha,
        'edition_copy': EDITION_REL, 'edition_copy_sha256': ed_sha,
        'host_jurisdiction_id': HOST_JURISDICTION_ID,
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS) + [x for x in HOST_IDS if x not in BASE_IDS],
        'base_holiday_rows': len(base_rows), 'holiday_rows': len(rows),
        'base_coverage_rows': len(base_cov), 'coverage_rows': len(cov),
        'supplement': {'path': SIDECAR.name, 'sha256': side_sha,
                       'jurisdiction_ids': HOST_IDS,
                       'holiday_rows': len(host_rows), 'coverage_rows': len(host_cov),
                       'note': ('The Turkish national public-holiday layer (TR: {} '
                                'rows under Law 2429 / the Diyanet dated table) and '
                                'the Istanbul city school layer (TR:istanbul: {} '
                                'school rows from the MEB genelge and the İstanbul '
                                'İl MEM Çalışma Takvimi) copied verbatim from the '
                                'pinned registry edition; the edition carries no '
                                'intermediate state/region scope for Istanbul, and '
                                'TR is not among the 32 comparison base ids, so '
                                'both host layers are carried by the supplement.')
                        .format(n_tr_public, n_ist_school)},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)
    return 0


if __name__ == '__main__':
    main()