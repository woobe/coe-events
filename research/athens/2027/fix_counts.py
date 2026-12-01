import json
from pathlib import Path
BASE = Path(__file__).resolve().parent
# evidence summary
p = BASE / 'evidence_summary.md'
t = p.read_text()
t = t.replace('**23 venue records from 12 operator organisations**', '**23 venue records from 11 operator organisations**')
p.write_text(t)
# city_input
cp = BASE / 'city_input.json'
d = json.loads(cp.read_text())
for i, q in enumerate(d['open_questions']):
    d['open_questions'][i] = q.replace('23 rooms from 12 operators', '23 rooms from 11 operators')
cp.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print('ok', '12 operator' in p.read_text(), '12 operators' in cp.read_text())
