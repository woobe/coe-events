import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'communities.raw.json'
C = json.loads(p.read_text())
for c in C:
    c['focus_tags'] = [t for t in c['focus_tags'] if t != 'crypto'] or ['web3']
    if c['group_name'] in ('Athens Python Meetup', 'GDG Athens'):
        c['activity_status'] = 'intermittent'
        c['verification_questions'].insert(0,
            'Confirm that the event dated just after the research access date is confirmed and recurring; the schema scores activity only from dates on or before accessed_on (2026-12-01).')
        c['uncertainty_notes'] += (' The captured in-person event is dated after the research access date, '
            'so the group is graded intermittent rather than active even though a dated event exists.')
p.write_text(json.dumps(C, ensure_ascii=False, indent=1))
print('patched', len(C))
