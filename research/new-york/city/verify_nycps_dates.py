"""Verify the printed NYCPS calendar dates against computed weekdays and the
Labor Day bound, and print the evidence lines used in the store rows."""
import datetime
import re

WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
rows = [
    ('September 10', 'Thursday'), ('September 21', 'Monday'),
    ('October 12', 'Monday'), ('November 3', 'Tuesday'), ('November 11', 'Wednesday'),
    ('November 26', 'Thursday'), ('November 27', 'Friday'),
    ('December 24', 'Thursday'), ('January 1', 'Friday'),
    ('January 18', 'Monday'), ('January 26', 'Tuesday'), ('January 29', 'Friday'),
    ('February 1', 'Monday'), ('February 15', 'Monday'), ('February 19', 'Friday'),
    ('March 9', 'Tuesday'), ('March 26', 'Friday'),
    ('April 22', 'Thursday'), ('April 30', 'Friday'),
    ('May 17', 'Monday'), ('May 31', 'Monday'),
    ('June 8', 'Tuesday'), ('June 10', 'Thursday'), ('June 28', 'Monday'),
]
for text, printed in rows:
    month, day = text.split()
    month = datetime.datetime.strptime(month[:3], '%b').month
    year = 2026 if month >= 9 else 2027
    d = datetime.date(year, month, int(day))
    ok = WEEKDAYS[d.weekday()] == printed
    print(f'{d} {WEEKDAYS[d.weekday()]:9} printed={printed:9} {"OK" if ok else "MISMATCH"}')

# Labor Day 2027: first Monday in September
d = datetime.date(2027, 9, 1)
while d.weekday() != 0:
    d += datetime.timedelta(days=1)
print('Labor Day 2027:', d, WEEKDAYS[d.weekday()])
print('summer row:', datetime.date(2027, 6, 29), 'to', d, '=',
      (d - datetime.date(2027, 6, 29)).days + 1, 'days')
print('earliest 2027-28 first day under "start after Labor Day":',
      d + datetime.timedelta(days=1), WEEKDAYS[(d + datetime.timedelta(days=1)).weekday()])
