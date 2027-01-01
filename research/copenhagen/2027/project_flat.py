"""project_flat.py — project 62-key venue records into the flat 34-key venues.raw.json shape (evidence = nested research record)."""
import json, os, glob

BASE = "/home/joe/repo_dev/coe-events/research/copenhagen/2027"
ALLOWED_KINDS = {"accessibility","availability","booking_terms","capacity","cost","cost_unknown","event_window","final_quote","location","other_material","room_assignment","screen","source_support","wifi"}

flat = []
for p in sorted(glob.glob(os.path.join(BASE, "venues", "*.json"))):
    rec = json.load(open(p))
    # ensure evidence.geo is claim-bearing with an HTTP(S) source
    geo = rec.get("geo", {})
    geo["source_url"] = rec.get("source_url")
    rec["geo"] = geo

    cost_usd = rec.get("estimated_cost_usd")
    if cost_usd is None:
        cost_local_amount = None; cost_local_currency = None; cost_rate_unit = "unknown"
        cost_basis = "unknown"; rate_currency = None; rate_estimate_note = None
        hourly_rate_local = None; hourly_rate_usd = None; estimated_hours = None
    else:
        cost_local_amount = rec.get("cost_local_amount"); cost_local_currency = rec.get("cost_local_currency")
        cost_rate_unit = rec.get("cost_rate_unit", "unknown"); cost_basis = rec.get("cost_basis", "published_rate")
        rate_currency = None  # must be null unless cost_basis == estimated_from_rate
        rate_estimate_note = rec.get("rate_estimate_note"); hourly_rate_local = rec.get("hourly_rate_local")
        hourly_rate_usd = rec.get("hourly_rate_usd"); estimated_hours = rec.get("estimated_hours")

    ew_status = rec.get("event_window_status", "unknown")
    ew_evidence = rec.get("event_window_evidence") if ew_status != "unknown" else None

    kinds = set()
    if rec.get("capacity_comfortable") is None: kinds.add("capacity")
    if rec.get("screen_status") == "unknown": kinds.add("screen")
    if rec.get("wifi_status") == "unknown": kinds.add("wifi")
    if ew_status == "unknown": kinds.add("event_window")
    if cost_usd is None: kinds.add("cost_unknown")
    else: kinds.add("final_quote")
    kinds.add("accessibility"); kinds.add("location"); kinds.add("booking_terms")
    kinds &= ALLOWED_KINDS

    vq = list(rec.get("verification_questions", []))
    if cost_usd is None:
        vq.append("Cost: no rate printed — request a written quote for a 50-person 2027 event.")
    if rec.get("screen_status") == "unknown" or rec.get("wifi_status") == "unknown":
        vq.append("Screen/Wi-Fi: not published — confirm projector/screen and event Wi-Fi.")
    fd = rec.get("food_drink_checks", {})
    if any(fd.get(k, {}).get("status") == "unknown" for k in ("venue_catering","delivery_allowed","alcohol_allowed")):
        vq.append("Catering/delivery/alcohol: confirm outside caterers, deliveries and the alcohol-licence position for this address.")
    tr = rec.get("transit", {})
    if tr.get("status") == "unknown":
        vq.append("Transit: which station serves this room, and what is the route?")

    item = {
        "accessed_on": "2026-12-14",
        "address": rec.get("address"),
        "booking_url": rec.get("booking_url"),
        "capacity_basis": rec.get("capacity_basis", "unknown"),
        "capacity_comfortable": rec.get("capacity_comfortable"),
        "catering_policy": rec.get("catering_policy", "unknown"),
        "city_slug": "copenhagen-dk",
        "closing_time": rec.get("closing_time"),
        "cost_basis": cost_basis,
        "cost_local_amount": cost_local_amount,
        "cost_local_currency": cost_local_currency,
        "cost_rate_unit": cost_rate_unit,
        "estimated_cost_usd": cost_usd,
        "estimated_hours": estimated_hours,
        "event_window_evidence": ew_evidence,
        "event_window_status": ew_status,
        "evidence": rec,
        "hourly_rate_local": hourly_rate_local,
        "hourly_rate_usd": hourly_rate_usd,
        "latitude": rec.get("latitude"),
        "longitude": rec.get("longitude"),
        "max_booking_hours": rec.get("max_booking_hours"),
        "name": rec.get("name"),
        "needs_human_verify": rec.get("needs_human_verify", True),
        "opening_hours": rec.get("opening_hours", "unknown"),
        "rate_currency": rate_currency,
        "rate_estimate_note": rate_estimate_note,
        "recording_suitability": rec.get("recording_suitability", "unknown"),
        "screen_status": rec.get("screen_status", "unknown"),
        "source_title": rec.get("source_title"),
        "source_url": rec.get("source_url"),
        "verification_question_kinds": sorted(kinds),
        "verification_questions": vq,
        "wifi_status": rec.get("wifi_status", "unknown"),
    }
    flat.append(item)

json.dump(flat, open(os.path.join(BASE, "venues.raw.json"), "w"), ensure_ascii=False, indent=1)
print("wrote venues.raw.json flat:", len(flat))
