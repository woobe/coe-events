"""T14: Sofitel geo alternatives + raw ballroom sentence."""
import json, os, re, html

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = json.load(open(f'{ROOT}/captures/geo/sofitel-dubai-downtown-nominatim.json'))
print("Sofitel nominatim alternatives:")
for d in data:
    print(f"  {d.get('lat')},{d.get('lon')} | {d.get('name')} | {d.get('display_name','')[:110]} | type={d.get('type')}")

# raw ballroom sentence
raw = open(f'{ROOT}/captures/venues/sofitel-dubai-downtown/ballroom.html', encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', raw, flags=re.S | re.I)
plain = html.unescape(re.sub(r'<[^>]+>', ' ', txt))
plain = ' '.join(plain.split())
i = plain.lower().find('no better venue')
print("\nBallroom sentence:", plain[max(0, i-200):i+500] if i >= 0 else "NOT FOUND")
j = plain.lower().find('diamond ballroom')
print("\nFirst 'Diamond Ballroom' context:", plain[max(0, j-100):j+400])