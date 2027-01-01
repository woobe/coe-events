#!/usr/bin/env python3
"""Validate photo-verdicts.part2.json structure."""
import json, os
BASE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(BASE, 'photo-verdicts.part2.json')))
print('VALID JSON. venues:', list(d.keys()))
for slug, v in d.items():
    kinds = sorted({a['view_kind'] for a in v['allowed']})
    print(f"  {slug}: cand={v['candidates']} allowed={v['allowed_count']} excluded={v['excluded_count']} kinds={kinds}")
    # field-set check on allowed records (#211: verified + 2xx + non-empty rights/licence + http(s) url)
    for a in v['allowed']:
        assert a['verified'] is True
        assert 200 <= a['http_status_at_verdict'] < 300
        assert a['rights'] and a['licence']
        assert a['url'].startswith(('http://', 'https://'))
        for k in ('idx','venue_slug','url','verified_status','checked_on','rechecked_at','url_effective',
                  'source','view_kind','observed','bytes','content_type','local_path','sha256','integrity'):
            assert k in a, f'missing {k}'
    for e in v['excluded']:
        assert e.get('reason') and e.get('detail')
print('ALL FIELD CHECKS PASSED')
