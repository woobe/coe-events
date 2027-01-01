#!/usr/bin/env python3
"""T14 record builder: full run-a-venue-deep-dive/1 skeleton (Chicago T04 shape).
Usage: import build(facts) -> record dict; facts override defaults per key.
"""
import json, os

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'
TASK = 't_bc6a7bdf'
GEN = '2026-12-07'
EVENT_CONTEXT = {
    "event": "Decentralized AI Day",
    "attendance_target": "50 attendees (T13 card)",
    "time_window": "preferred 09:00-21:00; acceptable 09:00-17:00 (T13 card common research rules)",
    "soft_budget_usd": 5000,
    "planning_year": 2027,
    "date_rule": "never recommend a date (T13 card)",
    "source": "T13 card body (global card contract + common research rules) and memory_bank.md per-city pipeline",
}

def build(f):
    """f: dict of overrides. Returns full record."""
    slug = f['slug']
    rec = {
        "record": "run-a-venue-deep-dive/1",
        "city": "dubai",
        "task": TASK,
        "generated_at": GEN,
        "generated_by": "jnr-research",
        "slug_rule_note": "slug = venue name lowercased, non-alphanumerics to hyphens (Munich precedent, t_f54d3d31).",
        "schema_note": "Follows the Munich precedent structure (research/munich/2027/venues/impact-hub-munich.json) and the Chicago T04 set (research/chicago/2027/venues/). Deep-dive research record; the authoritative store-schema gate is the later deep-dive->store bridge.",
        "event_context": EVENT_CONTEXT,
        "slug": slug,
        "name": f['name'],
        "city_slug": "dubai",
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
            "note": "Question for the venue: what are the access hours on a booked event day, and are evenings (to 21:00) available?",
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
        "transit": f.get('transit', {"status": "unknown", "detail": None, "question": "Which Dubai Metro station do event attendees use, and what is the last-train time on the event day?", "captures": []}),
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
    path = os.path.join(ROOT, 'venues', f'{slug}.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    return path

def load_candidates():
    return json.load(open(os.path.join(ROOT, 'candidates.json')))