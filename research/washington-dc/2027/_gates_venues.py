#!/usr/bin/env python3
"""_gates_venues.py — gate checks for the DC V2 venue card t_9c7d056d.
Run from research/washington-dc/2027/. Mirrors the DC R1 _gates.py shape.
Gate 1: venue count + per-venue supported/conditional/unknown field counts.
Gate 2: every claim carries source_url + accessed_on + quoted_span + capture,
        capture exists on disk, and every verbatim segment of the quoted span
        replays inside the captured text (PDF text via pypdf).
Gate 3 is validate_schema.py (run separately). Gate 4 is git status.
"""
import json, os, re, html, sys

fails = []
recs = json.load(open("venues.raw.json"))

def to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = re.sub(r"[ \t\u00a0]+", " ", raw)
    return re.sub(r"\s+", " ", raw).strip()

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

def capture_text(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    if path.lower().endswith(".pdf") or raw[:5] == "%PDF-":
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(path).pages)
    return to_text(raw)

# ---------------- Gate 1: three-way field counts ----------------
FIELDS = ["name", "address", "neighbourhood", "coordinates", "website",
          "phone_contact_route", "open_closed_status", "rooms_available",
          "capacity_50_seated", "capacity_50_standing", "capacity_basis",
          "minimum_spend_or_numbers", "published_rates", "package_rates",
          "what_is_included", "deposit_cancellation_terms", "av_screen",
          "pa_microphones", "recording_streaming", "wifi", "power",
          "catering_in_house", "catering_approved_list", "catering_external_allowed",
          "bar_beer_rules_licence_basis", "hire_window_earliest_access",
          "hire_window_latest_vacate", "transit", "step_free_access_lift",
          "parking_loading", "verification_questions",
          "questions_confirmed_in_public_text"]
STATES = {"supported", "conditional", "unknown"}
print("GATE1 venue count:", len(recs))
if len(recs) > 12:
    fails.append("more than 12 venues")
tot = {"supported": 0, "conditional": 0, "unknown": 0}
for r in recs:
    fs = r["evidence"].get("field_states", {})
    missing = [f for f in FIELDS if f not in fs]
    bad = {k: v for k, v in fs.items() if v not in STATES}
    if missing:
        fails.append(f"{r['name']}: field_states missing {missing}")
    if bad:
        fails.append(f"{r['name']}: field_states invalid {bad}")
    counts = {s: sum(1 for v in fs.values() if v == s) for s in STATES}
    for s in STATES:
        tot[s] += counts[s]
    print(f"GATE1 {r['name']}: fields={len(fs)} supported={counts['supported']} "
          f"conditional={counts['conditional']} unknown={counts['unknown']}")
print("GATE1 totals:", tot, "over", len(FIELDS), "fields x", len(recs), "venues")

# ---------------- Gate 2: claim completeness + quote replay ----------------
REQ_CLAIM = ["field", "value", "source_url", "accessed_on", "quoted_span", "capture"]
n_claims = n_ok = 0
for r in recs:
    for c in r["evidence"].get("claims", []):
        n_claims += 1
        for f in REQ_CLAIM:
            if not c.get(f):
                fails.append(f"{r['name']}: claim '{c.get('field','?')}' missing {f}")
        cap = c.get("capture", "")
        if cap and os.path.exists(cap):
            text = norm(capture_text(cap))
            span = c.get("quoted_span", "")
            segments = [s for s in re.split(r"\s*\.\.\.\s*", span) if len(norm(s)) >= 15]
            if not segments:
                fails.append(f"{r['name']}: claim '{c['field']}' quoted_span too short to replay")
                continue
            bad = [s for s in segments if norm(s) not in text]
            if bad:
                fails.append(f"{r['name']}: claim '{c['field']}' segments do not replay in {cap}: "
                             + " | ".join(b[:70] for b in bad))
            else:
                n_ok += 1
        elif cap:
            fails.append(f"{r['name']}: claim '{c['field']}' capture path missing on disk: {cap}")
print("GATE2 claims:", n_claims, "replayed-ok:", n_ok, "missing-fields-or-bad-replays:",
      len([f for f in fails if "claim" in f or "capture path" in f]))

# ---------------- Evidence structure presence ----------------
EV_KEYS = ["observed_facts", "inference", "geo", "geo_tier", "transit",
           "decision_checks", "rooms", "capacity_50_pax",
           "minimum_spend_or_numbers", "published_rates",
           "deposit_cancellation_terms", "technical", "catering_detail",
           "bar_beer_liquor", "hire_window", "access", "open_closed_status",
           "contact_route", "photo_candidates", "field_states",
           "questions_confirmed_in_public_text"]
for r in recs:
    miss = [k for k in EV_KEYS if k not in r["evidence"]]
    if miss:
        fails.append(f"{r['name']}: evidence missing {miss}")

print()
if fails:
    print("FAIL:", len(fails), "problem(s)")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("PASS — gates 1-2 green (gate 3 = validate_schema.py venue; gate 4 = git status)")
sys.exit(0)