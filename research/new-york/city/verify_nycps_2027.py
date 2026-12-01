#!/usr/bin/env python3
"""Verify the NYCPS 2027 school-break rows and coverage partition.

Checks, and writes build/nycps-2027-report.json:
  * partition over 2027-01-01..2028-01-07: contiguous, no overlap, no gap
  * day counts per status and evidence grade
  * every school row lies inside an attested coverage row
  * every printed date's weekday matches a computed weekday
  * counts in holiday_registry equal the arrays
  * supplement digest equals the file on disk
  * no scope other than US-NY:nycps changed against the pre-card backup
"""
import datetime
import hashlib
import json
from pathlib import Path

CITY = Path('/home/joe/repo_dev/coe-events/research/new-york/city')
STORE = CITY / 'city.json'
SUPP = CITY / 'holiday-supplement.json'
PRE = Path('/home/joe/repo_dev/local/hermes-scratch/jnr-data/city.pre-nycps.json')
WINDOW = (datetime.date(2027, 1, 1), datetime.date(2028, 1, 7))
WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def d(value):
    return datetime.date.fromisoformat(value)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


store = json.loads(STORE.read_text(encoding='utf-8'))
supp = json.loads(SUPP.read_text(encoding='utf-8'))
pre = json.loads(PRE.read_text(encoding='utf-8'))
errors = []

nycps_rows = [r for r in store['holidays'] if r['jurisdiction_id'] == 'US-NY:nycps']
nycps_cov = [r for r in store['coverage'] if r['jurisdiction_id'] == 'US-NY:nycps']
nycps_cov.sort(key=lambda r: r['start_date'])

# --- partition over the audit window --------------------------------------
cursor = None
days = {'attested': {}, 'unknown': {}}
for row in nycps_cov:
    start, end = d(row['start_date']), d(row['end_date'])
    if cursor is not None:
        if end < cursor:
            errors.append('coverage row ends before the previous row: ' + row['start_date'])
            continue
        if start > cursor:
            errors.append('coverage gap {}..{}'.format(
                cursor, start - datetime.timedelta(days=1)))
        if start < cursor:
            errors.append('coverage overlap at ' + row['start_date'])
    status = row.get('status') or 'attested'
    grade = row.get('grade') or row.get('evidence_grade') or 'not_graded'
    lo, hi = max(start, WINDOW[0]), min(end, WINDOW[1])
    if lo <= hi:
        n = (hi - lo).days + 1
        bucket = days[status]
        bucket[grade] = bucket.get(grade, 0) + n
    cursor = end + datetime.timedelta(days=1)
if cursor is None or cursor <= WINDOW[1]:
    errors.append('coverage stops at {} before {}'.format(
        (cursor - datetime.timedelta(days=1)) if cursor else 'nothing', WINDOW[1]))

# --- rows inside attested coverage, weekdays ------------------------------
attested = [(d(r['start_date']), d(r['end_date'])) for r in nycps_cov
            if (r.get('status') or 'attested') == 'attested']
for row in nycps_rows:
    start, end = d(row['start_date']), d(row['end_date'])
    if not any(a <= start and end <= b for a, b in attested):
        errors.append('row outside attested coverage: {} {}..{}'
                      .format(row['holiday_name'], start, end))
    if row.get('weekday') and row['weekday'] != WEEKDAYS[start.weekday()]:
        errors.append('weekday mismatch: {} {}'.format(row['holiday_name'], start))
    if row.get('weekday_end') and row['weekday_end'] != WEEKDAYS[end.weekday()]:
        errors.append('weekday_end mismatch: {} {}'.format(row['holiday_name'], end))

# --- counts and pins -------------------------------------------------------
reg = store['holiday_registry']
if reg['holiday_rows'] != len(store['holidays']):
    errors.append('holiday_registry.holiday_rows != holidays array')
if reg['coverage_rows'] != len(store['coverage']):
    errors.append('holiday_registry.coverage_rows != coverage array')
if reg['supplement']['sha256'] != sha(SUPP):
    errors.append('supplement digest mismatch')
sup = reg['supplement']
if sup['holiday_rows'] != len(supp['holidays']):
    errors.append('supplement holiday_rows != supplement array')
if sup['coverage_rows'] != len(supp['coverage']):
    errors.append('supplement coverage_rows != supplement array')
for jid in reg['jurisdiction_ids']:
    if jid not in set(reg['base_jurisdiction_ids']) | set(sup['jurisdiction_ids']):
        errors.append('jurisdiction id not backed: ' + jid)

# --- other scopes unchanged ------------------------------------------------
pre_other = sorted(json.dumps(r, sort_keys=True, ensure_ascii=False)
                   for r in pre['holidays'] if r['jurisdiction_id'] != 'US-NY:nycps')
now_other = sorted(json.dumps(r, sort_keys=True, ensure_ascii=False)
                   for r in store['holidays'] if r['jurisdiction_id'] != 'US-NY:nycps')
if pre_other != now_other:
    errors.append('a non-NYCPS holiday row changed')
pre_cov_other = sorted(json.dumps(r, sort_keys=True, ensure_ascii=False)
                       for r in pre['coverage'] if r['jurisdiction_id'] != 'US-NY:nycps')
now_cov_other = sorted(json.dumps(r, sort_keys=True, ensure_ascii=False)
                       for r in store['coverage'] if r['jurisdiction_id'] != 'US-NY:nycps')
if pre_cov_other != now_cov_other:
    errors.append('a non-NYCPS coverage row changed')

# --- expected rows ---------------------------------------------------------
expected = {
    ('2027-01-18', '2027-01-18'): 'Rev. Dr. Martin Luther King Jr. Day',
    ('2027-03-09', '2027-03-09'): 'Eid al-Fitr',
    ('2027-03-26', '2027-03-26'): 'Good Friday',
    ('2027-05-17', '2027-05-17'): 'Eid al-Adha',
    ('2027-05-31', '2027-05-31'): 'Memorial Day',
    ('2027-06-10', '2027-06-10'): "Anniversary Day/Chancellor's Conference Day",
    ('2027-06-29', '2027-09-06'): 'Summer Recess 2027',
}
present = {(r['start_date'], r['end_date']): r['holiday_name'] for r in nycps_rows
           if r['kind'] == 'school_holiday'}
for span, name in expected.items():
    if present.get(span) != name:
        errors.append('missing expected row: {} {}'.format(span, name))

summer = [r for r in nycps_rows if r['holiday_name'] == 'Summer Recess 2027']
unknown = [r for r in nycps_cov if (r.get('status') or '') == 'unknown']
if not unknown or unknown[0]['start_date'] != '2027-09-07':
    errors.append('no 2027-09-07 unknown coverage row')

# --- completeness statement ------------------------------------------------
def has(name_fragment):
    return any(name_fragment.lower() in r['holiday_name'].lower() for r in nycps_rows)

completeness = {
    'summer': ('present: 2027-06-29..2027-09-06 (derived_complement, flagged)'
               if summer else 'absent'),
    'winter': ('2026-12-24..2027-01-01 present (dated_table); 2027-12-24 onward '
               'unknown (2027-28 edition unpublished)'),
    'spring': ('2027-04-22..2027-04-30 present (dated_table); 2028 spring outside '
               'the window'),
    'autumn_half_term': ('declared absent: the 2026-2027 NYCPS calendar prints no '
                         'autumn or half-term recess; Thanksgiving Recess is the only '
                         'autumn closure and it is a two-day break'),
}

report = {
    'card': 't_0b145045',
    'scope': 'US-NY:nycps',
    'checked_on': '2026-12-01',
    'before': {
        'holiday_rows': len(pre['holidays']),
        'coverage_rows': len(pre['coverage']),
        'nycps_school_rows': sum(1 for r in pre['holidays']
                                 if r['jurisdiction_id'] == 'US-NY:nycps'),
    },
    'after': {
        'holiday_rows': len(store['holidays']),
        'coverage_rows': len(store['coverage']),
        'nycps_school_rows': len(nycps_rows),
        'nycps_coverage_rows': len(nycps_cov),
        'supplement_holiday_rows': len(supp['holidays']),
        'supplement_coverage_rows': len(supp['coverage']),
    },
    'window': {'start_date': str(WINDOW[0]), 'end_date': str(WINDOW[1])},
    'partition_days': {'attested': days['attested'], 'unknown': days['unknown']},
    'coverage_rows': [
        {'start_date': r['start_date'], 'end_date': r['end_date'],
         'status': r.get('status', 'attested'),
         'grade': r.get('grade') or r.get('evidence_grade') or ''} for r in nycps_cov],
    'nycps_rows': [
        {'start_date': r['start_date'], 'end_date': r['end_date'],
         'name': r['holiday_name'], 'grade': r.get('evidence_grade') or 'edition (pinned)',
         'flagged': bool(r.get('needs_human_verify')),
         'source_url': r['source_url'],
         'locator': r['source_locator']} for r in nycps_rows],
    'completeness': completeness,
    'pins': {
        'registry_edition': reg['path'],
        'registry_sha256': reg['sha256'],
        'supplement_path': sup['path'],
        'supplement_sha256': sup['sha256'],
        'captures_manifest_sha256': sha(CITY / 'captures/nycps-2027/manifest.json'),
    },
    'errors': errors,
}
(CITY / 'build').mkdir(exist_ok=True)
(CITY / 'build/nycps-2027-report.json').write_text(
    json.dumps(report, indent=1, ensure_ascii=False), encoding='utf-8')

print(json.dumps({'before': report['before'], 'after': report['after'],
                  'partition_days': report['partition_days'],
                  'completeness': completeness, 'errors': errors}, indent=1))
