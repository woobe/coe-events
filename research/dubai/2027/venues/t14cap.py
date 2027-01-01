#!/usr/bin/env python3
"""T14 capture helper: fetch URL -> captures/venues/<slug>/<name>, append manifest row.
Usage: python3 t14cap.py <slug> <name> <url> [--wayback]
Manifest: research/dubai/2027/captures/venues/capture_manifest.tsv
  columns: relpath, http_code, bytes, sha256, url, accessed_utc
"""
import hashlib, os, subprocess, sys, datetime

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
UA = 'coe-events-research/1.0 (venue deep-dive research; contact: manager)'

def fetch(slug, name, url):
    outdir = os.path.join(ROOT, 'captures/venues', slug)
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, name)
    r = subprocess.run(['curl', '-sSL', '-A', UA, '--max-time', '60',
                        '-w', '%{http_code}', '-o', out, url],
                       capture_output=True, text=True)
    code = r.stdout.strip()[-3:]
    if r.returncode != 0 or not os.path.exists(out) or os.path.getsize(out) == 0:
        return code or 'FAIL', None
    data = open(out, 'rb').read()
    sha = hashlib.sha256(data).hexdigest()
    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    rel = os.path.relpath(out, os.path.join(ROOT, 'captures/venues'))
    mrow = os.path.join(ROOT, 'captures/venues/capture_manifest.tsv')
    with open(mrow, 'a') as f:
        f.write(f'{rel}\t{code}\t{len(data)}\t{sha}\t{url}\t{ts}\n')
    return code, rel

if __name__ == '__main__':
    slug, name, url = sys.argv[1], sys.argv[2], sys.argv[3]
    code, rel = fetch(slug, name, url)
    print(f'{code} {rel}')