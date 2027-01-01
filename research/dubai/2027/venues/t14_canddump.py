"""T14: dump candidate entries 12-23 (compact) to a scratch file for reference."""
import json
ROOT = '/home/joe/repo_dev/coe-events'
cand = json.load(open(f'{ROOT}/research/dubai/2027/candidates.json'))
out = []
for idx in range(12, 24):
    c = cand['candidates'][idx]
    out.append({
        'idx': idx,
        'name': c.get('name'),
        'category': c.get('category'),
        'district': c.get('district'),
        'transit_note': c.get('transit_note'),
        'source_url': c.get('source_url'),
        'additional_sources': c.get('additional_sources'),
        'capture': c.get('capture'),
        'additional_captures': c.get('additional_captures'),
        'locator': c.get('locator'),
        'fit_reason': c.get('fit_reason'),
        'capacity_published': c.get('capacity_published'),
        'contact_route': c.get('contact_route'),
    })
with open(f'{ROOT}/research/dubai/2027/venues/t14_cands12_23.json', 'w') as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("wrote t14_cands12_23.json")
for c in out:
    print(f"[{c['idx']}] {c['name']} | {c['category']} | capture={c['capture']}")