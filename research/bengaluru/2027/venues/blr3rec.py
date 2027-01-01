#!/usr/bin/env python3
"""BLR3 record builder: full run-a-venue-deep-dive/1 skeleton (Chicago T04 / Dubai T14 shape).
Usage: import build(facts) -> record dict; facts override defaults per key.
City constants: city='bengaluru', city_slug='bengaluru' (research-dir convention, per
Dubai T14 / Auckland T24 / Mexico T33 precedents; the cities.json slug bengaluru-in carries -in).
"""
import json, os, re
import urllib.parse

ROOT = '/home/joe/repo_dev/coe-events/research/bengaluru/2027'
TASK = 't_cbc8aa87'
GEN = '2026-12-09'
_CANDS = json.load(open(os.path.join(ROOT, 'candidates.json')))
EVENT_CONTEXT = _CANDS['event_context']
# FX: INR->USD 0.010791 — captures/venues/fx-inr-usd-2026-12-09.json (open.er-api.com,
# time_last_update_utc 'Wed, 09 Dec 2026 00:02:32 +0000').
FX_INR_USD = 0.010791
FX_NOTE = ("FX: INR->USD 0.010791 (captures/venues/fx-inr-usd-2026-12-09.json, "
           "open.er-api.com/v6/latest/INR, time_last_update_utc 'Wed, 09 Dec 2026 00:02:32 +0000').")

def usd(inr, dp=2):
    return round(inr * FX_INR_USD, dp)

def source_title(capture_rel):
    p = os.path.join(ROOT, capture_rel)
    try:
        t = open(p, encoding='utf-8', errors='replace').read()
        m = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
        return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None
    except Exception:
        return None

def build(f):
    """f: dict of overrides. Returns full 62-key record."""
    slug = f['slug']
    rec = {
        "record": "run-a-venue-deep-dive/1",
        "city": "bengaluru",
        "task": TASK,
        "generated_at": GEN,
        "generated_by": "jnr-research",
        "slug_rule_note": "slug = venue name lowercased, non-alphanumerics to hyphens (Munich precedent, t_f54d3d31).",
        "schema_note": "Follows the Munich precedent structure (research/munich/2027/venues/impact-hub-munich.json) and the Chicago T04 set (research/chicago/2027/venues/). Deep-dive research record; the authoritative store-schema gate is the later deep-dive->store bridge.",
        "event_context": EVENT_CONTEXT,
        "slug": slug,
        "name": f['name'],
        "city_slug": "bengaluru",
        "category": f.get('category', 'event-space'),
        "venue_status": f.get('venue_status', 'open'),
        "venue_status_note": f.get('venue_status_note'),
        "address": f.get('address'),
        "address_note": f.get('address_note'),
        "address_verified_from": f.get('address_verified_from', []),
        "capacity_comfortable": f.get('capacity_comfortable'),
        "capacity_basis": f.get('capacity_basis'),
        "capacity_note": f.get('capacity_note'),
        "capacity_public_stated": f.get('capacity_public_stated', []),
        "screen_status": f.get('screen_status', 'unknown'),
        "wifi_status": f.get('wifi_status', 'unknown'),
        "catering_policy": f.get('catering_policy', 'unknown'),
        "recording_suitability": f.get('recording_suitability', 'unknown'),
        "technical_facts": f.get('technical_facts', {
            "screen": {"status": "unknown", "evidence": None, "captures": []},
            "wifi": {"status": "unknown", "evidence": None, "captures": []},
            "recording": {"status": "unknown", "evidence": None, "captures": []},
            "catering": {"status": "unknown", "evidence": None, "captures": []},
        }),
        "estimated_cost_usd": f.get('estimated_cost_usd'),
        "cost_basis": f.get('cost_basis', 'unknown'),
        "cost_local_amount": f.get('cost_local_amount'),
        "cost_local_currency": f.get('cost_local_currency'),
        "hourly_rate_usd": f.get('hourly_rate_usd'),
        "estimated_hours": f.get('estimated_hours'),
        "rate_estimate_note": f.get('rate_estimate_note'),
        "hourly_rate_local": f.get('hourly_rate_local'),
        "rate_currency": f.get('rate_currency'),
        "cost_rate_unit": f.get('cost_rate_unit', 'unknown'),
        "cost_evidence": f.get('cost_evidence', {"value": None, "status": "No priced terms published on any captured page.", "capture": None, "quotes": []}),
        "booking_url": f.get('booking_url'),
        "booking_path": f.get('booking_path', {"official": {"route": None, "capture": None, "quotes": []}, "agency": {"route": None, "captures": []}}),
        "opening_hours": f.get('opening_hours'),
        "closing_time": f.get('closing_time'),
        "max_booking_hours": f.get('max_booking_hours'),
        "event_window_status": f.get('event_window_status', 'unknown'),
        "event_window_evidence": f.get('event_window_evidence'),
        "event_window": f.get('event_window', {
            "supports_09_17_day": "unknown — no access hours or booking windows published on any captured page.",
            "note": "Question for the venue: what are the access hours on a booked event day (09:00-21:00 preferred, 09:00-17:00 acceptable)?",
            "capture": None,
        }),
        "latitude": f.get('latitude'),
        "longitude": f.get('longitude'),
        "geo": f.get('geo', {"method": None, "address_verified_from": None, "nominatim_result": None, "capture": None, "source_capture": None, "failed_lookups": []}),
        "photos": f.get('photos', {"operator_gallery": {"source": None, "count": 0, "files": [], "rights": None, "captures": [], "note": None}, "wikimedia": None, "withheld": []}),
        "food_drink_checks": f.get('food_drink_checks', {
            "venue_catering": {"status": "unknown", "detail": None, "capture": None, "question": None},
            "delivery_allowed": {"status": "unknown", "detail": None, "question": None, "captures": []},
            "alcohol_allowed": {"status": "unknown_event_licence_question", "detail": None, "capture": None, "question": "May alcohol be served at a privately-organised community event (which drinks, who may serve, what licence applies)?"},
        }),
        "transit": f.get('transit', {"status": "unknown", "detail": None, "question": "Which Namma Metro station / BMTC bus stop do event attendees use, and what is the last-train time on the event day?", "captures": []}),
        "source_url": f.get('source_url'),
        "source_title": f.get('source_title'),
        "source_title_note": f.get('source_title_note'),
        "accessed_on": f.get('accessed_on', GEN),
        "candidate_source": f.get('candidate_source'),
        "sources": f.get('sources', []),
        "needs_human_verify": f.get('needs_human_verify', True),
        "verification_questions": f.get('verification_questions', []),
        "verification_question_kinds": f.get('verification_question_kinds', []),
        "access_issues": f.get('access_issues', []),
        "notes": f.get('notes', []),
    }
    return rec

def write_rec(rec, slug):
    path = os.path.join(ROOT, 'venues', slug + '.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    return path

def load_candidates():
    return _CANDS

def scan_imgs(capture_rel, limit=10):
    """Extract <img> src/alt from a capture -> operator_gallery file entries
    (T33 impact-hub-mexico convention: view kinds filename/alt-derived, NOT visually
    verified; http_status null; verified_on = generation date)."""
    p = os.path.join(ROOT, capture_rel)
    if not os.path.exists(p):
        return []
    txt = open(p, encoding='utf-8', errors='replace').read()
    out = []
    for tag in re.findall(r'<img[^>]+>', txt, re.I)[:300]:
        src = re.search(r'src="([^"]+)"', tag, re.I)
        alt = re.search(r'alt="([^"]*)"', tag, re.I)
        if not src:
            continue
        url = src.group(1)
        if url.startswith('data:'):
            continue
        alt = (alt.group(1) if alt else '').strip()
        fname = os.path.basename(urllib.parse.urlsplit(url).path) or 'image'
        a = alt.lower()
        if 'logo' in a or fname.lower().endswith('.svg') or 'logo' in fname.lower() or 'icon' in a:
            vk = 'logo/icon (not a room view)'
        elif any(k in a for k in ('meeting', 'banquet', 'conference', 'event', 'room', 'hall', 'venue', 'ballroom', 'theatre', 'amphitheatre', 'space', 'workspace', 'coworking')):
            vk = 'room-view (alt-derived; not visually verified)'
        elif any(k in a for k in ('food', 'dining', 'restaurant', 'cafe', 'plate', 'catering', 'dessert')):
            vk = 'dining (alt-derived; not visually verified)'
        else:
            vk = 'unclassified (filename/alt-derived; not visually verified)'
        out.append({'file': fname, 'url': url, 'alt': alt, 'http_status': None,
                    'verified_on': GEN, 'capture': capture_rel, 'view_kind': vk})
        if len(out) >= limit:
            break
    return out

def geo_from(slug, facts):
    """Build (latitude, longitude, geo_dict) from the geo capture + facts overrides.
    facts may carry: geo_method, geo_avf, geo_src, geo_nom, geo_fallback (lat, lon, note),
    geo_failed_extra (list)."""
    path = os.path.join(ROOT, 'captures/geo', slug + '-nominatim.json')
    g = json.load(open(path)) if os.path.exists(path) else None
    bh = (g or {}).get('best_hit')
    fb = facts.get('geo_fallback')
    if fb:
        lat, lon = fb[0], fb[1]
        nom = fb[2]
        failed = list((g or {}).get('failed') or [])
    elif bh and bh.get('lat') is not None:
        lat, lon = float(bh['lat']), float(bh['lon'])
        nom = facts.get('geo_nom') or ("best hit: %s (%s/%s) for query '%s'" % (
            bh.get('display_name'), bh.get('category'), bh.get('type'), bh.get('query')))
        failed = list((g or {}).get('failed') or [])
    else:
        lat, lon = None, None
        nom = facts.get('geo_nom') or 'no Nominatim hit in any query (see capture failed_lookups).'
        failed = list((g or {}).get('failed') or [])
    failed = failed + list(facts.get('geo_failed_extra') or [])
    geo = {
        'method': facts.get('geo_method'),
        'address_verified_from': facts.get('geo_avf'),
        'nominatim_result': nom,
        'capture': 'captures/geo/%s-nominatim.json' % slug,
        'source_capture': facts.get('geo_src'),
        'failed_lookups': failed,
        'lat': lat,
        'lon': lon,
    }
    return lat, lon, geo