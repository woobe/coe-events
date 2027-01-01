import re
data = open('/home/joe/repo_dev/coe-events/research/dubai/2027/captures/discovery/dubai-metro-wikipedia.html', encoding='utf-8', errors='replace').read()
data = re.sub(r'<[^>]+>', ' ', data)
data = re.sub(r'\s+', ' ', data)
for m in re.finditer(r'Onpassive', data):
    s = max(0, m.start()-350)
    print('...', data[s:m.end()+350], '...\n---')