#!/usr/bin/env python3
"""GENEVA V2 gate 2: every field_coverage claim carries source_url + accessed_on + quoted_span +
capture path that exists on disk, and the quote is contained verbatim (normalised) in the capture.
Unknown cells must carry a verification question. Run from anywhere; exit 0 = PASS."""
import json, os, re, sys

BASE = os.path.expanduser("~/repo_dev/coe-events/research/geneva/2027")
recs = json.load(open(os.path.join(BASE, "venues.raw.json"), encoding="utf-8"))

def norm(s):
    s = s.replace("\u00a0", " ").replace("\u202f", " ")
    s = s.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", s).strip()

KINDS = {"availability", "screen", "wifi", "room_assignment", "booking_terms", "final_quote",
         "cost_unknown", "event_window", "cost", "capacity", "location", "source_support",
         "accessibility", "other_material"}

fails = []
checked = 0
for i, r in enumerate(recs):
    name = r.get("name", f"[{i}]")
    fc = (r.get("evidence") or {}).get("field_coverage") or {}
    for field, cell in fc.items():
        status = cell.get("status")
        checked += 1
        if status in ("supported", "conditional"):
            for req in ("source_url", "accessed_on", "quote", "capture"):
                if not cell.get(req):
                    fails.append(f"{name}: field '{field}' ({status}) missing {req}")
            cap = cell.get("capture")
            if cap:
                p = os.path.join(BASE, cap)
                if not os.path.exists(p):
                    fails.append(f"{name}: field '{field}' capture missing on disk: {cap}")
                else:
                    text = norm(open(p, encoding="utf-8", errors="replace").read())
                    if norm(cell.get("quote", "")) not in text:
                        fails.append(f"{name}: field '{field}' quote NOT in capture {cap}: {cell.get('quote','')[:80]!r}")
            if not str(cell.get("source_url", "")).startswith(("http://", "https://")):
                fails.append(f"{name}: field '{field}' bad source_url")
        elif status == "unknown":
            if not cell.get("question"):
                fails.append(f"{name}: field '{field}' unknown without a verification question")
        else:
            fails.append(f"{name}: field '{field}' bad status {status!r}")
    # schema-parallel checks
    q = r.get("verification_questions") or []
    k = r.get("verification_question_kinds") or []
    if len(q) != len(k):
        fails.append(f"{name}: questions({len(q)}) vs kinds({len(k)}) length mismatch")
    bad = [x for x in k if x not in KINDS]
    if bad:
        fails.append(f"{name}: kinds not in enum: {bad}")
    if q and r.get("needs_human_verify") is not True:
        fails.append(f"{name}: questions present but needs_human_verify not true")
    if r.get("latitude") is not None:
        geo = (r.get("evidence") or {}).get("geo")
        if not isinstance(geo, str) or not geo.startswith(("http://", "https://")):
            fails.append(f"{name}: non-null coordinates without claim-bearing evidence.geo URL")
    ew = r.get("event_window_evidence")
    if ew is not None:
        if set(ew.keys()) != {"url", "title", "accessed_on", "claim"}:
            fails.append(f"{name}: event_window_evidence keys {sorted(ew.keys())}")
        elif not str(ew.get("url", "")).startswith(("http://", "https://")):
            fails.append(f"{name}: event_window_evidence url not HTTP(S)")

print(f"GATE2 claims checked: {checked}")
if fails:
    print("GATE2: FAIL —", len(fails), "problems")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("GATE2: PASS — zero missing (every supported/conditional claim has source_url + accessed_on + quoted_span + existing capture path; every unknown carries a question; kinds parallel and in enum; coordinates carry evidence.geo)")
sys.exit(0)