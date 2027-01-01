#!/usr/bin/env python3
"""Final completeness check: all 30 idx present, aloft UA nuance present, counts add up."""
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(BASE, 'photo-verdicts.part2.json')))

expected = {'the-rookery': 12, 'uic-meetings-and-conferences': 12, 'aloft-chicago-downtown-river-north': 6}
total = 0
for slug, v in d.items():
    idxs = sorted(a['idx'] for a in v['allowed']) + sorted(e['idx'] for e in v['excluded'])
    assert v['candidates'] == expected[slug], (slug, v['candidates'])
    assert len(idxs) == v['candidates'] == v['allowed_count'] + v['excluded_count']
    total += len(idxs)
    print(f"{slug}: {v['candidates']} cand, idxs={idxs}")
assert total == 30, total
print('TOTAL:', total, '/ 30 ✓')

# aloft UA nuance spot check
al = d['aloft-chicago-downtown-river-north']['allowed']
for a in al:
    if a['idx'] in (7, 8, 9, 10, 11):
        assert a['http_status_at_verdict'] == 200
        assert '403' in a['verified_status'] and 'browser' in a['verified_status'].lower()
        assert a['rechecked_at'].startswith('2026-12-07T04:44:50')
        print(f"idx {a['idx']}: status=200, UA nuance documented ✓ ({a['verified_status'][:110]}...)")
a6 = [a for a in al if a['idx'] == 6][0]
print(f"idx 6: status={a6['http_status_at_verdict']}, rechecked_at={a6['rechecked_at']}")

# rights non-empty everywhere, sha256 present everywhere
for slug, v in d.items():
    for a in v['allowed']:
        assert len(a['rights']) > 100 and a['licence'] == a['rights']
        assert len(a['sha256']) == 64
        assert a['local_path'].startswith('captures/photos/')
print('rights/licence/sha256/local_path checks ✓')
print('FINAL: part2.json complete and consistent')
