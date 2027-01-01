#!/usr/bin/env python3
"""Prune São Paulo's merged registry layer to the 32 comparison ids + host scopes.

Mirrors research/rio-de-janeiro/city/prune_holidays.py (the BR two-tier shape)
and research/berlin/city/prune_holidays.py.

São Paulo's host scope is BR:sao-paulo (the SEDUC-SP school-calendar layer,
Resolução SEDUC nº 80/2026); under the shared host_scope_ids rule the host lane
keeps BR (the Brazilian federal public-holiday layer) and BR:sao-paulo (the
school layer). Brazil's registry lane is TWO-tier: the edition carries BR,
BR:rio-de-janeiro and BR:sao-paulo and NO intermediate state row, so the
keep-set is 32 + 2 = 34 deduplicated ids — the same shape as the published Rio
store (32 + BR + BR:rio-de-janeiro). No state scope is invented.

The host school layer is carried by the pinned edition's own BR:sao-paulo
school rows (10), so the revision-1 host-lane requirement (a public layer plus
a school layer, or an evidenced no_applicable_days finding) is satisfied by the
edition rows themselves: no store-side finding is needed and none is invented.
The BR/BR:sao-paulo host rows are copied verbatim into holiday-supplement.json;
the declared gaps stay declared in the store.

The pinned block carries path, sha256, edition_copy and edition_copy_sha256
(the card's four pin fields) plus the base/host id lists and row counts.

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
EDITION = Path('/home/joe/.hermes/skills/plan-event/references/editions/'
               'school_holidays-f8744935.json')
EDITION_REL = 'references/editions/school_holidays-f8744935.json'
BASE_IDS = [
 'CA', 'CA-BC', 'CA-BC:vsb', 'CA-ON', 'CA-ON:tdsb', 'CA-QC', 'CA-QC:cssdm',
 'CA-QC:cssmb', 'CA-QC:csspi', 'CA-QC:emsb', 'CA-QC:lbpsb', 'CA-QC:montreal',
 'DE', 'DE-BE', 'DE-BY', 'DE-HE', 'GB-ENG:camden', 'GB-NIR', 'GB-SCT',
 'GB-SCT:edinburgh', 'GB-WLS:cardiff', 'GB:eng-wls', 'IE', 'US', 'US-CA',
 'US-CA:lausd', 'US-CA:sfusd', 'US-NY', 'US-NY:nyc', 'US-NY:nycps', 'US-WA',
 'US-WA:sps',
]
HOST_IDS = ['BR', 'BR:sao-paulo']
HOST_SCHOOL_SCOPE = 'BR:sao-paulo'
HOST_JURISDICTION_ID = 'BR:sao-paulo'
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
    missing = sorted((set(BASE_IDS) | set(HOST_IDS))
                     - set(edition.get('jurisdiction_ids') or []))
    assert not missing, 'edition missing jurisdictions: {}'.format(missing)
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
            'scopes_34': len(reg['jurisdiction_ids']) == 34,
            'base_ids_32': sorted(reg['base_jurisdiction_ids']) == sorted(BASE_IDS),
            'host_rows': reg['holiday_rows'] - reg['base_holiday_rows'] == len(host_rows)
                         == len(side['holidays']),
            'host_rows_verbatim': sorted(canonical(r) for r in host_rows)
                                 == sorted(canonical(r) for r in side['holidays']),
            'host_coverage': reg['coverage_rows'] - reg['base_coverage_rows'] == len(host_cov)
                             == len(side['coverage']),
            'host_coverage_verbatim': sorted(canonical(r) for r in host_cov)
                                      == sorted(canonical(r) for r in side['coverage']),
            'host_school_lane': len(host_school) > 0
                                and all(r['jurisdiction_id'] == HOST_SCHOOL_SCOPE
                                        for r in host_school),
            'no_state_scope': not any(i.startswith('BR-') for i in reg['jurisdiction_ids']),
            'supplement_digest': side_digest == reg['supplement']['sha256'],
            'edition_digest': (reg['sha256'] == ed_sha and reg['path'] == EDITION_REL
                               and reg['edition_copy'] == EDITION_REL
                               and reg['edition_copy_sha256'] == ed_sha),
        }
        for name, ok in checks.items():
            print('{:24s} {}'.format(name, 'OK' if ok else 'FAIL'))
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
                     'plus BR (Brazilian federal public holidays) and '
                     'BR:sao-paulo (the São Paulo school calendar layer). '
                     "Brazil's registry lane is two-tier: the edition carries BR, "
                     'BR:rio-de-janeiro and BR:sao-paulo and no intermediate state '
                     'row, so the host lane is country + school scope. The base rows '
                     'and the BR/BR:sao-paulo host rows are copied from the '
                     'edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ("São Paulo's host lane is BR + BR:sao-paulo under the shared "
                 'host_scope_ids rule (host_jurisdiction_id BR:sao-paulo keeps its '
                 'country prefix BR): the 19 BR federal public_holiday rows and the '
                 '10 BR:sao-paulo school_holiday rows (SEDUC-SP calendar, Resolução '
                 'SEDUC nº 80/2026; the state authority rides under the city scope id '
                 'per the N3 disclosure recorded in the scope map) are copied '
                 'verbatim from the pinned edition. The revision-1 host-lane '
                 'requirement is met by the edition rows themselves — no store-side '
                 'finding is needed and none was invented. The BR rows are byte-identical '
                 'across the a149ef49, b96a040f and f8744935 editions (39 rows, digest '
                 '32e2bfbe3803), so the host lane is unchanged by the edition move; the '
                 'build pins the edition the live registry and the coverage ledger carry '
                 'at build time. The declared gaps stay declared in the store (no venue '
                 'selected; the edition\'s own coverage rows carry each scope\'s '
                 'status).'),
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
                       'note': ('Brazil federal public-holiday layer (BR) and the '
                                'São Paulo school calendar layer '
                                '(BR:sao-paulo) copied verbatim from the pinned '
                                'registry edition.')},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
