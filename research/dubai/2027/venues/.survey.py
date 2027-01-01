import os, re, glob
os.chdir('/home/joe/repo_dev/coe-events/research/dubai/2027')
files = sorted(glob.glob('captures/venues/*/*.html'))
for f in files:
    data = open(f, encoding='utf-8', errors='replace').read()
    title = re.search(r'<title[^>]*>(.*?)</title>', data, re.S | re.I)
    t = (title.group(1).strip()[:70] if title else 'NO TITLE')
    imgs = len(re.findall(r'<img\b', data, re.I))
    ld = len(re.findall(r'application/ld\+json', data, re.I))
    aed = len(re.findall(r'AED', data))
    print(f'{os.path.getsize(f):>8} {f.split("captures/venues/")[1]:<55} imgs={imgs:<4} ldjson={ld} aed={aed:<3} | {t}')