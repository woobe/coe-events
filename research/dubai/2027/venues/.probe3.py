import json
d = json.load(open('research/chicago/2027/venues/1871.json'))

def shape(v, depth=0, maxdepth=3):
    pad = '  ' * depth
    if depth > maxdepth:
        return f'{pad}...'
    if isinstance(v, dict):
        out = []
        for k, val in v.items():
            if isinstance(val, (dict, list)):
                out.append(f'{pad}{k}:')
                out.append(shape(val, depth+1, maxdepth))
            else:
                s = str(val)
                if len(s) > 90: s = s[:90] + '…'
                out.append(f'{pad}{k} = {s}')
        return '\n'.join(out)
    if isinstance(v, list):
        out = [f'{pad}[{len(v)} items]']
        if v:
            out.append(shape(v[0], depth+1, maxdepth))
        return '\n'.join(out)
    return f'{pad}{str(v)[:90]}'

print(shape(d, maxdepth=2))