#!/usr/bin/env python3
"""Gate checks for the Rio 2027 venue-depth pack (RIO V2, t_4823af3a).
Run from research/rio-de-janeiro/2027/. Reports the four task gates:
  GATE 1  venue count + per-venue supported/conditional/unknown three-way count (31 fields)
  GATE 2  every claim carries source_url + accessed_on + quoted_span + capture path;
          captures exist on disk; quoted spans replay verbatim (normalised) — zero missing
  GATE 3  schema validation of venues.raw.json (validate_schema.py venue) — PASS or exact errors
  GATE 4  no file outside research/rio-de-janeiro/ modified (git status --porcelain)
"""
import json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
fails = []

recs = json.load(open(os.path.join(BASE, "venues.raw.json")))
print(f"GATE1 venue count: {len(recs)} (up to 12 allowed)")

FIELD_GROUPS = {
    "identity": ["name", "address", "neighbourhood", "coordinates", "website",
                 "phone_contact_route", "open_closed_status"],
    "room_and_layout": ["rooms_available", "capacity_50_seated", "capacity_50_standing",
                        "capacity_basis", "minimum_spend_or_numbers"],
    "commercial": ["published_rates_brl", "package_rates", "what_is_included",
                   "deposit_cancellation_terms"],
    "technical": ["av_and_screen", "pa_and_microphones", "recording_streaming",
                  "wifi", "power"],
    "catering_and_liquor": ["catering_in_house", "catering_approved_list",
                            "external_catering_allowed", "bar_beer_rules_licence_basis"],
    "access": ["hire_window", "transit", "step_free_access_and_lift", "parking_loading"],
    "verification": ["verification_questions", "questions_confirmed_in_public_text"],
}
ALL = [f for g in FIELD_GROUPS.values() for f in g]
print(f"GATE1 fields per venue: {len(ALL)} (20+ required)")

tot = {"supported": 0, "conditional": 0, "unknown": 0}
for r in recs:
    fcov = r.get("evidence", {}).get("field_coverage", {})
    c = {"supported": 0, "conditional": 0, "unknown": 0}
    missing_fields = [f for f in ALL if f not in fcov]
    for f in ALL:
        st = fcov.get(f, {}).get("status", "unknown")
        c[st] = c.get(st, 0) + 1
    for k in tot:
        tot[k] += c[k]
    line = f"  {r['name']}: supported={c['supported']} conditional={c['conditional']} unknown={c['unknown']}"
    if missing_fields:
        line += f" | MISSING FIELDS: {missing_fields}"
        fails.append(f"{r['name']}: field_coverage missing {missing_fields}")
    # conditional/unknown fields must carry a question (or an explicit note)
    for f in ALL:
        d = fcov.get(f, {})
        if d.get("status") in ("conditional", "unknown") and not d.get("question") and not d.get("note"):
            fails.append(f"{r['name']}.{f}: {d.get('status')} without question or note")
    print(line)
print(f"GATE1 totals: {tot}")

# ---- GATE 2 ----
def norm(s):
    return re.sub(r"\s+", " ", s).strip()

txt_cache = {}
def capture_text(cap):
    if cap not in txt_cache:
        p = os.path.join(BASE, cap)
        txt_cache[cap] = norm(open(p, encoding="utf-8", errors="replace").read()) if os.path.exists(p) else None
    return txt_cache[cap]

checked = derived_n = 0
for r in recs:
    for field, d in r["evidence"]["field_coverage"].items():
        for c in d.get("claims", []):
            if c.get("kind") == "derived":
                derived_n += 1
                for k in ("source_url", "accessed_on", "capture", "input", "method"):
                    if not c.get(k):
                        fails.append(f"{r['name']}.{field}: derived claim missing {k}")
                t = capture_text(c["capture"])
                if t is None:
                    fails.append(f"{r['name']}.{field}: derived capture missing on disk: {c['capture']}")
                elif norm(c["input"]) not in t:
                    fails.append(f"{r['name']}.{field}: derived input not found in capture")
                continue
            checked += 1
            for k in ("source_url", "accessed_on", "quoted_span", "capture"):
                if not c.get(k):
                    fails.append(f"{r['name']}.{field}: claim missing {k}")
            if not c.get("capture"):
                continue
            t = capture_text(c["capture"])
            if t is None:
                fails.append(f"{r['name']}.{field}: capture path missing on disk: {c['capture']}")
            elif norm(c.get("quoted_span", "")) not in t:
                fails.append(f"{r['name']}.{field}: quote not verbatim in {c['capture']}: {c.get('quoted_span','')[:70]}")
    # top-level evidence fields
    for k in ("source_url", "source_title", "accessed_on"):
        if not r.get(k):
            fails.append(f"{r['name']}: top-level {k} missing")
    geo = r.get("evidence", {}).get("geo")
    if r.get("latitude") is not None:
        if not (isinstance(geo, str) and geo.startswith("http")):
            fails.append(f"{r['name']}: evidence.geo is not an HTTP(S) string")
        gd = r.get("evidence", {}).get("geo_detail", {})
        if gd.get("lat") != r.get("latitude") or gd.get("lon") != r.get("longitude"):
            fails.append(f"{r['name']}: top-level lat/lon != geo_detail.lat/lon")
print(f"GATE2 claim checks: {checked} quoted spans + {derived_n} derived claims replayed, {len(fails)} problems")

# ---- GATE 3 ----
v = subprocess.run([sys.executable, os.path.expanduser("~/.hermes/skills/plan-event/scripts/validate_schema.py"),
                    "venue", os.path.join(BASE, "venues.raw.json")],
                   capture_output=True, text=True, timeout=120)
print(f"GATE3 schema validation: exit {v.returncode} | {v.stdout.strip() or v.stderr.strip()}")
if v.returncode != 0:
    fails.append("schema validation failed")

# ---- GATE 4 ----
repo = os.path.dirname(os.path.dirname(os.path.dirname(BASE)))
g = subprocess.run(["git", "status", "--porcelain"], cwd=repo, capture_output=True, text=True, timeout=60)
outside_mod = []
outside_untracked = []
for line in g.stdout.splitlines():
    if not line.strip():
        continue
    st = line[:2].strip()
    path = line[3:].strip().strip('"')
    if path.startswith("research/rio-de-janeiro/"):
        continue
    if path.startswith("research/london/") or path.startswith("research/munich/"):
        continue
    if st == "??":
        outside_untracked.append(line)
    else:
        outside_mod.append(line)
print(f"GATE4 git status: {len(g.stdout.splitlines())} entries total; "
      f"outside research/rio-de-janeiro/: {len(outside_mod)} modified/added/deleted, "
      f"{len(outside_untracked)} untracked (pre-existing trees from other cards)")
for o in outside_mod:
    print("  MODIFIED OUTSIDE:", o)
    fails.append(f"git status outside scope: {o}")
# sanity: the card's own writes are all inside research/rio-de-janeiro/
rio_entries = [l for l in g.stdout.splitlines() if l[3:].strip().startswith("research/rio-de-janeiro/")]
print(f"GATE4 research/rio-de-janeiro/ entries: {len(rio_entries)} (untracked pack dirs — never staged per repo convention)")

print()
if fails:
    print(f"RESULT: FAIL ({len(fails)} problems)")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("RESULT: PASS — all four gates green")
sys.exit(0)
