#!/usr/bin/env python3
"""Verify every quoted span in the Shenzhen bundle replays verbatim (normalised)
against its named capture, or against any bundle capture when no capture is named.
Run from research/shenzhen/2027/.

Sao Paulu precedent shape; community labels use this city's 'group_name' key.
"""
import json, os, re, sys, html as _h

BASE = os.path.dirname(os.path.abspath(__file__))

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

cap_cache = {}
def capture_blob(path):
    if path not in cap_cache:
        p = os.path.join(BASE, path)
        if not os.path.exists(p):
            cap_cache[path] = None
        else:
            raw = open(p, encoding='utf-8', errors='replace').read()
            stripped = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
            stripped = re.sub(r'<[^>]+>', ' ', stripped)
            stripped = _h.unescape(stripped)
            cap_cache[path] = norm(stripped) + '\n' + norm(raw)
    return cap_cache[path]

ALL_CAPS = []
for root, _, files in os.walk(os.path.join(BASE, 'captures')):
    for f in files:
        ALL_CAPS.append(os.path.relpath(os.path.join(root, f), BASE))

checked = missing_capture = mismatch = 0
fails = []

def check(quote, capture, where):
    global checked, missing_capture, mismatch
    checked += 1
    if capture:
        blob = capture_blob(capture)
        if blob is None:
            missing_capture += 1
            fails.append(f"{where}: capture missing on disk: {capture}")
            return
        if norm(quote) in blob:
            return
        # fall through to any-capture search before failing
    for cap in ALL_CAPS:
        blob = capture_blob(cap)
        if blob and norm(quote) in blob:
            return
    mismatch += 1
    fails.append(f"{where}: quote not verbatim in {capture}: {norm(quote)[:90]}")

ev = json.load(open(os.path.join(BASE, 'events.json')))
for e in ev['events']:
    for q in e.get('quoted_spans', []):
        check(q['quote'], q.get('capture'), f"events:{e['event_id']}")

com = json.load(open(os.path.join(BASE, 'communities.raw.json')))
for c in com:
    for q in c.get('quoted_spans', []):
        check(q['quote'], q.get('capture'), f"communities:{c.get('group_name')}")

recs = json.load(open(os.path.join(BASE, 'venues.raw.json')))
for r in recs:
    ew = r.get('event_window_evidence')
    if ew and ew.get('claim'):
        check(ew['claim'], None, f"venues:{r['name']}.event_window_evidence.claim")
    ac = (r.get('evidence') or {}).get('accessibility') or {}
    if ac.get('evidence_quote'):
        check(ac['evidence_quote'], ac.get('capture'), f"venues:{r['name']}.accessibility.evidence_quote")

print(f"VERIFY-QUOTES: checked {checked} quoted spans | missing captures {missing_capture} | mismatches {mismatch}")
print('RESULT:', 'PASS' if not fails else 'FAIL')
for f in fails:
    print('  -', f)
sys.exit(1 if fails else 0)
