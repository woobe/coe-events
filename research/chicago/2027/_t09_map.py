import json
R = 'research/chicago/2027'
cands = json.load(open(f'{R}/_t09_candidates.json'))
dec = {d['idx']: d for d in json.load(open(f'{R}/_t09_decode.json'))}
for c in cands:
    d = dec.get(c['idx'], {})
    lp = (d.get('local_path') or '—').split('/')[-1]
    print(f"{c['idx']:3d}|{lp:12s}|{c['venue_slug'][:32]:32s}|{(c['file'] or '')[:46]:46s}|{str(c['record_view_kind'])[:56]}")
