#!/usr/bin/env python3
"""Gate checks for the Doha 2027 events folder (card t_ceb7d20a).
Run from research/doha/2027/. Mirrors the DC R1 _gates.py shape, plus
quote replay against the raw captures and the manifest==disk completeness gate.
"""
import json, os, re, html, sys
from collections import Counter

fails = []
ev = json.load(open("events.json"))
cc = json.load(open("calendar_conflicts.json"))
ci = json.load(open("city_input.json"))
man = json.load(open("captures/MANIFEST.json"))

def to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    raw = re.sub(r"[ \t\u00a0]+", " ", raw)
    raw = re.sub(r"\s+", " ", raw)
    return raw.strip()

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

# Gate 1: counts by relevance class + excluded count with one-line reasons
kinds = Counter(e["kind"] for e in ev["events"])
rels = Counter(e["relevance_class"] for e in ev["events"])
print("GATE1 included:", len(ev["events"]), "| by kind:", dict(kinds), "| by relevance:", dict(rels))
print("GATE1 excluded candidates:", len(ev["excluded_candidates"]),
      "(city_input.excluded_candidates_count =", ci["excluded_candidates_count"], ")")
if len(ev["excluded_candidates"]) != ci["excluded_candidates_count"]:
    fails.append("excluded count mismatch between events.json and city_input.json")
for x in ev["excluded_candidates"]:
    if not x.get("reason") or len(x["reason"].splitlines()) > 1:
        fails.append(f"excluded '{x.get('name','?')}': reason missing or not one line")
    if not x.get("name") or not x.get("listed_dates"):
        fails.append(f"excluded entry incomplete: {x.get('name','?')}")

# Gate 2: every event has source_url + accessed_on + quoted spans that replay
REQ_EV = ["event_id", "event_name", "start_date", "end_date", "venue",
          "relevance_class", "kind", "source_url", "source_title",
          "accessed_on", "class_support"]
quote_total = 0
for e in ev["events"]:
    for f in REQ_EV:
        if not e.get(f):
            fails.append(f"{e.get('event_id','?')}: missing {f}")
    if e.get("accessed_on") != "2026-12-12":
        fails.append(f"{e.get('event_id','?')}: accessed_on != 2026-12-12")
    if not re.match(r"^20\d\d-\d\d-\d\d$", e.get("start_date", "")):
        fails.append(f"{e.get('event_id','?')}: start_date not ISO")
    qs = e.get("quoted_spans") or []
    if not qs:
        fails.append(f"{e['event_id']}: no quoted_spans")
    for q in qs:
        quote_total += 1
        if not q.get("quote"):
            fails.append(f"{e['event_id']}: empty quote in {q.get('capture')}")
            continue
        path = q.get("capture", "")
        if not os.path.exists(path):
            fails.append(f"{e['event_id']}: capture path missing on disk: {path}")
            continue
        raw = open(path, encoding="utf-8", errors="replace").read()
        if q.get("mode") == "raw":
            ok = q["quote"] in raw
        else:
            ok = norm(q["quote"]) in to_text(raw)
        if not ok:
            fails.append(f"{e['event_id']}: quote does not replay in {path}: {q['quote'][:70]!r}")
    if not e.get("verification_questions"):
        fails.append(f"{e['event_id']}: no verification_questions")
    if e.get("needs_human_verify") is not True:
        fails.append(f"{e['event_id']}: needs_human_verify not true")
print("GATE2 quotes replayed:", quote_total, "across", len(ev["events"]), "events")

# Gate 3 (local half): calendar_conflicts.json schema-2.4 field presence
REQ_CC = ["event_name", "city_slug", "start_date", "end_date", "kind", "relevance",
          "conflict_severity", "source_url", "source_title", "accessed_on",
          "needs_human_verify", "verification_questions", "evidence"]
for r in cc:
    for f in REQ_CC:
        if f not in r:
            fails.append(f"calendar_conflict '{r.get('event_name','?')}': missing {f}")
    if r.get("kind") == "major_other" and (r.get("relevance") != "other" or r.get("conflict_severity") != "none"):
        fails.append(f"{r['event_name']}: major_other must carry relevance=other and severity=none")
    if r.get("kind") == "related" and r.get("relevance") == "other":
        fails.append(f"{r['event_name']}: related must not carry relevance=other")
    ev_ = r.get("evidence", {})
    if not ev_.get("observed_facts") or not ev_.get("inference"):
        fails.append(f"{r['event_name']}: evidence.observed_facts/inference missing")
    if r.get("city_slug") != "doha-qa":
        fails.append(f"{r['event_name']}: city_slug != doha-qa")
if len(cc) != len(ev["events"]):
    fails.append("calendar_conflicts record count != events count")
# city_input consistency with events.json
ci_ids = [(x["event_id"], x["start_date"], x["end_date"], x["kind"], x["relevance_class"]) for x in ci["events"]]
ev_ids = [(e["event_id"], e["start_date"], e["end_date"], e["kind"], e["relevance_class"]) for e in ev["events"]]
if ci_ids != ev_ids:
    fails.append("city_input.events list does not match events.json (id/date/kind/class)")
for key in ("budget_usd", "city_name", "city_slug", "country", "currency", "timezone",
            "date_window", "event_duration_hours", "metro_radius_km", "metro_radius_note",
            "target_attendance", "target_date", "research_completed_on", "workflow_phase",
            "currency_assumptions", "holiday_and_school_context_note", "excluded_candidates_count",
            "conflicts_summary", "gap_disclosure", "open_questions", "recommendation"):
    if key not in ci:
        fails.append(f"city_input missing {key}")
if ci.get("currency") != "QAR" or ci.get("timezone") != "Asia/Qatar":
    fails.append("city_input currency/timezone wrong")
if ci.get("date_window") != "2027-01-01 to 2027-12-31":
    fails.append("city_input date_window wrong")
if ci.get("target_attendance") != 50:
    fails.append("city_input target_attendance != 50")
print("GATE3 calendar_conflicts records:", len(cc), "| city_input keys checked")

# Gate 4: manifest==disk completeness
import hashlib
disk = {}
for dirpath, dirnames, filenames in os.walk("captures"):
    for fn in filenames:
        p = os.path.join(dirpath, fn)
        rel = os.path.relpath(p, "captures")
        if rel == "MANIFEST.json":
            continue
        disk[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
missing = set(disk) - set(man["files"])
extra = set(man["files"]) - set(disk)
mismatch = [k for k in disk if k in man["files"] and disk[k] != man["files"][k]]
if missing:
    fails.append(f"manifest missing files: {sorted(missing)[:5]}")
if extra:
    fails.append(f"manifest lists files not on disk: {sorted(extra)[:5]}")
if mismatch:
    fails.append(f"manifest sha mismatch: {mismatch[:5]}")
# every quoted capture is indexed
quoted = {q["capture"] for e in ev["events"] for q in e.get("quoted_spans", [])}
unindexed = {c for c in quoted if os.path.relpath(c, "captures") not in man["files"]}
if unindexed:
    fails.append(f"quoted captures not in manifest: {sorted(unindexed)}")
print("GATE4 manifest files:", len(man["files"]), "| disk files:", len(disk), "| quoted captures indexed:", len(quoted) - len(unindexed))

# Gap disclosure presence
gd = ev.get("gap_disclosure", {})
for f in ("searched_on", "period_gaps", "blocked_sources"):
    if f not in gd:
        fails.append(f"gap_disclosure missing {f}")
print("GAP period_gaps:", len(gd.get("period_gaps", {})), "| blocked_sources:", len(gd.get("blocked_sources", [])))

print()
if fails:
    print("FAIL —", len(fails), "problems:")
    for f in fails:
        print("  -", f)
else:
    print("ALL GATES PASS")
sys.exit(1 if fails else 0)
