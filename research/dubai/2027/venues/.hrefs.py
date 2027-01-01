import re, sys
data = open('/home/joe/repo_dev/coe-events/research/dubai/2027/captures/venues/alserkal-avenue/venues-page.html', encoding='utf-8', errors='replace').read()
hrefs = sorted(set(re.findall(r'href="([^"]+)"', data)))
for h in hrefs:
    if any(k in h.lower() for k in ('venue', 'contact', 'visit', 'hour', 'get', 'space', 'events')):
        print(h)