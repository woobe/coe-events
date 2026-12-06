#!/usr/bin/env python3
"""Prune London's merged registry layer to the 32 comparison ids plus the host
scopes GB:eng-wls and the host school subtree GB:eng-wls:camden.

Mirrors research/dublin/city/prune_holidays.py. London's host scope GB:eng-wls
is the England & Wales national public-holiday (bank holiday) scope and is
already one of the 32 comparison ids, so no host country scope is appended
(unlike Milan/Stockholm). The store additionally carries one evidenced
no_applicable_days coverage finding for the host scope (England & Wales
publishes no national school-holiday calendar; the authority's own GOV.UK page
routes term dates to local councils). That finding row is kept with the host
layer, is NOT an edition row, and is explained in the supplement note.

Since task t_09d80e39 the store's school layer is the pinned edition's
GB-ENG:camden rows re-scoped to the host school subtree GB:eng-wls:camden
(5 school_holiday + 2 school_holiday_coverage rows), so the host school lane
in city_calendar.spans_countries matches them (item.startswith(host + ":")).
Row shape and provenance are unchanged; only the jurisdiction id moves. The
edition carries no GB:eng-wls:camden id, so that scope is backed by the
supplement (the same backing rule city_store.py applies); GB-ENG:camden
stays in the 32-id base list but now carries zero rows in this store.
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
HOST_IDS = ['GB:eng-wls', 'GB:eng-wls:camden']
# The edition scope whose school rows are re-scoped into the host school
# subtree (only the jurisdiction id changes; shape and provenance are kept).
SCHOOL_SOURCE_IDS = ['GB-ENG:camden']
HOST_SCHOOL_SCOPE = 'GB:eng-wls:camden'
CHECKED_ON = '2026-12-06'

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n'

def _rescope(row):
    import copy
    moved = copy.deepcopy(row)
    moved['jurisdiction_id'] = HOST_SCHOOL_SCOPE
    return moved

def _expected_host_rows(edition):
    return ([r for r in edition['holidays'] if r['jurisdiction_id'] in HOST_IDS]
            + [_rescope(r) for r in edition['holidays']
               if r['jurisdiction_id'] in SCHOOL_SOURCE_IDS
               and r['kind'] == 'school_holiday'])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    edition = json.loads(EDITION.read_text(encoding='utf-8'))
    ed_sha = hashlib.sha256(EDITION.read_bytes()).hexdigest()
    store = json.loads(STORE.read_text(encoding='utf-8'))
    keep = set(BASE_IDS) | set(HOST_IDS)
    # GB:eng-wls:camden is not an edition id: it is backed by the supplement
    # (the same backing rule city_store.py applies), so only the base ids are
    # asserted against the pinned edition.
    missing = sorted(set(BASE_IDS) - set(edition.get('jurisdiction_ids') or []))
    assert not missing, 'edition missing base jurisdictions: {}'.format(missing)
    host_rows = _expected_host_rows(edition)
    host_cov_edition = [r for r in edition['coverage'] if r['jurisdiction_id'] in HOST_IDS]
    if args.check:
        rows = [r for r in store['holidays'] if r['jurisdiction_id'] in keep]
        cov = [r for r in store['coverage'] if r['jurisdiction_id'] in keep]
        reg = store['holiday_registry']
        side = json.loads(SIDECAR.read_text(encoding='utf-8'))
        side_digest = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
        host_cov = [r for r in cov if r['jurisdiction_id'] in HOST_IDS]
        findings = [r for r in side['coverage']
                    if str(r.get('finding') or r.get('status') or r.get('state') or '')
                    == 'no_applicable_days']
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
            'edition_cov_verbatim': all(r in side['coverage'] for r in host_cov_edition),
            'finding_evidenced': (
                len(findings) == 1
                and str(findings[0].get('jurisdiction_id')) in HOST_IDS
                and str(findings[0].get('finding_basis') or '') == 'affirmative'
                and str(findings[0].get('note') or '').strip()
                and str(findings[0].get('accessed_on') or '').strip()
                and str(findings[0].get('source_url') or '').startswith('http')),
            'supplement_digest': side_digest == reg['supplement']['sha256'],
            'edition_digest': reg['sha256'] == ed_sha and reg['path'] == EDITION_REL,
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
    host_cov = [r for r in cov if r['jurisdiction_id'] in HOST_IDS]
    findings = [r for r in host_cov
                if str(r.get('finding') or r.get('status') or r.get('state') or '')
                == 'no_applicable_days']
    assert len(findings) == 1, (
        'expected exactly one evidenced no_applicable_days finding for the host '
        'scope, got {}'.format(len(findings)))
    sidecar = {
        'schema_version': 'city-holiday-supplement/1',
        'city_slug': store['city_slug'],
        'checked_on': CHECKED_ON,
        'base_registry': {
            'path': EDITION_REL, 'sha256': ed_sha,
            'note': ('The pinned edition carries the 32 comparison jurisdictions '
                     'including GB:eng-wls, the England & Wales national scope that '
                     'is London\'s host layer. The base rows and the GB:eng-wls host '
                     'rows are copied from the edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('GB:eng-wls is the England & Wales national public-holiday (bank '
                 'holiday) scope: its 9 holiday rows (8 bank holidays in 2027 plus '
                 'the 3 January 2028 substitute day) and its public_holiday_coverage '
                 'row are copied verbatim from the pinned edition, together with the '
                 'evidenced no_applicable_days school-layer coverage finding for this '
                 'scope - a store-side finding with its own affirmative basis, note, '
                 'accessed_on date and source_url, NOT an edition row. England & Wales '
                 'publishes no national school-holiday calendar (the authority\'s '
                 'GOV.UK school-term-dates page, accessed 2026-12-05, prints no '
                 'England-wide 2027 calendar and routes term dates to each local '
                 'council). The store\'s school layer is the pinned edition\'s '
                 'GB-ENG:camden rows re-scoped to the host school subtree '
                 'GB:eng-wls:camden (5 school_holiday rows + 2 school_holiday_coverage '
                 'rows, "Term and holiday dates 2026 to 2027", Internet Archive '
                 'snapshot 2026-08-22 of https://www.camden.gov.uk/term-dates, rows\' '
                 'own accessed_on 2026-11-19/20): the same row shape and provenance, '
                 'only the jurisdiction id changes so the host school lane matches. '
                 'Camden is one London borough, not a chosen national authority; the '
                 'edition attests nothing after 2027-07-22, so no summer-break row '
                 'exists and none was invented; the venue\'s own borough/academy '
                 'authority remains an unresolved declared gap (kind '
                 'school_calendar).'),
    }
    SIDECAR.write_text(canonical(sidecar), encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL, 'sha256': ed_sha, 'host_jurisdiction_id': 'GB:eng-wls',
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS) + [x for x in HOST_IDS if x not in BASE_IDS],
        'base_holiday_rows': len(base_rows), 'holiday_rows': len(rows),
        'base_coverage_rows': len(base_cov), 'coverage_rows': len(cov),
        'supplement': {'path': SIDECAR.name, 'sha256': side_sha,
                       'jurisdiction_ids': HOST_IDS, 'holiday_rows': len(host_rows),
                       'coverage_rows': len(host_cov),
                       'note': ('England & Wales national bank-holiday layer copied '
                                'from the pinned registry edition (9 rows, its coverage '
                                'row and the evidenced no_applicable_days school '
                                'finding), plus the edition\'s GB-ENG:camden school '
                                'rows re-scoped to the host school subtree '
                                'GB:eng-wls:camden (5 school rows + 2 school coverage '
                                'rows, row shape and provenance unchanged).')},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)

if __name__ == '__main__':
    main()