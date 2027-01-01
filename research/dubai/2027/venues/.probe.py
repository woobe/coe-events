# scratch probe: inspect candidates.json structure compactly
import json, sys
d = json.load(open('research/dubai/2027/candidates.json'))
print('top type:', type(d).__name__)
if isinstance(d, dict):
    for k, v in d.items():
        if isinstance(v, list):
            print(f'{k}: list[{len(v)}]')
            if v and isinstance(v[0], dict):
                print('  item keys:', sorted(v[0].keys()))
        else:
            print(f'{k}: {type(v).__name__} = {str(v)[:120]}')
elif isinstance(d, list):
    print('len', len(d))
    print('item keys:', sorted(d[0].keys()))