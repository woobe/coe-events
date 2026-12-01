import json
from pathlib import Path
BASE = Path(__file__).resolve().parent
gp = BASE / 'captures/geo/summary.json'
G = json.loads(gp.read_text())
G['vios_marousi'] = {
 'query': 'Πάτμου 14, 151 23, Δήμος Αμαρουσίου',
 'geocoder': 'photon.komoot.io',
 'matched': 'Πάτμου, 151 23, Municipality of Marousi (street match; no house-number result)',
 'lat': 38.0299552, 'lon': 23.7872908,
 'osm_key': 'highway', 'osm_value': 'residential', 'osm_type': 'W', 'osm_id': 866030837,
 'type': 'street', 'tier': 'street_centroid'}
gp.write_text(json.dumps(G, ensure_ascii=False, indent=1))

vp = BASE / 'venues.raw.json'
V = json.loads(vp.read_text())
for v in V:
    if v['name'] == 'ViOS — Lounge, Autograph Marousi':
        v['latitude'] = 38.0299552
        v['longitude'] = 23.7872908
        v['evidence']['geo'] = 'https://photon.komoot.io/api/?limit=2&lang=en&q=Πάτμου+14%2C+151+23%2C+Δήμος+Αμαρουσίου'
    if v['name'] == 'ViOS — Green Rooftop, Autograph Marousi':
        v['latitude'] = 38.0299552
        v['longitude'] = 23.7872908
        v['evidence']['geo'] = 'https://photon.komoot.io/api/?limit=2&lang=en&q=Πάτμου+14%2C+151+23%2C+Δήμος+Αμαρουσίου'
vp.write_text(json.dumps(V, ensure_ascii=False, indent=1))
print('fixed marousi coords')
