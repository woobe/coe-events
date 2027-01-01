import json
d = json.load(open('/home/joe/repo_dev/coe-events/research/dubai/2027/venues/.photos_cache.json'))
print('ALSERKAL venue-specific heroes:')
for k, v in d['alserkal'].items():
    if v: print(' ', k, v.get('http_status'), v['url'][:105])
print('FRIDGE count:', len(d['fridge']))
for e in d['fridge']:
    print(' ', e.get('http_status'), e['file'][:64], '|', e['url'][:75])