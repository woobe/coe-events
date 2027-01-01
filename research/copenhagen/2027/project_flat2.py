"""project_flat2.py — corrected flat projection satisfying validate_schema.py venue."""
import json, os, glob, re
from urllib.parse import quote

BASE = "/home/joe/repo_dev/coe-events/research/copenhagen/2027"
GEO = json.load(open("/home/joe/repo_dev/local/hermes-scratch/jnr-research/t_3c5546b6/geo_out.json"))

EW_MAP = {"unknown": "unknown", "supports_09_17_day": "allows_to_5", "supports_09_21_day": "allows_to_6"}
CRU_MAP = {"per_person_full_evening": "package", "per_person_full_day": "package", "per_person": "package", "per_person_8h": "package",
           "day (09:00-17:00)": "day", "half_day": "day", "hour": "hour", "day": "day", "event": "event",
           "package": "package", "unknown": "unknown"}
def map_cru(u):
    if u in CRU_MAP: return CRU_MAP[u]
    if isinstance(u, str) and u.startswith("per_person"): return "package"
    return "unknown"

def first_int(text):
    if not text: return None
    m = re.search(r"(\d+)", str(text).replace(".", "").replace(",", ""))
    return int(m.group(1)) if m else None

flat = []
for p in sorted(glob.glob(os.path.join(BASE, "venues", "*.json"))):
    rec = json.load(open(p))
    slug = rec["slug"]
    g = GEO.get(slug, {})
    # claim-bearing HTTP(S) geo URL (Nominatim), matching the Berlin flat shape
    query = g.get("best_display") or rec.get("address") or slug
    # use the actual queried address from the geo capture query
    try:
        gc = json.load(open(os.path.join(BASE, "captures", "geo", f"{slug}-nominatim.json")))
        query = gc["queries"][0]["query"]
    except Exception:
        pass
    geo_url = "https://nominatim.openstreetmap.org/search?format=jsonv2&limit=3&addressdetails=1&q=" + quote(query)

    evidence = dict(rec)
    evidence["geo"] = geo_url  # validator expects evidence.geo = claim-bearing HTTP(S) string

    cost_usd = rec.get("estimated_cost_usd")
    if cost_usd is None:
        cla = clc = None; cru = "unknown"; cb = "unknown"; ren = None; hrl = hru = eh = None
    else:
        cla = rec.get("cost_local_amount"); clc = rec.get("cost_local_currency")
        cru = map_cru(rec.get("cost_rate_unit", "unknown"))
        cb = rec.get("cost_basis", "published_rate")
        ren = None  # rate_estimate_note null unless cost_basis == estimated_from_rate
        hrl = None; hru = None; eh = None  # null unless cost_basis == estimated_from_rate

    ew_status = EW_MAP.get(rec.get("event_window_status", "unknown"), "unknown")
    if ew_status == "unknown":
        ew_evidence = None
    else:
        ew_evidence = {
            "url": rec.get("source_url"),
            "title": rec.get("source_title"),
            "accessed_on": "2026-12-14",
            "claim": rec.get("event_window_evidence"),
        }

    # capacity_comfortable must be an integer in the flat schema
    cc = rec.get("capacity_comfortable")
    if not isinstance(cc, int):
        cc = first_int(rec["capacity_public_stated"][0]["capacity"]) if rec.get("capacity_public_stated") else None
        if cc is None:
            cc = first_int(rec.get("capacity_note"))
        if cc is None:
            cc = 0  # unknown sentinel; capacity_basis stays "unknown"

    # verification_question_kinds / questions must be equal length
    kind_q = {
        "capacity": "Capacity: which room seats 50, and what is its published capacity?",
        "screen": "Screen: is a projector/screen published for this room?",
        "wifi": "Wi-Fi: is event Wi-Fi published?",
        "event_window": "Event window: does a published interval cover 09:00-17:00 / 09:00-21:00?",
        "cost_unknown": "Cost: no rate printed — request a written quote for a 50-person 2027 event.",
        "final_quote": "Cost: confirm the final quote for a 50-person 2027 event.",
        "booking_terms": "Booking terms: minimum term, cancellation and hire hours?",
        "location": "Location: which station serves this room, and what is the route?",
        "accessibility": "Accessibility: is the room step-free with accessible WC?",
        "source_support": "Source support: confirm the printed capacity/price against a saved capture.",
        "room_assignment": "Room assignment: which specific room is allocated for 50 people?",
        "availability": "Availability: is the room free on a 2027 weekday?",
    }
    kinds = set()
    if rec.get("capacity_comfortable") is None or cc == 0: kinds.add("capacity")
    if rec.get("screen_status") == "unknown": kinds.add("screen")
    if rec.get("wifi_status") == "unknown": kinds.add("wifi")
    if ew_status == "unknown": kinds.add("event_window")
    if cost_usd is None: kinds.add("cost_unknown")
    else: kinds.add("final_quote")
    kinds.add("booking_terms"); kinds.add("location"); kinds.add("accessibility")
    kinds = sorted(kinds)
    questions = [kind_q[k] for k in kinds]

    item = {
        "accessed_on": "2026-12-14",
        "address": rec.get("address"),
        "booking_url": rec.get("booking_url"),
        "capacity_basis": rec.get("capacity_basis", "unknown"),
        "capacity_comfortable": cc,
        "catering_policy": rec.get("catering_policy", "unknown"),
        "city_slug": "copenhagen-dk",
        "closing_time": None,  # flat schema wants HH:MM; closure detail lives in evidence
        "cost_basis": cb,
        "cost_local_amount": cla,
        "cost_local_currency": clc,
        "cost_rate_unit": cru,
        "estimated_cost_usd": cost_usd,
        "estimated_hours": eh,
        "event_window_evidence": ew_evidence,
        "event_window_status": ew_status,
        "evidence": evidence,
        "hourly_rate_local": hrl,
        "hourly_rate_usd": hru,
        "latitude": rec.get("latitude"),
        "longitude": rec.get("longitude"),
        "max_booking_hours": rec.get("max_booking_hours"),
        "name": rec.get("name"),
        "needs_human_verify": rec.get("needs_human_verify", True),
        "opening_hours": rec.get("opening_hours", "unknown"),
        "rate_currency": None,
        "rate_estimate_note": ren,
        "recording_suitability": rec.get("recording_suitability", "unknown"),
        "screen_status": rec.get("screen_status", "unknown"),
        "source_title": rec.get("source_title"),
        "source_url": rec.get("source_url"),
        "verification_question_kinds": kinds,
        "verification_questions": questions,
        "wifi_status": rec.get("wifi_status", "unknown"),
    }
    flat.append(item)

json.dump(flat, open(os.path.join(BASE, "venues.raw.json"), "w"), ensure_ascii=False, indent=1)
print("wrote venues.raw.json flat:", len(flat))
