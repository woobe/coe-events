"""cphrec.py — Copenhagen venue-record factory (62-key, Chicago T04 canonical keyset)."""
import json, os

SHARED = {
    "record": "run-a-venue-deep-dive/1",
    "city": "copenhagen-dk",
    "task": "t_3c5546b6",
    "generated_at": "2026-12-14",
    "generated_by": "jnr-research",
    "slug_rule_note": "slug = venue name lowercased, non-alphanumerics to hyphens; Danish characters kept (ø/å/æ).",
    "schema_note": "62-key record per the venue-deep-dive skill (Chicago T04 canonical keyset). Shared keys: record, city, task, generated_at, generated_by, slug_rule_note, schema_note, event_context.",
}
EVENT_CONTEXT = ("Decentralized AI Day profile (task card t_3c5546b6): 50 people, "
                 "09:00-21:00 preferred / 09:00-17:00 acceptable if the venue is strong, "
                 "soft USD 5,000 budget, calendar 2027 only. No date recommended in this lane.")

def _chk(status, detail, captures, question=None):
    return {"status": status, "detail": detail, "captures": captures, "question": question}

def build(f):
    cap = f.get("capacity_public_stated", [])
    rec = dict(SHARED)
    rec["event_context"] = EVENT_CONTEXT
    rec["slug"] = f["slug"]
    rec["name"] = f["name"]
    rec["city_slug"] = "copenhagen-dk"
    rec["category"] = f.get("category", "event-space")
    rec["venue_status"] = f.get("venue_status", "open")
    rec["venue_status_note"] = f.get("venue_status_note", "Checked 2026-12-14: primary page(s) live (HTTP 200 unless noted).")
    rec["address"] = f.get("address", "unknown")
    rec["address_note"] = f.get("address_note", "")
    rec["address_verified_from"] = f.get("address_verified_from", [])
    rec["capacity_comfortable"] = f.get("capacity_comfortable")
    rec["capacity_basis"] = f.get("capacity_basis", "unknown")
    rec["capacity_note"] = f.get("capacity_note", "")
    rec["capacity_public_stated"] = cap
    rec["screen_status"] = f.get("screen_status", "unknown")
    rec["wifi_status"] = f.get("wifi_status", "unknown")
    rec["catering_policy"] = f.get("catering_policy", "unknown")
    rec["recording_suitability"] = f.get("recording_suitability", "unknown")
    rec["technical_facts"] = {
        "screen": {"status": rec["screen_status"], "evidence": f.get("screen_evidence", "See sources/captures; status is the closed-enum verdict for this lane."), "captures": f.get("screen_captures", [])},
        "wifi": {"status": rec["wifi_status"], "evidence": f.get("wifi_evidence", "See sources/captures."), "captures": f.get("wifi_captures", [])},
        "recording": {"status": rec["recording_suitability"], "evidence": f.get("recording_evidence", "No recording/streaming policy published in the captures."), "captures": f.get("recording_captures", [])},
        "catering": {"status": f.get("food_drink_checks", {}).get("venue_catering", {}).get("status", "unknown"), "evidence": "See food_drink_checks.", "captures": f.get("catering_captures", [])},
    }
    rec["estimated_cost_usd"] = f.get("estimated_cost_usd")
    rec["cost_basis"] = f.get("cost_basis", "unknown")
    rec["cost_local_amount"] = f.get("cost_local_amount")
    rec["cost_local_currency"] = f.get("cost_local_currency", "DKK")
    rec["hourly_rate_usd"] = f.get("hourly_rate_usd")
    rec["estimated_hours"] = f.get("estimated_hours")
    rec["rate_estimate_note"] = f.get("rate_estimate_note")
    rec["hourly_rate_local"] = f.get("hourly_rate_local")
    rec["rate_currency"] = f.get("rate_currency", "DKK")
    rec["cost_rate_unit"] = f.get("cost_rate_unit", "unknown")
    rec["cost_evidence"] = f.get("cost_evidence", {"value": None, "status": "unknown", "capture": None, "quotes": []})
    fd = f.get("food_drink_checks", {})
    rec["food_drink_checks"] = {
        "venue_catering": fd.get("venue_catering", _chk("unknown", "Not stated in any capture.", f.get("fd_captures", []), "Does the venue offer in-house catering?")),
        "delivery_allowed": fd.get("delivery_allowed", _chk("unknown", "Not stated in any capture.", f.get("fd_captures", []), "Is outside food/catering delivery allowed?")),
        "alcohol_allowed": fd.get("alcohol_allowed", _chk("unknown", "Not stated in any capture.", f.get("fd_captures", []), "Alcohol is an event-licence question — is a temporary alcohol licence available for this address? Route and tax-office position never a desk assignment.")),
    }
    rec["transit"] = f.get("transit", {"status": "unknown", "detail": "No station printed in the captures.", "question": "Which station serves this room, and what is the route?", "captures": f.get("transit_captures", [])})
    rec["geo"] = f.get("geo", {"method": "nominatim", "address_verified_from": f.get("address_verified_from", []), "nominatim_result": None, "capture": f.get("geo_capture"), "source_capture": f.get("geo_capture"), "failed_lookups": [], "lat": None, "lon": None})
    rec["latitude"] = rec["geo"].get("lat")
    rec["longitude"] = rec["geo"].get("lon")
    rec["photos"] = f.get("photos", [])
    ew = f.get("event_window", {})
    rec["event_window"] = ew
    rec["event_window_evidence"] = f.get("event_window_evidence", "")
    rec["event_window_status"] = f.get("event_window_status", "unknown")
    rec["access"] = f.get("access", {"value": "unknown", "evidence": "", "question": "Is the room step-free / accessible?", "declared_gap": "No accessibility statement printed in the captures."})
    rec["access_issues"] = f.get("access_issues", [])
    rec["opening_hours"] = f.get("opening_hours", "unknown")
    rec["booking_path"] = f.get("booking_path", "unknown")
    rec["booking_url"] = f.get("booking_url")
    rec["max_booking_hours"] = f.get("max_booking_hours")
    rec["closing_time"] = f.get("closing_time")
    rec["candidate_source"] = f.get("candidate_source", {})
    rec["source_title"] = f.get("source_title")
    rec["source_title_note"] = f.get("source_title_note", "")
    rec["source_url"] = f.get("source_url")
    rec["sources"] = f.get("sources", [])
    rec["needs_human_verify"] = f.get("needs_human_verify", True)
    rec["notes"] = f.get("notes", "")
    rec["verification_question_kinds"] = f.get("verification_question_kinds", ["capacity", "price", "accessibility", "alcohol_licence"])
    rec["verification_questions"] = f.get("verification_questions", [])
    return rec

def write_rec(rec, slug, outdir):
    path = os.path.join(outdir, f"{slug}.json")
    json.dump(rec, open(path, "w"), ensure_ascii=False, indent=1)
    return path
