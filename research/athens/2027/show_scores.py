import json
s = json.load(open('venues.shortlist.json'))
print('meta', json.dumps(s['meta'], ensure_ascii=False))
for tier in ('eligible', 'shortlist_ready', 'lead'):
    print('--', tier, len(s[tier]))
    for v in s[tier]:
        print(f"  {v['score'] if v['score'] is not None else 'null':>7} | {v['capacity_comfortable']:>3} | {v['name']} | {','.join(v['venue_flags'])}")
