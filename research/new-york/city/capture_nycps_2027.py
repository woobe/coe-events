"""Capture the NYCPS calendar pages for the 2026-27 / 2027-28 school-break card.

Writes HTML + stripped text into research/new-york/city/captures/nycps-2027/
and a manifest with url, http status, bytes and sha256.
"""
import hashlib
import html
import json
import re
import subprocess
import time
from pathlib import Path

CAP = Path('/home/joe/repo_dev/coe-events/research/new-york/city/captures/nycps-2027')
CAP.mkdir(parents=True, exist_ok=True)
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/120.0 Safari/537.36')
ACCESSED = '2026-12-01'
TARGETS = [
    ('nycps-calendar-2026-2027',
     'https://www.schools.nyc.gov/calendar/2026-2027-school-year-calendar'),
    ('nycps-calendar-2027-2028',
     'https://www.schools.nyc.gov/calendar/2027-2028-school-year-calendar'),
    ('nycps-calendar-index',
     'https://www.schools.nyc.gov/calendar'),
    ('nycps-how-we-create-calendar',
     'https://www.schools.nyc.gov/calendar/how-we-create-the-new-york-city-public-schools-calendar'),
]


def strip(html_bytes):
    text = html_bytes.decode('utf-8', errors='ignore')
    text = re.sub(r'<script\b[^>]*>.*?</script>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<style\b[^>]*>.*?</style>', ' ', text, flags=re.S | re.I)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    lines = [' '.join(line.split()) for line in text.splitlines()]
    return '\n'.join(line for line in lines if line)


manifest = {'accessed_on': ACCESSED, 'captures': []}
for stem, url in TARGETS:
    html_path = CAP / (stem + '.html')
    proc = subprocess.run(['curl', '-sS', '-L', '-m', '90', '-A', UA,
                           '-o', str(html_path), '-w', '%{http_code} %{size_download}', url],
                          capture_output=True, text=True)
    status, size = (proc.stdout.strip().split() + ['', ''])[:2]
    raw = html_path.read_bytes()
    txt = strip(raw)
    txt_path = CAP / (stem + '.txt')
    txt_path.write_text(txt, encoding='utf-8')
    manifest['captures'].append({
        'stem': stem,
        'source_url': url,
        'http_status': int(status) if status.isdigit() else status,
        'bytes': int(size) if size.isdigit() else len(raw),
        'html_path': 'captures/nycps-2027/' + html_path.name,
        'html_sha256': hashlib.sha256(raw).hexdigest(),
        'text_path': 'captures/nycps-2027/' + txt_path.name,
        'text_sha256': hashlib.sha256(txt_path.read_bytes()).hexdigest(),
        'text_lines': len(txt.splitlines()),
    })
    print(stem, status, size, hashlib.sha256(raw).hexdigest()[:16])
    time.sleep(1)

(CAP / 'manifest.json').write_text(json.dumps(manifest, indent=1), encoding='utf-8')
print('manifest', hashlib.sha256((CAP / 'manifest.json').read_bytes()).hexdigest()[:16])
