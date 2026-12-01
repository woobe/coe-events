import json, time, urllib.parse, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
GEO = BASE / 'captures' / 'geo'
GEO.mkdir(parents=True, exist_ok=True)

QUERIES = [
 ('cycladic', 'Νεοφύτου Δούκα 4 Αθήνα'),
 ('thf', 'Βασιλίσσης Σοφίας 9 Αθήνα'),
 ('impacthub', 'Impact Hub Athens'),
 ('amr_athinas', 'Αθηνάς 59 Αθήνα'),
 ('capital_bc', '3ης Σεπτεμβρίου 8 Αθήνα'),
 ('technopolis', 'Πειραιώς 100 Αθήνα'),
 ('vios_downtown', 'Φειδίου 9 Αθήνα'),
 ('vios_marousi', 'Πατμού 14 Μαρούσι'),
 ('piraeus_bc', 'Αγίου Δημητρίου 41 Πειραιάς'),
 ('meropion', 'MEROPION Athens'),
 ('golden_age', 'Μιχαλακοπούλου 57 Αθήνα'),
 ('loco', 'Φαλήρου 47 Αθήνα'),
 ('serafio', 'Σεράφειο Πειραιώς 144 Αθήνα'),
]

summary = {}
for key, q in QUERIES:
    url = ('https://photon.komoot.io/api/?limit=1&lang=en&q=' + urllib.parse.quote(q))
    out = GEO / f'{key}.json'
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            data = r.read()
        out.write_bytes(data)
        j = json.loads(data)
        feats = j.get('features') or []
        if feats:
            f = feats[0]
            lon, lat = f['geometry']['coordinates'][:2]
            p = f['properties']
            tier = 'address_point' if p.get('housenumber') and p.get('type') in ('house', 'building') else (
                   'street_centroid' if p.get('type') == 'street' else 'venue_poi')
            summary[key] = {
                'query': q, 'geocoder': 'photon.komoot.io',
                'matched': ', '.join(str(x) for x in [p.get('name'), p.get('street'), p.get('housenumber'), p.get('postcode'), p.get('city')] if x),
                'lat': lat, 'lon': lon, 'osm_key': p.get('osm_key'), 'osm_value': p.get('osm_value'),
                'osm_type': p.get('osm_type'), 'osm_id': p.get('osm_id'), 'type': p.get('type'),
                'tier': tier,
            }
        else:
            summary[key] = {'query': q, 'matched': None, 'error': 'no feature'}
    except Exception as e:
        summary[key] = {'query': q, 'error': str(e)}
    time.sleep(1.0)

(GEO / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1))
for k, v in summary.items():
    print(f"{k:14} {v.get('lat')} {v.get('lon')} {v.get('tier','')} {v.get('osm_value','')} | {(v.get('matched') or v.get('error') or '')[:60]}")
