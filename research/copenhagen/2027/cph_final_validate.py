"""cph_final_validate.py — structural gate for the Copenhagen R1 bundle (62-key + capture-existence + prose counts)."""
import json, os, glob, hashlib

BASE = "/home/joe/repo_dev/coe-events/research/copenhagen/2027"
errors = []
def err(m): errors.append(m); print("ERR:", m)

# --- venue records ---
recs = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(BASE, "venues", "*.json")))]
print("venue records:", len(recs))
REF = sorted(recs[0].keys())
ref_n = len(REF)
print("reference keyset size:", ref_n)
open_recs = [r for r in recs if r.get("venue_status") == "open"]
closed_recs = [r for r in recs if r.get("venue_status") == "closed"]
print("open:", len(open_recs), "closed:", len(closed_recs))

cited_captures = set()
for r in recs:
    keys = sorted(r.keys())
    if len(keys) != ref_n or keys != REF:
        err(f"{r['slug']}: keyset != reference ({len(keys)} vs {ref_n})")
    if r.get("record") != "run-a-venue-deep-dive/1": err(f"{r['slug']}: record id")
    if r.get("city") != "copenhagen-dk": err(f"{r['slug']}: city")
    if not r.get("slug") or not r.get("name"): err(f"{r['slug']}: slug/name")
    fd = r.get("food_drink_checks", {})
    for k in ("venue_catering", "delivery_allowed", "alcohol_allowed"):
        if k not in fd: err(f"{r['slug']}: food_drink_checks.{k} missing")
    if "transit" not in r: err(f"{r['slug']}: transit missing")
    # coordinate derivation
    geo = r.get("geo", {})
    if r.get("latitude") != geo.get("lat") or r.get("longitude") != geo.get("lon"):
        err(f"{r['slug']}: top-level lat/lon != geo.lat/lon")
    if r.get("venue_status") == "closed":
        if not r.get("closing_time"): err(f"{r['slug']}: closed row missing closing_time")
    else:
        if not r.get("address_verified_from"): err(f"{r['slug']}: open row missing address_verified_from")
        if not r.get("candidate_source"): err(f"{r['slug']}: open row missing candidate_source")
    # collect every cited captures/... path
    def walk(o):
        if isinstance(o, str):
            for tok in o.replace(";", " ").split():
                tok = tok.strip(".,()[]'\"")
                if tok.startswith("captures/"): cited_captures.add(tok)
        elif isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(r)

# --- capture existence ---
missing = [c for c in sorted(cited_captures) if not os.path.exists(os.path.join(BASE, c))]
print("cited capture paths:", len(cited_captures), "| missing:", len(missing))
for m in missing: err(f"missing capture: {m}")

# --- venues.raw.json flat ---
flat = json.load(open(os.path.join(BASE, "venues.raw.json")))
print("venues.raw.json flat rows:", len(flat))
if len(flat) != len(recs): err("venues.raw.json row count != venue records")
for it in flat:
    if it.get("evidence", {}).get("geo") and not str(it["evidence"]["geo"]).startswith("http"):
        err(f"{it['name']}: evidence.geo not HTTP(S)")

# --- closed json ---
cj = json.load(open(os.path.join(BASE, "venues.closed.json")))
print("venues.closed.json venues:", len(cj["venues"]))
if len(cj["venues"]) != len(closed_recs): err("venues.closed.json count != closed records")

# --- candidates ---
cand = json.load(open(os.path.join(BASE, "candidates.json")))
print("candidates.json candidate_count:", cand["candidate_count"], "| len:", len(cand["candidates"]))
if cand["candidate_count"] != len(cand["candidates"]): err("candidates count mismatch")
if len(cand["candidates"]) != len(recs): err("candidates != venue records")

# --- shortlist md5 + tiers ---
sl_path = os.path.join(BASE, "venues.shortlist.json")
md5 = hashlib.md5(open(sl_path, "rb").read()).hexdigest()
sl = json.load(open(sl_path))
tiers = {k: len(sl[k]) for k in ("eligible", "shortlist_ready", "lead")}
print("shortlist md5:", md5, "| tiers:", tiers, "| total:", sum(tiers.values()))
if sum(tiers.values()) != len(recs): err("shortlist total != venue records")

# --- events / communities / holidays / conflicts ---
ev = json.load(open(os.path.join(BASE, "events.json")))
print("events:", len(ev["events"]), "| excluded:", len(ev["excluded_sources"]))
if ev["counts"]["dated_2027_copenhagen_events"] != len(ev["events"]): err("events count mismatch")
com = json.load(open(os.path.join(BASE, "communities.json")))
print("communities:", len(com["communities"]), "| with_contact_routes:", sum(1 for c in com["communities"] if c["contact_routes"]))
if com["counts"]["communities"] != len(com["communities"]): err("communities count mismatch")
hol = json.load(open(os.path.join(BASE, "holiday_2027.json")))
print("holiday school rows:", len(hol["school_break_rows_verbatim"]), "| coverage:", len(hol["coverage_rows"]), "| bare DK public:", hol["counts"]["bare_DK_public_rows"])
if hol["counts"]["school_holiday_rows"] != len(hol["school_break_rows_verbatim"]): err("holiday count mismatch")
cal = json.load(open(os.path.join(BASE, "calendar_conflicts.json")))
print("calendar_conflicts:", len(cal))

# --- FX conversions sanity ---
fx = json.load(open(os.path.join(BASE, "fx_evidence_2026-12-14.json")))
print("FX:", fx["currency_pair"], fx["rate"], fx["date"])
for it in flat:
    if it.get("estimated_cost_usd") is not None:
        print(f"  priced: {it['name']} cost_local={it['cost_local_amount']} {it['cost_local_currency']} -> usd={it['estimated_cost_usd']} rate_unit={it['cost_rate_unit']}")

print("\n=== RESULT:", "PASS" if not errors else f"FAIL ({len(errors)} errors)", "===")
raise SystemExit(0 if not errors else 1)
