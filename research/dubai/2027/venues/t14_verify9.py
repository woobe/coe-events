"""T14: (a) Dubai-vs-Chicago key set equality; (b) FX rate extraction; (c) dig tool creation check."""
import json, glob

ROOT = '/home/joe/repo_dev/coe-events'
dub = json.load(open(f'{ROOT}/research/dubai/2027/venues/alserkal-avenue.json'))
chi = json.load(open(f'{ROOT}/research/chicago/2027/venues/1871.json'))
print("Dubai keys == Chicago keys:", set(dub.keys()) == set(chi.keys()))
print("Dubai-only:", sorted(set(dub) - set(chi)))
print("Chicago-only:", sorted(set(chi) - set(dub)))

fx = json.load(open(f'{ROOT}/research/dubai/2027/captures/venues/fx-aed-usd-2026-12-07.json'))
print("\nFX base:", fx['base_code'], "| USD rate per 1 AED:", fx['rates']['USD'],
      "| updated:", fx['time_last_update_utc'])
print("USD per AED ->", fx['rates']['USD'], "| 1 USD =", round(1 / fx['rates']['USD'], 4), "AED")