"""T14 resume step 2: compare key sets + inspect nested structure of one existing record."""
import json, os, glob

ROOT = os.path.expanduser('~/repo_dev/coe-events')

munich = json.load(open(sorted(glob.glob(f'{ROOT}/research/munich/2027/venues/*.json'))[0]))
mk = set(munich.keys())

dub = json.load(open(f'{ROOT}/research/dubai/2027/venues/alserkal-avenue.json'))
dk = set(dub.keys())

print("Munich-only keys:", sorted(mk - dk))
print("Dubai-only keys:", sorted(dk - mk))
print("Key sets equal:", mk == dk)

# nested structure of the existing dubai record (compact)
def shape(obj, depth=0, maxd=2):
    pad = '  ' * depth
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)) and depth < maxd:
                print(f"{pad}{k}: {type(v).__name__}")
                shape(v, depth + 1, maxd)
            else:
                sv = json.dumps(v, ensure_ascii=False)
                print(f"{pad}{k}: {sv[:100]}")
    elif isinstance(obj, list):
        print(f"{pad}[{len(obj)} items]")
        if obj and depth < maxd:
            shape(obj[0], depth + 1, maxd)

print("\n=== alserkal-avenue.json structure (depth 2) ===")
shape(dub)

# captures inventory
for sub in ['venues', 'geo', 'discovery']:
    p = f'{ROOT}/research/dubai/2027/captures/{sub}'
    if os.path.isdir(p):
        fs = sorted(os.listdir(p))
        print(f"\nCAPTURES/{sub}: {len(fs)} files")
        for fn in fs:
            sz = os.path.getsize(os.path.join(p, fn))
            print(f"  {fn} ({sz} B)")