#!/usr/bin/env python3
"""Prune D.C.'s merged registry layer to the 32 comparison ids + host scopes.

Mirrors research/chicago/city/prune_holidays.py (and the Munich/Dublin/Atlanta
helpers). D.C.'s host scope is US:DC:dcps (D.C. Public Schools); under the
shared host_scope_ids rule the host lane keeps US (the federal public-holiday
layer, already among the 32 comparison ids) and US:DC:dcps (the school layer).
The pinned edition a149ef49 carries NO intermediate state layer for D.C. (no
US-DC scope exists in the registry), so the keep-set is 32 base ids + the one
non-base host scope US:DC:dcps = 33 deduplicated ids (the Chicago pattern minus
the state layer; compare the three-layer pitfall: AU-QLD/US-GA stores carry a
state scope, D.C. does not).

The host school layer is carried by the pinned edition's own US:DC:dcps school
rows, so the revision-1 host-lane requirement (a public layer plus a school
layer or an evidenced no_applicable_days finding) is satisfied by the edition
rows themselves: no store-side finding is needed and none is invented. The
US:DC:dcps host rows are copied verbatim into holiday-supplement.json; the
declared gaps stay declared in the store.

The holiday_registry pin carries all four fields the DC S1 card requires:
path, sha256, edition_copy, edition_copy_sha256 — all pinned to edition
a149ef49 (the registry layer merged by the WAVE0-MERGE card, edition
a149ef49c91321948147cbd7cb07dd5b8f671c1da49f8dd410af58ca8735b4be).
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
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/school_holidays-a149ef49.json')
EDITION_REL = 'references/editions/school_holidays-a149ef49.json'
BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['US:DC:dcps']
HOST_SCHOOL_SCOPE = 'US:DC:dcps'
HOST_JURISDICTION_ID = 'US:DC:dcps'
CHECKED_ON = '2026-12-12'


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
    missing = sorted(set(BASE_IDS) - set(edition.get('jurisdiction_ids') or []))
    assert not missing, 'edition missing base jurisdictions: {}'.format(missing)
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
    sidecar = {
        'schema_version': 'city-holiday-supplement/1',
        'city_slug': store['city_slug'],
        'checked_on': CHECKED_ON,
        'base_registry': {
            'path': EDITION_REL, 'sha256': ed_sha,
            'note': ('The pinned edition carries the 32 comparison jurisdictions '
                     'including US (the federal public-holiday layer, already one '
                     'of the 32) and US:DC:dcps (D.C. Public Schools: the school '
                     'calendar). The base rows and the US:DC:dcps host rows are '
                     'copied from the edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('D.C.\'s host lane is US + US:DC:dcps under the shared '
                 'host_scope_ids rule (host_jurisdiction_id US:DC:dcps keeps the '
                 'country prefix US; the pinned edition carries no intermediate '
                 'state layer for D.C. — no US-DC scope exists): the US '
                 'public_holiday rows stay within the 32 comparison ids, and the '
                 'US:DC:dcps layer ({} school_holiday rows + {} coverage rows) is '
                 'copied verbatim from the pinned edition. D.C. Public Schools '
                 'sets the school calendar for D.C. venues, so the US:DC:dcps '
                 'school rows are the host school layer and the revision-1 '
                 'host-lane requirement is met by the edition rows themselves — '
                 'no store-side finding is needed and none was invented. The '
                 'declared gaps stay declared in the store (no venue selected; '
                 'the edition\'s own coverage rows carry each scope\'s status).'.format(
                     len(host_school), len(host_cov))),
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
                       'jurisdiction_ids': HOST_IDS, 'holiday_rows': len(host_rows),
                       'coverage_rows': len(host_cov),
                       'note': ('The District of Columbia Public Schools '
                                '(US:DC:dcps) school calendar layer copied verbatim '
                                'from the pinned registry edition; D.C. has no '
                                'intermediate state layer in the edition, and the '
                                'US federal public-holiday layer stays within the '
                                '32 comparison ids.')},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())