#!/usr/bin/env python3
"""geocode.py — Nominatim lookup per venue address; saves raw JSON responses.
Card t_9c7d056d. Usage: python3 geocode.py  (reads _geo_targets.json, writes captures/geo/<slug>.json)
"""
import json, time, urllib.parse, urllib.request, os

UA = "coe-events-plan-event/1.0 (DC venue address geocoding; one request per venue)"
os.makedirs("captures/geo", exist_ok=True)
targets = json.load(open("_geo_targets.json"))
out = {}
for t in targets:
    slug, address = t["slug"], t["address"]
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(
        {"q": address, "format": "json", "limit": 1})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read().decode("utf-8")
        open(f"captures/geo/{slug}-nominatim.json", "w").write(body)
        payload = json.loads(body)
        if payload:
            first = payload[0]
            out[slug] = {"lat": float(first["lat"]), "lon": float(first["lon"]),
                         "display_name": first.get("display_name", ""),
                         "source_url": url}
            print(slug, "OK", first["lat"], first["lon"], first.get("display_name", "")[:80])
        else:
            out[slug] = {"lat": None, "lon": None, "display_name": "", "source_url": url,
                         "note": "no Nominatim hit"}
            print(slug, "EMPTY")
    except Exception as e:
        out[slug] = {"lat": None, "lon": None, "display_name": "", "source_url": url,
                     "note": f"lookup failed: {type(e).__name__}: {e}"}
        print(slug, "FAIL", type(e).__name__, str(e)[:80])
    time.sleep(1.1)
json.dump(out, open("_geo_results.json", "w"), indent=1)
print("WROTE _geo_results.json")