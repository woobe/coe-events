#!/usr/bin/env python3
"""Round-2 execution-lens verification for Vilnius R1 fix round.
Checks fix 1 (events.json notes + capture quotes) and reports JSON facts.
Read-only; prints findings; exit 0 always (analysis script)."""
import json, re, sys, hashlib, os

B = os.path.dirname(os.path.abspath(__file__))
fails = []

# ---- Fix 1: AI Summit event note must quote dates=20270414/20270415 ----
ev = json.load(open(os.path.join(B, "events.json")))
events = ev if isinstance(ev, list) else ev.get("events", [])
summit = [e for e in events if "ai-summit" in str(e.get("event_id", "")) or "AI Summit" in str(e.get("event_name", ""))]
if len(summit) != 1:
    fails.append(f"expected 1 AI Summit event, found {len(summit)}")
else:
    e = summit[0]
    notes = e.get("notes", [])
    n0 = notes[0] if notes else ""
    print("=== notes[0] ===")
    print(n0)
    print("=== recorded date fields ===")
    for k in ("start_date", "end_date", "dates"):
        if k in e:
            print(f"{k}: {e[k]}")
    if "20270417" in n0:
        fails.append("notes[0] still contains 20270417")
    if "20270415" not in n0:
        fails.append("notes[0] missing 20270415")
    # conflict statement present?
    low = n0.lower()
    if not ("14" in n0 and ("15" in n0 or "16" in n0)) or ("conflict" not in low and "differ" not in low and "discrepan" not in low and "versus" not in low and "vs" not in low):
        fails.append("notes[0] may not state the source conflict")
    # span still 2027-04-14..16 from ai.lt
    span = json.dumps(e, ensure_ascii=False)
    if "2027-04-14" not in span or "2027-04-16" not in span:
        fails.append("event span 2027-04-14..2027-04-16 not present in record")

# ---- whole-bundle occurrence counts ----
counts = {"20270417": 0, "20270415": 0, "20270414": 0}
for root, _dirs, files in os.walk(B):
    if "/captures" in root or root.endswith("captures"):
        pass
    for fn in files:
        if fn == "_review_verify_fix1.py":
            continue
        p = os.path.join(root, fn)
        try:
            txt = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        for k in counts:
            counts[k] += txt.count(k)
print("=== bundle-wide occurrence counts (all files incl. captures) ===")
print(counts)

# ---- upnext capture: dates= and text= params ----
cap = os.path.join(B, "captures/discovery/upnext-ai-summit-event.html")
html = open(cap, encoding="utf-8", errors="replace").read()
dates_params = re.findall(r"dates=([^&\"'\s<>]+)", html)
text_params = re.findall(r"text=([^&\"'\s<>]+)", html)
print("=== upnext capture dates= values ===", sorted(set(dates_params)))
print("=== upnext capture text= values (first 3) ===", text_params[:3])
print("=== raw '20270415' count in capture ===", html.count("20270415"))
print("=== raw '20270417' count in capture ===", html.count("20270417"))
if "20270415" not in html:
    fails.append("capture does not print 20270415")
if "20270417" in html:
    fails.append("capture prints 20270417 (unexpected)")

# ---- shortlist md5 ----
sl = os.path.join(B, "venues.shortlist.json")
md5 = hashlib.md5(open(sl, "rb").read()).hexdigest()
print("=== venues.shortlist.json md5 ===", md5)
if md5 != "22e711ac79541eacb89b25391e4b919a":
    fails.append(f"shortlist md5 {md5} != declared 22e711ac79541eacb89b25391e4b919a")
slj = json.load(open(sl))
tiers = {}
total = 0
for tname in ("eligible", "shortlist_ready", "lead", "closed"):
    if tname in slj:
        rows = slj[tname] if isinstance(slj[tname], list) else []
        tiers[tname] = len(rows)
        total += len(rows)
print("=== shortlist rows/tiers ===", total, tiers)

print("=== FAILS ===" if fails else "=== ALL FIX-1 CHECKS PASS ===")
for f in fails:
    print("FAIL:", f)
sys.exit(0)
