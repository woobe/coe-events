from PIL import Image
import json
R = '/home/joe/repo_dev/coe-events/research/chicago/2027'
for idx in (65,):
    dec = {d['idx']: d for d in json.load(open(f'{R}/_t09_decode.json'))}
    p = f"{R}/{dec[idx]['local_path']}"
    im = Image.open(p)
    print(idx, p, im.size, im.format)
