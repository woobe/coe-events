import sys, os, json, subprocess
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14photos import extract
UA = 'coe-events-research/1.0 (venue deep-dive research)'

# Alserkal: venue-specific first image per space page + HEAD check
alserkal = {}
for page in ['venue-warehouse-46', 'venue-a1-space', 'venue-jossa-space', 'venue-the-yard', 'venue-concrete']:
    res = extract(f'alserkal-avenue/{page}.html')
    space = page.replace('venue-', '')
    alserkal[space] = res[0] if res else None
for space, e in alserkal.items():
    if e:
        r = subprocess.run(['curl', '-sS', '-I', '-A', UA, '--max-time', '20', '-o', '/dev/null', '-w', '%{http_code}', e['url']], capture_output=True, text=True)
        e['http_status'] = r.stdout.strip()[-3:] or 'FAIL'
        print(space, e['http_status'], e['file'][:70])
        print('   URL:', e['url'])

print('=== FRIDGE ===')
res = extract('the-fridge-warehouse/fridge-me-warehouse.html')
for e in res:
    r = subprocess.run(['curl', '-sS', '-I', '-A', UA, '--max-time', '20', '-o', '/dev/null', '-w', '%{http_code}', e['url']], capture_output=True, text=True)
    e['http_status'] = r.stdout.strip()[-3:] or 'FAIL'
    print(e['http_status'], e['file'][:70], '|', e['alt'][:50])
    print('   URL:', e['url'][:110])
json.dump({'alserkal': alserkal, 'fridge': res}, open('.photos_cache.json', 'w'), indent=1)
print('saved .photos_cache.json')