#!/usr/bin/env python3
"""T14 dig tool: keyword-context extraction from a captured HTML page.
Usage: python3 t14dig.py <area>/<relpath> <regex-or-keywords-pipe-separated> [maxhits] [ctx]
  area: venues (default, under captures/venues) or disc (under captures/discovery)
Strips script/style/tags, dedupes lines, prints matching lines with +/-ctx lines.
"""
import re, html, sys, os

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'

def plain_lines(rel):
    area, _, rel = rel.partition('/')
    base = 'captures/venues' if area == 'venues' else 'captures/discovery'
    path = os.path.join(ROOT, base, rel)
    data = open(path, encoding='utf-8', errors='replace').read()
    data = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', data, flags=re.S | re.I)
    text = html.unescape(re.sub(r'<[^>]+>', '\n', data))
    lines, seen = [], set()
    for raw in text.splitlines():
        ln = ' '.join(raw.split())
        if len(ln) < 3 or ln in seen:
            continue
        seen.add(ln)
        lines.append(ln)
    return lines

if __name__ == '__main__':
    rel = sys.argv[1]
    pat = re.compile(sys.argv[2], re.I)
    maxhits = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    lines = plain_lines(rel)
    print(f'== {rel}: {len(lines)} unique lines')
    hits = 0
    shown = set()
    for i, ln in enumerate(lines):
        if pat.search(ln):
            for j in range(max(0, i - ctx), min(len(lines), i + ctx + 1)):
                if j not in shown:
                    shown.add(j)
                    mark = '>>' if j == i else '  '
                    print(f'{mark}[{j}] {lines[j][:230]}')
            hits += 1
            if hits >= maxhits:
                print(f'... (capped at {maxhits} hits)')
                break
    if hits == 0:
        print('(no keyword hits)')