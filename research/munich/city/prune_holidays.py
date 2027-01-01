#!/usr/bin/env python3
"""Prune Munich's merged registry layer to the 32 comparison ids.

Mirrors research/dublin/city/prune_holidays.py and research/london/city/
prune_holidays.py. Munich's host scope is DE-BY (Bavaria's statewide
Ferienordnung scope); under the shared host_scope_ids rule the host lane
keeps DE (the German federal public-holiday layer) plus DE-BY (regional
public + school rows). Both host scopes are already among the 32 comparison
ids, so no host scope is appended (the Dublin/London pattern, not the
Milan/Stockholm append pattern) and the store lists the 32 ids once.

The DE-BY school layer is carried by the pinned edition's own DE-BY school
rows (12 rows), so the revision-1 host-lane requirement (a public layer plus
a school layer or an evidenced no_applicable_days finding) is satisfied by
the edition rows themselves: no store-side finding is needed and none is
invented. The host layer is copied verbatim into holiday-supplement.json;
the declared gaps (school-free Saturdays left to schools; no amendment check
on the BayMBl. 2022 Nr. 747 edition) stay declared in the store and are
named in the supplement note.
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
HOST_IDS = ['DE', 'DE-BY']
HOST_SCHOOL_SCOPE = 'DE-BY'
CHECKED_ON = '2026-12-06'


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
                     'including DE (the German federal public-holiday layer) and '
                     'DE-BY (Bavaria: regional public holidays plus the statewide '
                     'school Ferienordnung) — both of which are Munich\'s host '
                     'layers. The base rows and the DE/DE-BY host rows are copied '
                     'from the edition without rewording.'),
        },
        'jurisdiction_ids': HOST_IDS,
        'holidays': host_rows,
        'coverage': host_cov,
        'note': ('Munich\'s host lane is DE + DE-BY under the shared host_scope_ids '
                 'rule (host_jurisdiction_id DE-BY keeps its region plus the country '
                 'prefix): the 10 DE federal public_holiday rows (plus the DE '
                 'public_holiday_coverage row) and the DE-BY layer (14 public_holiday '
                 'rows, 12 school_holiday rows and 3 school_holiday_coverage + 1 '
                 'public_holiday_coverage rows) are copied verbatim from the pinned '
                 'edition. Bavaria sets school holidays statewide by a single '
                 'Ferienordnung (Bayerisches Staatsministerium für Unterricht und '
                 'Kultus, Art. 5 Abs. 2 BayEUG; km.bayern.de + BayMBl. 2022 Nr. 747, '
                 'captured 2026-12-05); there is no separate Munich city school '
                 'calendar, so the DE-BY school rows are the host school layer and '
                 'the revision-1 host-lane requirement is met by the edition rows '
                 'themselves — no store-side finding is needed and none was '
                 'invented. Declared gaps stay declared: school-free Saturdays are '
                 'left to individual schools (no fixed list exists) and no amendment '
                 'check was made on the 7 December 2022 Ferienordnung edition.'),
    }
    SIDECAR.write_text(canonical(sidecar), encoding='utf-8')
    side_sha = hashlib.sha256(SIDECAR.read_bytes()).hexdigest()
    store['holidays'] = rows
    store['coverage'] = cov
    store['holiday_registry'] = {
        'path': EDITION_REL, 'sha256': ed_sha, 'host_jurisdiction_id': 'DE-BY',
        'base_jurisdiction_ids': list(BASE_IDS),
        'jurisdiction_ids': list(BASE_IDS) + [x for x in HOST_IDS if x not in BASE_IDS],
        'base_holiday_rows': len(base_rows), 'holiday_rows': len(rows),
        'base_coverage_rows': len(base_cov), 'coverage_rows': len(cov),
        'supplement': {'path': SIDECAR.name, 'sha256': side_sha,
                       'jurisdiction_ids': HOST_IDS, 'holiday_rows': len(host_rows),
                       'coverage_rows': len(host_cov),
                       'note': ('German federal public-holiday layer (DE) and the '
                                'Bavarian DE-BY layer (regional public holidays + '
                                'statewide school Ferienordnung) copied verbatim '
                                'from the pinned registry edition.')},
    }
    STORE.write_text(canonical(store), encoding='utf-8')
    print('base rows', len(base_rows), 'host rows', len(host_rows), 'total', len(rows))
    print('base coverage', len(base_cov), 'host coverage', len(host_cov), 'total', len(cov))
    print('scopes', len(keep), 'sidecar sha256', side_sha)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())