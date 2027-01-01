import re, os, json
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')

# discovery capture: find the 2,000 seating quote + venue hire content
for rel in ['captures/discovery/dubai-opera.html']:
    if not os.path.exists(rel):
        print('MISSING', rel); continue
    data = open(rel, encoding='utf-8', errors='replace').read()
    text = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    print('==', rel, len(data), 'bytes')
    for pat in [r'seating capacity[^.]{0,100}', r'2,?000[^.]{0,80}', r'Auditorium[^.]{0,120}', r'hire[^.]{0,100}', r'AED[^.]{0,60}']:
        ms = re.findall(pat, text, re.I)
        print(' ', pat, '->', ms[:5])

# venue-hire page FAQPage JSON-LD full text
data = open('captures/venues/dubai-opera/venue-hire.html', encoding='utf-8', errors='replace').read()
for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', data, re.S):
    try:
        obj = json.loads(m.group(1))
    except Exception:
        continue
    if obj.get('@type') == 'FAQPage':
        print('\n== FAQPage Q&A ==')
        for q in obj.get('mainEntity', [])[:20]:
            print(' Q:', q.get('name', '')[:110])
            a = q.get('acceptedAnswer', {}).get('text', '')
            print('   A:', ' '.join(a.split())[:220])
    if obj.get('@type') == 'PerformingArtsTheater':
        print('\n== PerformingArtsTheater ==')
        print(json.dumps(obj, indent=1)[:1500])