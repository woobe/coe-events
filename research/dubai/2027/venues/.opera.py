import re, os, json
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')

data = open('captures/venues/dubai-opera/venue-hire.html', encoding='utf-8', errors='replace').read()
print('== AED contexts ==')
for m in list(re.finditer(r'AED', data))[:10]:
    s = max(0, m.start()-130)
    frag = ' '.join(re.sub(r'<[^>]+>', ' ', data[s:m.end()+130]).split())
    print(' ...', frag[:260])
print()
print('== JSON-LD blocks (types + key fields) ==')
for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', data, re.S):
    try:
        obj = json.loads(m.group(1))
    except Exception:
        continue
    def brief(o, depth=0):
        if depth > 1: return ''
        if isinstance(o, dict):
            return '{' + ', '.join(f'{k}' for k in list(o.keys())[:12]) + '}'
        return type(o).__name__
    print(' -', obj.get('@type'), '|', str(obj.get('name', ''))[:60])
print()
# capacity / room terms
text = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
text = html_unesc = re.sub(r'<[^>]+>', ' ', text)
text = re.sub(r'\s+', ' ', text)
for pat in [r'seating capacity[^.]{0,80}', r'Auditorium[^.]{0,100}', r'studio[^.]{0,80}', r'2,?000[^.]{0,60}']:
    ms = re.findall(pat, text, re.I)
    print(pat, '->', ms[:4])