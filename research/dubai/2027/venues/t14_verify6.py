"""T14: (a) Chicago raw key order, (b) full candidate entry structure, (c) eligibility-term grep over the 8 existing venues' captures."""
import json, glob, os, re, subprocess

ROOT = '/home/joe/repo_dev/coe-events'

# (a) Chicago raw key order (first record)
chi = sorted(glob.glob(f'{ROOT}/research/chicago/2027/venues/*.json'))[0]
raw = open(chi).read()
order = re.findall(r'^  "([a-z_]+)":', raw, re.M)
print("CHICAGO key order (first 20):", order[:20])
i = order.index('eligibility_and_outside_hire') if 'eligibility_and_outside_hire' in order else -1
print("eligibility position:", i, "neighbors:", order[max(0,i-2):i+3] if i >= 0 else None)

# (b) full candidate entry [8] (Dubai Opera) and [16]/[23] (district-unknown)
cand = json.load(open(f'{ROOT}/research/dubai/2027/candidates.json'))
for idx in [8, 16, 23]:
    print(f"\n=== CANDIDATE [{idx}] ===")
    print(json.dumps(cand['candidates'][idx], indent=1)[:1600])

# (c) eligibility grep over existing 8 venue capture dirs
TERMS = r'member|eligib|outside cater|external cater|own catering|bring your own|byob|hire of|rental polic'
dub_ven = f'{ROOT}/research/dubai/2027/captures/venues'
slugs = ['alserkal-avenue', 'the-fridge-warehouse', 'the-junction-dubai', 'slate-goshi-city',
         'warehouse-four', 'wh6', 'soulful-industrial-warehouse', 'eventspace-warehouse']
for s in slugs:
    d = os.path.join(dub_ven, s)
    hits = []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.html'):
            continue
        txt = open(os.path.join(d, fn), encoding='utf-8', errors='replace').read()
        txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', txt, flags=re.S | re.I)
        plain = re.sub(r'<[^>]+>', ' ', txt)
        plain = ' '.join(plain.split())
        for m in re.finditer(TERMS, plain, re.I):
            frag = plain[max(0, m.start()-80):m.end()+80]
            hits.append(f"{fn}: ...{frag}...")
    print(f"\n{s}: {len(hits)} eligibility-term hits")
    for h in hits[:6]:
        print("   ", h[:220])