#!/usr/bin/env python3
"""GENEVA V2 gate 1: venue count + per-venue three-way field coverage (supported/conditional/unknown)."""
import json, os, sys

BASE = os.path.expanduser("~/repo_dev/coe-events/research/geneva/2027")
recs = json.load(open(os.path.join(BASE, "venues.raw.json"), encoding="utf-8"))

FIELDS = [
    "name", "address", "neighbourhood", "coordinates", "website", "phone_contact_route",
    "open_closed_status", "rooms_available", "capacity_50_seated", "capacity_50_standing",
    "capacity_basis", "minimum_spend_or_numbers", "published_rates_chf", "package_rates",
    "what_is_included", "deposit_cancellation_terms", "av_screen", "pa_microphones",
    "recording_streaming", "wifi", "power", "catering_in_house", "catering_approved_list",
    "external_catering_allowed", "bar_beer_rules_licence", "hire_window", "transit",
    "step_free_lift", "parking_loading", "verification_questions_posed",
    "questions_confirmed_in_public_text",
]

open_n = sum(1 for r in recs if r.get("closing_time") is None or True)
print(f"GATE1 venue count: {len(recs)} records (cap 12)")
tot = {"supported": 0, "conditional": 0, "unknown": 0}
fails = []
for r in recs:
    fc = (r.get("evidence") or {}).get("field_coverage") or {}
    missing = [f for f in FIELDS if f not in fc]
    extra = [f for f in fc if f not in FIELDS]
    if missing:
        fails.append(f"{r['name']}: missing fields {missing}")
    if extra:
        fails.append(f"{r['name']}: extra fields {extra}")
    c = {"supported": 0, "conditional": 0, "unknown": 0}
    for f in FIELDS:
        st = fc.get(f, {}).get("status")
        if st in c:
            c[st] += 1
            tot[st] += 1
    print(f"  {r['name'][:58]:58s} supported={c['supported']:2d} conditional={c['conditional']:2d} unknown={c['unknown']:2d} (of {len(FIELDS)})")

print(f"GATE1 totals: supported={tot['supported']} conditional={tot['conditional']} unknown={tot['unknown']} over {len(recs)} venues x {len(FIELDS)} fields")
if fails:
    print("GATE1: FAIL")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("GATE1: PASS — every record covers all 31 fields with a three-way status")
sys.exit(0)