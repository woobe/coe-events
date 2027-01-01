import json, glob, collections
vals = collections.defaultdict(collections.Counter)
for f in glob.glob('/home/joe/repo_dev/coe-events/research/chicago/2027/venues/*.json'):
    d = json.load(open(f))
    for k in ['screen_status', 'wifi_status', 'catering_policy', 'recording_suitability',
              'cost_basis', 'cost_rate_unit', 'venue_status', 'event_window_status']:
        v = d.get(k)
        vals[k][str(v)[:60]] += 1
    for k in ['venue_catering', 'delivery_allowed', 'alcohol_allowed']:
        fd = d.get('food_drink_checks', {}).get(k, {})
        vals['fd.' + k][str(fd.get('status'))[:70]] += 1
    tr = d.get('transit', {})
    vals['transit.status'][str(tr.get('status'))[:60]] += 1
    ev = d.get('event_window', {})
    vals['event_window.supports'][str(ev.get('supports_09_17_day'))[:40]] += 1
for k, c in vals.items():
    print(k, '->', dict(c))