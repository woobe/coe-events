import re, os, json
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')
data = open('captures/venues/soulful-industrial-warehouse/storefront-listing.html', encoding='utf-8', errors='replace').read()

# full LocalBusiness JSON-LD
for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', data, re.S):
    frag = ' '.join(m.group(1).split())
    if 'LocalBusiness' in frag:
        try:
            obj = json.loads(m.group(1))
            print('LOCALBUSINESS JSON-LD:')
            print(json.dumps(obj, indent=1)[:2200])
        except Exception as e:
            print('LD parse fail:', e, frag[:400])
        break

# context around 'Quoz 3' and the 305 m² card
for pat in ['Quoz 3', '305 m']:
    for m in re.finditer(re.escape(pat), data):
        s = max(0, m.start()-250)
        frag = ' '.join(re.sub(r'<[^>]+>', ' ', data[s:m.end()+150]).split())
        print(f'\n[{pat}] ...{frag[:380]}')

# WF4 homepage: contact form / booking text
d2 = open('captures/venues/warehouse-four/home.html', encoding='utf-8', errors='replace').read()
d2 = re.sub(r'<(script|style)\b.*?</\1>', ' ', d2, flags=re.S | re.I)
text = re.sub(r'<[^>]+>', '\n', d2)
lines = [' '.join(l.split()) for l in text.splitlines()]
lines = [l for l in lines if 15 < len(l) < 200]
seen, out = set(), []
for l in lines:
    if l not in seen: seen.add(l); out.append(l)
print('\nWF4 booking/contact lines:')
for l in out:
    if re.search(r'contact|book|enquir|inquir|form|call|email|phone|address|visit|quote', l, re.I):
        print(' ', l[:180])