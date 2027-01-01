import json
d = json.load(open('research/dubai/2027/candidates.json'))
for i, c in enumerate(d['candidates']):
    print(f"{i:02d} | {c['name']} | {c.get('district')} | {c.get('status')} | cap={c.get('capacity_published')} | {c.get('source_url')}")
print('--- dispositions ---')
for x in d['dispositions']:
    print(f"* {x['subject']}: {x['disposition'][:100]}")
print('--- sweep_notes ---')
for n in d['sweep_notes']:
    print('-', str(n)[:150])