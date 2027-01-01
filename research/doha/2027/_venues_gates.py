#!/usr/bin/env python3
"""Gate checks for the DOHA V2 venue-depth pack (card t_ac57226c).
Run from research/doha/2027/. Mirrors the Warsaw V2 _venues_gates.py shape plus
the R1 quote-replay normalisation (to_text for HTML captures). Reports the four
task gates:
  GATE 1  venue count + per-venue supported/conditional/unknown three-way count (28 fields)
  GATE 2  every claim carries field/value/quote/source_url/source_title/accessed_on/capture;
          captures exist on disk; quoted spans replay (normalised) - zero missing
  GATE 3  schema validation of venues.raw.json (validate_schema.py venue) - PASS or exact errors
  GATE 4  no file outside research/doha/ modified (git status --porcelain)
"""
import html, json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/joe/repo_dev/coe-events"
VALIDATOR = "/home/joe/.hermes/skills/plan-event/scripts/validate_schema.py"

AUDIT_FIELDS = [
    "name", "address", "neighbourhood", "website", "contact_route", "open_status",
    "rooms_available", "capacity_50_seated", "capacity_50_standing", "capacity_basis",
    "min_spend_or_numbers", "published_rates", "packages_included", "deposit_terms",
    "av_screen", "pa_mics", "recording_streaming", "wifi", "power",
    "catering_in_house", "catering_external", "bar_liquor",
    "hire_window", "transit", "step_free_lift", "parking_loading",
    "coordinates", "photos",
]

fails = []


def to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = re.sub(r"[ \t\u00a0]+", " ", raw)
    raw = re.sub(r"\s+", " ", raw)
    return raw.strip()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


vs = json.load(open(os.path.join(BASE, "venues.raw.json")))

# ---- GATE 1: three-way field counts ----------------------------------------
print("GATE1 venue count:", len(vs))
tot = {"supported": 0, "conditional": 0, "unknown": 0}
for r in vs:
    a = r["evidence"].get("field_audit", {})
    notes = r["evidence"].get("field_audit_notes", {})
    missing_fields = [f for f in AUDIT_FIELDS if f not in a]
    extra_fields = [f for f in a if f not in AUDIT_FIELDS]
    counts = {"supported": 0, "conditional": 0, "unknown": 0}
    for f, st in a.items():
        counts[st] = counts.get(st, 0) + 1
        if st in ("conditional", "unknown") and not notes.get(f):
            fails.append(f"{r['name']}.{f}: {st} without an audit note")
    for k in tot:
        tot[k] += counts[k]
    line = (f"  {r['name']}: fields={len(a)} supported={counts['supported']} "
            f"conditional={counts['conditional']} unknown={counts['unknown']}")
    if missing_fields:
        line += f" | MISSING: {missing_fields}"
        fails.append(f"{r['name']}: field_audit missing {missing_fields}")
    if extra_fields:
        line += f" | EXTRA: {extra_fields}"
    print(line)
print("GATE1 totals:", tot)
if len(vs) > 12:
    fails.append(f"venue count {len(vs)} exceeds 12")

# ---- GATE 2: claim completeness + quote containment ------------------------
nclaims = 0
missing = []
for r in vs:
    for c in r["evidence"].get("claims", []):
        nclaims += 1
        for f in ("field", "value", "quote", "source_url", "source_title",
                  "accessed_on", "capture"):
            if not c.get(f):
                missing.append((r["name"], c.get("field", "?"), f"missing {f}"))
        cap = c.get("capture", "")
        p = os.path.join(BASE, cap) if cap else ""
        if not cap or not os.path.exists(p):
            missing.append((r["name"], c.get("field", "?"), f"capture path missing: {cap}"))
            continue
        text = to_text(open(p, encoding="utf-8", errors="replace").read())
        if norm(c["quote"]) not in text:
            missing.append((r["name"], c["field"],
                            f"quote not in capture: {c['quote'][:80]!r}"))
print(f"GATE2 claims: {nclaims} total, {nclaims - len(missing)} complete, {len(missing)} problems")
for m in missing:
    print("  PROBLEM:", m)
    fails.append(f"claim {m}")

# ---- GATE 3: schema validation ---------------------------------------------
p = subprocess.run([sys.executable, VALIDATOR, "venue",
                    os.path.join(BASE, "venues.raw.json")],
                   capture_output=True, text=True)
print("GATE3 validator exit:", p.returncode)
print((p.stdout.strip() or p.stderr.strip())[:2000])
if p.returncode != 0:
    fails.append("validator failed")

# ---- GATE 4: git status scope ----------------------------------------------
g = subprocess.run(["git", "status", "--porcelain"], cwd=REPO,
                   capture_output=True, text=True)
modified_outside = [ln for ln in g.stdout.splitlines()
                    if not ln.startswith("??") and "research/doha/" not in ln]
untracked_doha = [ln for ln in g.stdout.splitlines()
                  if ln.startswith("??") and "research/doha/" in ln]
print("GATE4 modified/staged lines outside research/doha/:", len(modified_outside))
for ln in modified_outside[:20]:
    print("  ", ln)
print("GATE4 untracked research/doha/ entries:", len(untracked_doha))
for ln in untracked_doha[:5]:
    print("  ", ln)
if modified_outside:
    fails.append(f"{len(modified_outside)} modified/staged lines outside research/doha/")

print()
if fails:
    print("FAIL -", len(fails), "problems:")
    for f in fails:
        print("  -", f)
else:
    print("ALL GATES PASS")
sys.exit(1 if fails else 0)