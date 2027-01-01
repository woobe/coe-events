import sys, json, os
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14photos import extract
import glob
for rel in sorted(glob.glob('../captures/venues/alserkal-avenue/venue-*.html')):
    rel = os.path.relpath(rel, '../captures/venues')
    res = extract(rel)
    print(f'== {rel}: {len(res)} photo candidates')
    for e in res[:6]:
        print('   ', e['file'][:60], '|', e['view_kind'][:50], '|', e['url'][:80])