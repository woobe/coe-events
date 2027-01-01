#!/usr/bin/env python3
import re, os, html
ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
data = open(os.path.join(ROOT, 'captures/venues/difc-venues-portal/portal.html'), encoding='utf-8', errors='replace').read()
txt = re.sub(r'<(script|style)\b.*?</\1>', ' ', data, flags=re.S | re.I)
txt = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', txt)).split())
i = txt.find('six')
print(txt[i-100:i+900])
print('=== email/contact ===')
for m in re.finditer(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', txt):
    print(' ', m.group(0))
for m in re.finditer(r'\+971[\s0-9]{8,13}', txt):
    print(' PHONE:', m.group(0))