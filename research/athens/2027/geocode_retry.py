import json, time, urllib.parse, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
GEO = BASE / 'captures' / 'geo'
summary = json.loads((GEO / 'summary.json').read_text())

RETRY = [
 ('vios_marousi', 'Πατμού 14, Μαρούσι 151 23'),
 ('meropion', 'Διονυσίου Αρεοπαγίτου 45, Αθήνα 117 42'),
 ('loco', 'Φαλήρου 47, Αθήνα 117 42'),
]

for key, q in RETRY:
    url = ('https://photon.komoot.io/api/?limit=3&lang=en&q=' + urllib.parse.quote(q))
    with urllib.request.urlopen(url, timeout=40) as r:
        data = r.read()
    (GEO / f'{key}.json').write_bytes(data)
    j = json.loads(data)
    feats = j.get('features') or []
    print('==', key, q, len(feats))
    for f in feats:
        p = f['properties']
        lon, lat = f['geometry']['coordinates'][:2]
        print('   ', lat, lon, p.get('name'), p.get('street'), p.get('housenumber'), p.get('postcode'), p.get('city'), p.get('type'))
    if feats:
        f = feats[0]; p = f['properties']; lon, lat = f['geometry']['coordinates'][:2]
        summary[key] = {
            'query': q, 'geocoder': 'photon.komoot.io',
            'matched': ', '.join(str(x) for x in [p.get('name'), p.get('street'), p.get('housenumber'), p.get('postcode'), p.get('city')] if x),
            'lat': lat, 'lon': lon, 'osm_key': p.get('osm_key'), 'osm_value': p.get('osm_value'),
            'osm_type': p.get('osm_type'), 'osm_id': p.get('osm_id'), 'type': p.get('type'),
            'tier': 'address_point' if p.get('housenumber') and p.get('type') in ('house','building','house_number') else ('street_centroid' if p.get('type')=='street' else 'venue_poi'),
        }
    time.sleep(1.0)

(GEO / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1))
