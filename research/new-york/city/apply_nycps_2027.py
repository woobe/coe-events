#!/usr/bin/env python3
"""Add the missing NYCPS 2027 school breaks to the New York city store.

Data-only card t_0b145045. Reads the pinned registry edition and the captured
NYCPS pages, rebuilds the US-NY:nycps holiday and coverage rows, appends them
to the city's hash-pinned holiday supplement, and keeps the store's registry
counts, supplement digest and coverage partition in step.

Idempotent: every US-NY:nycps holiday/coverage row is rebuilt from the pinned
edition plus this script's row set, so a re-run writes the same bytes.
"""
import datetime
import hashlib
import json
from pathlib import Path

CITY = Path('/home/joe/repo_dev/coe-events/research/new-york/city')
STORE = CITY / 'city.json'
SUPP = CITY / 'holiday-supplement.json'
EDITION_REL = 'references/editions/school_holidays-b27c1aec.json'
SKILL_CANDIDATES = [Path.home() / '.hermes/skills/plan-event',
                    Path.home() / 'repo_dev/hermes-skills/plan-event']
ACCESSED = '2026-12-01'
RUN = 'run-20261201-nyc-nycps'
CAL_URL = 'https://www.schools.nyc.gov/calendar/2026-2027-school-year-calendar'
CAL_2728_URL = 'https://www.schools.nyc.gov/calendar/2027-2028-school-year-calendar'
INDEX_URL = 'https://www.schools.nyc.gov/calendar'
POLICY_URL = ('https://www.schools.nyc.gov/calendar/'
              'how-we-create-the-new-york-city-public-schools-calendar')
CAL_TITLE = 'NYC Public Schools \u2014 2026-2027 School Year Calendar'
CAP = 'captures/nycps-2027/nycps-calendar-2026-2027.txt'
CAP_404 = 'captures/nycps-2027/nycps-calendar-2027-2028.txt'
CAP_INDEX = 'captures/nycps-2027/nycps-calendar-index.txt'
CAP_POLICY = 'captures/nycps-2027/nycps-how-we-create-calendar.txt'
WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def weekday(datestr):
    y, m, d = (int(x) for x in datestr.split('-'))
    return WEEKDAYS[datetime.date(y, m, d).weekday()]


def find_edition():
    for root in SKILL_CANDIDATES:
        candidate = root / EDITION_REL
        if candidate.is_file():
            return candidate
    raise SystemExit('pinned edition not found: ' + EDITION_REL)


edition_path = find_edition()
store = json.loads(STORE.read_text(encoding='utf-8'))
supp = json.loads(SUPP.read_text(encoding='utf-8'))
edition = json.loads(edition_path.read_text(encoding='utf-8'))
edition_digest = sha(edition_path)
pinned = store['holiday_registry']
if pinned['sha256'] != edition_digest:
    raise SystemExit('pinned edition digest does not match the store pin')

before_holidays = len(store['holidays'])
before_coverage = len(store['coverage'])
before_school = sum(1 for r in store['holidays'] if r['jurisdiction_id'] == 'US-NY:nycps')

cal_text = (CITY / CAP).read_text(encoding='utf-8').splitlines()
cal_line = next(i for i, line in enumerate(cal_text, 1)
                if 'September 10 Thursday First day of school' in line)
policy_text = (CITY / CAP_POLICY).read_text(encoding='utf-8').splitlines()
policy_line = next(i for i, line in enumerate(policy_text, 1)
                   if 'Start after Labor Day in September' in line)


def check_quote(fragment, path, line_no=None):
    lines = (CITY / path).read_text(encoding='utf-8').splitlines()
    if line_no is not None:
        if fragment not in lines[line_no - 1]:
            raise SystemExit('quote not on cited line {}: {!r}'.format(line_no, fragment))
        return line_no
    hits = [i for i, line in enumerate(lines, 1) if fragment in line]
    if len(hits) != 1:
        raise SystemExit('quote must appear on exactly one line, found {}: {!r}'
                         .format(hits, fragment))
    return hits[0]


def school_row(name, start, end, quote, observed, extra=None):
    line_no = check_quote(quote, CAP)
    row = {
        'accessed_on': ACCESSED,
        'authority': 'NYC Public Schools (NYCPS)',
        'capture': CAP,
        'capture_sha256': sha(CITY / CAP),
        'end_date': end,
        'evidence': {'observed_facts': observed},
        'evidence_grade': 'dated_table',
        'grade': 'dated_table',
        'holiday_name': name,
        'jurisdiction_id': 'US-NY:nycps',
        'kind': 'school_holiday',
        'needs_human_verify': False,
        'source_capture': 'nycps-2027/nycps-calendar-2026-2027.txt',
        'source_edition': '2026-2027 School Year Calendar (NYCPS), read 2026-12-01',
        'source_locator': ('2026-2027 School Year Calendar table \u2014 '
                           'captures/nycps-2027/nycps-calendar-2026-2027.txt line {}: '
                           "'{}'").format(line_no, quote),
        'source_title': CAL_TITLE,
        'source_url': CAL_URL,
        'start_date': start,
        'verified': True,
        'verification_questions': [],
        'weekday': weekday(start),
        'weekday_source': 'computed in code from start_date (2026-12-01)',
    }
    if end != start:
        row['weekday_end'] = weekday(end)
    if extra:
        row.update(extra)
    return row


def refresh_edition_row(row):
    """Re-verify one pinned-edition NYCPS row against the 2026-12-01 capture."""
    quotes = {
        ('Thanksgiving Recess', '2026-11-26'):
            'November 26 \u2013 November 27 Thursday\u2013Friday Thanksgiving Recess, '
            'schools closed',
        ('Winter Recess', '2026-12-24'):
            'December 24 \u2013 January 1 Thursday\u2013Friday Winter Recess, schools '
            'closed',
        ('Midwinter Recess', '2027-02-15'):
            'February 15 \u2013 February 19 Monday\u2013Friday Midwinter Recess, '
            'schools closed',
        ('Spring Recess', '2027-04-22'):
            'April 22 \u2013 April 30 Thursday\u2013Friday Spring Recess, schools '
            'closed',
    }
    key = (row['holiday_name'], row['start_date'])
    quote = quotes.get(key)
    if quote is None:
        raise SystemExit('no re-verification quote for ' + repr(key))
    line_no = check_quote(quote, CAP)
    row.update({
        'accessed_on': ACCESSED,
        'authority': 'NYC Public Schools (NYCPS)',
        'capture': CAP,
        'capture_sha256': sha(CITY / CAP),
        'evidence': {'observed_facts': (
            "Re-read in full on 2026-12-01: the 2026-2027 calendar table prints '{}'. "
            'The printed weekday label matches the computed weekday for {} ({}), and '
            'the row keeps the span exactly as printed.'.format(
                quote, row['start_date'], weekday(row['start_date'])))},
        'evidence_grade': 'dated_table',
        'grade': 'dated_table',
        'source_capture': 'nycps-2027/nycps-calendar-2026-2027.txt',
        'source_edition': '2026-2027 School Year Calendar (NYCPS), read 2026-12-01',
        'source_locator': ('2026-2027 School Year Calendar table \u2014 '
                           'captures/nycps-2027/nycps-calendar-2026-2027.txt line {}: '
                           "'{}'").format(line_no, quote),
        'source_title': CAL_TITLE,
        'source_url': CAL_URL,
        'verified': True,
        'verification_questions': [],
        'weekday': weekday(row['start_date']),
        'weekday_end': weekday(row['end_date']),
        'weekday_source': 'computed in code from start_date (2026-12-01)',
    })
    return row


new_rows = [
    school_row(
        'Rev. Dr. Martin Luther King Jr. Day', '2027-01-18', '2027-01-18',
        'January 18 Monday Rev. Dr. Martin Luther King Jr. Day, schools closed',
        "The official 2026-2027 calendar table prints 'January 18 Monday Rev. Dr. "
        "Martin Luther King Jr. Day, schools closed'. 18 January 2027 is a Monday "
        "(computed), matching the printed weekday; pupils have no school."),
    school_row(
        'Eid al-Fitr', '2027-03-09', '2027-03-09',
        'March 9 Tuesday Eid al-Fitr, schools closed',
        "The official 2026-2027 calendar table prints 'March 9 Tuesday Eid al-Fitr, "
        "schools closed'. 9 March 2027 is a Tuesday (computed), matching the printed "
        "weekday; this is the NYCPS school closure for the observance, not a public-"
        "holiday row."),
    school_row(
        'Good Friday', '2027-03-26', '2027-03-26',
        'March 26 Friday Good Friday, schools closed',
        "The official 2026-2027 calendar table prints 'March 26 Friday Good Friday, "
        "schools closed'. 26 March 2027 is a Friday (computed), matching the printed "
        "weekday; pupils have no school."),
    school_row(
        'Eid al-Adha', '2027-05-17', '2027-05-17',
        'May 17 Monday Eid al-Adha, schools closed',
        "The official 2026-2027 calendar table prints 'May 17 Monday Eid al-Adha, "
        "schools closed'. 17 May 2027 is a Monday (computed), matching the printed "
        "weekday; this is the NYCPS school closure for the observance, not a public-"
        "holiday row."),
    school_row(
        'Memorial Day', '2027-05-31', '2027-05-31',
        'May 31 Monday Memorial Day, schools closed',
        "The official 2026-2027 calendar table prints 'May 31 Monday Memorial Day, "
        "schools closed'. 31 May 2027 is a Monday (computed), matching the printed "
        "weekday; pupils have no school."),
    school_row(
        "Anniversary Day/Chancellor's Conference Day", '2027-06-10', '2027-06-10',
        "June 10 Thursday Anniversary Day/Chancellor's Conference Day for staff "
        "development; students do not attend school",
        "The official 2026-2027 calendar table prints 'June 10 Thursday Anniversary "
        "Day/Chancellor's Conference Day for staff development; students do not attend "
        "school'. 10 June 2027 is a Thursday (computed), matching the printed weekday. "
        "The calendar-creation page states that Chancellor's Conference Days are staff "
        "training days on which students do not attend."),
]

summer_quote = 'June 28 Monday Last day of school for students'
summer_line = check_quote(summer_quote, CAP)
summer_question = (
    "Confirm the first day of the 2027-2028 school year when NYCPS publishes that "
    "calendar: this row ends 6 September 2027, the day before the earliest date the "
    "2027-28 year may start under the printed rule 'Start after Labor Day in "
    "September' (Labor Day 2027 is Monday 6 September).")
new_rows.append({
    'accessed_on': ACCESSED,
    'authority': 'NYC Public Schools (NYCPS)',
    'capture': CAP,
    'capture_sha256': sha(CITY / CAP),
    'end_boundary_source': {
        'accessed_on': ACCESSED,
        'source_edition': 'NYCPS calendar-creation policy page, read 2026-12-01',
        'source_locator': ("Legal and Instructional Time Requirements, The First and "
                           "Last Day of School \u2014 captures/nycps-2027/"
                           "nycps-how-we-create-calendar.txt line {}: 'Start after Labor "
                           "Day in September'").format(policy_line),
        'source_title': 'How We Create the New York City Public Schools Calendar',
        'source_url': POLICY_URL,
    },
    'end_date': '2027-09-06',
    'evidence': {
        'inference': (
            "The end is the rule-derived bound, not a published first day: the 2027-28 "
            "NYCPS calendar is not published (its URL returned HTTP 404 on 2026-12-01), "
            "so the row stops at 6 September 2027 instead of naming the actual first "
            "day of school."),
        'observed_facts': (
            "The 2026-2027 calendar prints 'June 28 Monday Last day of school for "
            "students' and prints no summer recess row. The NYCPS calendar-creation page "
            "states the school year must 'Start after Labor Day in September'; Labor Day "
            "2027 is Monday 6 September 2027 (first Monday in September, computed), so "
            "29 June-6 September 2027 are non-attendance days for pupils and the earliest "
            "possible 2027-28 first day is 7 September 2027."),
    },
    'evidence_grade': 'derived_complement',
    'grade': 'derived_complement',
    'holiday_name': 'Summer Recess 2027',
    'jurisdiction_id': 'US-NY:nycps',
    'kind': 'school_holiday',
    'needs_human_verify': True,
    'source_capture': 'nycps-2027/nycps-calendar-2026-2027.txt',
    'source_edition': ('2026-2027 School Year Calendar (NYCPS) with the NYCPS '
                       'calendar-creation policy, read 2026-12-01'),
    'source_locator': ('2026-2027 School Year Calendar table \u2014 captures/nycps-2027/'
                       'nycps-calendar-2026-2027.txt line {}: \'{}\'; the edition prints '
                       'no summer row').format(summer_line, summer_quote),
    'source_title': CAL_TITLE,
    'source_url': CAL_URL,
    'start_date': '2027-06-29',
    'verified': True,
    'verification_questions': [summer_question],
    'weekday': weekday('2027-06-29'),
    'weekday_end': weekday('2027-09-06'),
    'weekday_source': 'computed in code from start_date (2026-12-01)',
})

# --- coverage partition over US-NY:nycps -----------------------------------
edition_nycps_coverage = [r for r in edition['coverage']
                          if r['jurisdiction_id'] == 'US-NY:nycps']
if len(edition_nycps_coverage) != 2:
    raise SystemExit('expected two NYCPS coverage rows in the pinned edition')
base_a, base_b = edition_nycps_coverage

base_a = dict(base_a)
base_a.update({
    'accessed_on': ACCESSED,
    'capture': CAP,
    'capture_sha256': sha(CITY / CAP),
    'evidence': {'observed_facts': (
        'Re-read in full on 2026-12-01 against the captured 2026-2027 calendar: every '
        'printed row from 2026-09-28 to 2027-01-03 was checked. Thanksgiving Recess '
        '(26-27 November 2026) and Winter Recess (24 December 2026-1 January 2027) are '
        'the multi-day closures and are recorded as school rows. The only other pupil '
        'closures printed in the span are the single-day 2026 observances 12 October '
        "(Italian Heritage/Indigenous Peoples' Day) and 11 November (Veterans Day); "
        'they fall before the 2027 projection window and are not stored as school rows '
        'here. 3 November is printed as a remote-instruction day, not a closure. No '
        'day in the span is left unaccounted for.')},
    'evidence_grade': 'dated_table',
    'grade': 'dated_table',
    'status': 'attested',
    'verified': True,
})
base_a['source_locator'] = ('2026-2027 School Year Calendar, full month-by-month '
                            'listing from September 2026 through January 2027 \u2014 '
                            'captures/nycps-2027/nycps-calendar-2026-2027.txt')

base_b = dict(base_b)
base_b.update({
    'accessed_on': ACCESSED,
    'capture': CAP,
    'capture_sha256': sha(CITY / CAP),
    'evidence': {'observed_facts': (
        'Re-read in full on 2026-12-01 against the captured 2026-2027 calendar: every '
        "printed row from 2027-01-04 to 'June 28 Monday Last day of school for students' "
        'was checked. The multi-day closures are Midwinter Recess (15-19 February) and '
        'Spring Recess (22-30 April); every single-day pupil closure printed in the span '
        'is recorded as its own school row: 18 January, 9 March, 26 March, 17 May, '
        '31 May and 10 June. Documented exclusions: 1 February Professional Development '
        'Day (only high schools and 6-12 schools are out; all other pupils attend), '
        '8 June Clerical Day (only 3-K to grade 8, K-12 and standalone D75 are out; high '
        'schools attend), the 26-29 January and 15-25 June Regents administrations '
        '(school days with modified high-school schedules), and every parent-teacher '
        'conference half-day (early dismissal, not closure). No day in the span is left '
        'unaccounted for.')},
    'evidence_grade': 'dated_table',
    'grade': 'dated_table',
    'status': 'attested',
    'verified': True,
})
base_b['source_locator'] = ('Calendar table, complete January 2027 through June 2027 '
                            "listing, ending 'June 28 Monday Last day of school for "
                            "students' \u2014 captures/nycps-2027/"
                            'nycps-calendar-2026-2027.txt lines 1255-1256')

summer_cov = {
    'accessed_on': ACCESSED,
    'capture': CAP,
    'capture_sha256': sha(CITY / CAP),
    'end_date': '2027-09-06',
    'evidence': {'observed_facts': (
        "The 2026-2027 edition ends at the printed 'June 28 Monday Last day of school "
        "for students' and prints no summer recess row. The calendar-creation page "
        '(captured 2026-12-01) states the school year must \'Start after Labor Day in '
        'September\'; Labor Day 2027 is Monday 6 September 2027 (first Monday in '
        'September, computed), so 29 June-6 September 2027 are non-attendance days for '
        'pupils and the first possible 2027-28 first day is 7 September 2027. The span '
        'is the complement of a printed bound and a printed rule, never a printed summer '
        'table; the 2027-28 first day is not published, so 7 September onward is the '
        'unknown row, not this one.')},
    'evidence_grade': 'derived_complement',
    'grade': 'derived_complement',
    'jurisdiction_id': 'US-NY:nycps',
    'kind': 'school_holiday_coverage',
    'needs_human_verify': True,
    'source_capture': 'nycps-2027/nycps-calendar-2026-2027.txt',
    'source_edition': ('2026-2027 School Year Calendar (NYCPS) with the NYCPS '
                       'calendar-creation policy, read 2026-12-01'),
    'source_locator': ('2026-2027 School Year Calendar table line 1255; NYCPS '
                       'calendar-creation page \u2014 captures/nycps-2027/'
                       'nycps-how-we-create-calendar.txt line {}').format(policy_line),
    'source_title': CAL_TITLE,
    'source_url': CAL_URL,
    'start_date': '2027-06-29',
    'status': 'attested',
    'verification_questions': [summer_question],
    'verified': True,
}

not_found_line = check_quote('404 Error Page Not Found', CAP_404)
index_line = check_quote('Visit the 2026-27 School Year Calendar', CAP_INDEX)
unknown_cov = {
    'accessed_on': ACCESSED,
    'audit': {
        'last_checked': ACCESSED,
        'owner': 'New York school-breaks card t_0b145045',
        'searched': [CAL_2728_URL, INDEX_URL, POLICY_URL],
    },
    'capture': CAP_404,
    'capture_sha256': sha(CITY / CAP_404),
    'end_date': '2028-01-07',
    'evidence_grade': 'unpublished',
    'jurisdiction_id': 'US-NY:nycps',
    'kind': 'school_holiday_coverage',
    'needs_human_verify': False,
    'reason': (
        'The 2027-2028 NYCPS edition is not published: the calendar URL returned HTTP '
        '404 on 2026-12-01 (captured) and the calendar index page (captured the same '
        'day) offers only the 2026-27 edition. No 2027-28 first day, winter recess, '
        'midwinter recess or spring recess is attested, so 7 September 2027-7 January '
        '2028 stays an audited unknown rather than an inferred pattern.'),
    'reason_code': 'unpublished',
    'recheck_trigger': 'NYCPS publishes the 2027-2028 School Year Calendar.',
    'source_capture': 'nycps-2027/nycps-calendar-2027-2028.txt',
    'source_edition': '2027-2028 School Year Calendar (NYCPS), checked 2026-12-01 (not published)',
    'source_locator': ("HTTP 404 'Page Not Found' at the 2027-28 calendar URL "
                       '(captures/nycps-2027/nycps-calendar-2027-2028.txt line {}); '
                       'the calendar index lists only the 2026-27 calendar '
                       '(captures/nycps-2027/nycps-calendar-index.txt line {})')
                      .format(not_found_line, index_line),
    'source_title': '2027-2028 School Year Calendar (NYCPS) \u2014 HTTP 404',
    'source_url': CAL_2728_URL,
    'start_date': '2027-09-07',
    'status': 'unknown',
    'verification_questions': [],
}
new_coverage = [base_a, base_b, summer_cov, unknown_cov]

# --- merge into the store ---------------------------------------------------
edition_nycps_rows = [r for r in edition['holidays'] if r['jurisdiction_id'] == 'US-NY:nycps']
if len(edition_nycps_rows) != 4:
    raise SystemExit('expected four NYCPS rows in the pinned edition')
edition_nycps_rows = [refresh_edition_row(dict(r)) for r in edition_nycps_rows]
nycps_rows = []
for row in edition_nycps_rows + new_rows:
    key = (row['jurisdiction_id'], row['kind'], row['start_date'], row['end_date'],
           row['holiday_name'])
    if any((r['jurisdiction_id'], r['kind'], r['start_date'], r['end_date'],
            r['holiday_name']) == key for r in nycps_rows):
        continue
    nycps_rows.append(row)
nycps_rows.sort(key=lambda r: (r['start_date'], r['kind'], r['holiday_name']))

store['holidays'] = [r for r in store['holidays']
                     if r['jurisdiction_id'] != 'US-NY:nycps'] + nycps_rows
store['holidays'].sort(key=lambda r: (r['start_date'], r['jurisdiction_id'],
                                      r['kind'], r.get('holiday_name') or ''))
store['coverage'] = [r for r in store['coverage']
                     if r['jurisdiction_id'] != 'US-NY:nycps'] + new_coverage
store['coverage'].sort(key=lambda r: (r['jurisdiction_id'], r['kind'], r['start_date']))

# --- supplement: keep the two public scopes, rebuild the NYCPS rows ---------
supp_public_rows = [r for r in supp['holidays'] if r['jurisdiction_id'] != 'US-NY:nycps']
supp_public_cov = [r for r in supp['coverage'] if r['jurisdiction_id'] != 'US-NY:nycps']
supp['base_registry'] = {
    'note': ('The pinned registry carries the comparison layers and the four NYCPS '
             '2026-27 rows; this supplement adds the re-read New York State and New '
             'York City public scopes and the seven NYCPS 2027 school rows missing '
             'from the edition, without altering the shared edition.'),
    'path': EDITION_REL,
    'sha256': edition_digest,
}
supp['checked_on'] = ACCESSED
supp['city_slug'] = store['city_slug']
supp['coverage'] = supp_public_cov + new_coverage
supp['coverage'].sort(key=lambda r: (r['jurisdiction_id'], r['kind'], r['start_date']))
supp['holidays'] = supp_public_rows + new_rows
supp['holidays'].sort(key=lambda r: (r['start_date'], r['jurisdiction_id'], r['kind'],
                                     r.get('holiday_name') or ''))
supp['jurisdiction_ids'] = sorted({r['jurisdiction_id'] for r in supp['holidays']}
                                  | {r['jurisdiction_id'] for r in supp['coverage']})
supp['note'] = (
    'New York State and New York City public scopes (re-read 2026-11-26) plus the seven '
    'US-NY:nycps school rows missing from the pinned edition, rebuilt from the official '
    '2026-2027 School Year Calendar and the NYCPS calendar-creation page on 2026-12-01: '
    'every 2027 single-day pupil closure, the Chancellor\'s Conference Day, and the '
    'summer recess. The 2027-2028 edition is unpublished (HTTP 404, captured), so '
    '7 September 2027 onward is an audited unknown.')
supp['run_id'] = RUN
SUPP.write_text(json.dumps(supp, indent=1, ensure_ascii=False), encoding='utf-8')

# --- registry counts and supplement pin -------------------------------------
reg = store['holiday_registry']
reg['holiday_rows'] = len(store['holidays'])
reg['coverage_rows'] = len(store['coverage'])
reg['projection_year'] = 2027
reg['supplement'] = {
    'coverage_rows': len(supp['coverage']),
    'holiday_rows': len(supp['holidays']),
    'jurisdiction_ids': supp['jurisdiction_ids'],
    'note': supp['note'],
    'path': 'holiday-supplement.json',
    'sha256': sha(SUPP),
}

STORE.write_text(json.dumps(store, indent=1, ensure_ascii=False), encoding='utf-8')

after_school = sum(1 for r in store['holidays'] if r['jurisdiction_id'] == 'US-NY:nycps')
print('holiday rows', before_holidays, '->', len(store['holidays']))
print('coverage rows', before_coverage, '->', len(store['coverage']))
print('nycps school rows', before_school, '->', after_school)
print('supplement rows', len(supp['holidays']), 'coverage', len(supp['coverage']),
      'digest', reg['supplement']['sha256'][:12])
for r in nycps_rows:
    print(' ', r['start_date'], r['end_date'], r.get('evidence_grade', 'edition'),
          r['holiday_name'])
