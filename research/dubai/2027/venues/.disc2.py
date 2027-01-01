import re, os
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')

# Soulful: JSON-LD / address / capacity details
data = open('captures/venues/soulful-industrial-warehouse/storefront-listing.html', encoding='utf-8', errors='replace').read()
for m in re.finditer(r'application/ld\+json[^>]*>(.*?)</script>', data, re.S):
    frag = m.group(1)[:600]
    print('LD-JSON:', ' '.join(frag.split())[:500])
    print('---')
for pat in [r'Quoz[^"<]{0,40}3', r'الصناعية[^"<]{0,30}', r'"address"[^}]{0,120}', r'3,?500 sq', r'305 m', r'capacity[^<]{0,60}']:
    ms = re.findall(pat, data, re.I)
    print(pat, '->', ms[:6])

print()
# Warehouse Four homepage: contact + any address
d2 = open('captures/venues/warehouse-four/home.html', encoding='utf-8', errors='replace').read()
for pat in [r'[\w.+-]+@[\w.-]+', r'\+971[\d\s]{8,14}', r'Al Manara[^<]{0,60}', r'Exit 42[^<]{0,40}']:
    print('WF4', pat, '->', sorted(set(re.findall(pat, d2)))[:6])