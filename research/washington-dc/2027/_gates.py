#!/usr/bin/env python3
"""Gate checks for the Washington DC 2027 events folder (card t_1b5c0833).
Run from research/washington-dc/2027/. Mirrors the RIO R1 _gates.py shape,
plus quote replay against the captures."""
import json, os, re, html, sys
from collections import Counter

fails = []
ev = json.load(open("events.json"))
cc = json.load(open("calendar_conflicts.json"))
ci = json.load(open("city_input.json"))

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

# Gate 2: every event has source_url + accessed_on + quoted spans that replay
for e in ev["events"]:
    for f in ("event_id", "event_name", "start_date", "end_date", "venue",
              "relevance_class", "kind", "source_url", "source_title",
              "accessed_on", "class_support"):
        if not e.get(f):
            fails.append(f"{e.get('event_id','?')}: missing {f}")
    qs = e.get("quoted_spans") or []
    if not qs:
        fails.append(f"{e['event_id']}: no quoted_spans")
    for q in qs:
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

# Gate 3 (local half): calendar_conflicts.json schema-2.4 field presence
REQ = ["event_name", "city_slug", "start_date", "end_date", "kind", "relevance",
       "conflict_severity", "source_url", "source_title", "accessed_on",
       "needs_human_verify", "verification_questions", "evidence"]
for r in cc:
    for f in REQ:
        if f not in r:
            fails.append(f"calendar_conflict '{r.get('event_name','?')}': missing {f}")
    if r.get("kind") == "major_other" and (r.get("relevance") != "other" or r.get("conflict_severity") != "none"):
        fails.append(f"{r['event_name']}: major_other must carry relevance=other and severity=none")
    if r.get("kind") == "related" and r.get("relevance") == "other":
        fails.append(f"{r['event_name']}: related must not carry relevance=other")
    ev_ = r.get("evidence", {})
    if not ev_.get("observed_facts") or not ev_.get("inference"):
        fails.append(f"{r['event_name']}: evidence.observed_facts/inference missing")
if len(cc) != len(ev["events"]):
    fails.append("calendar_conflicts record count != events count")

# Gate 4 (local half): city_input required brief fields
for f in ("city_slug", "city_name", "country", "currency", "timezone", "date_window",
          "metro_radius_km", "target_attendance", "events", "conflicts_summary",
          "gap_disclosure", "open_questions", "recommendation"):
    if f not in ci:
        fails.append(f"city_input: missing {f}")
assert ci["date_window"] == "2027-01-01 to 2027-12-31"
assert ci["timezone"] == "America/New_York" and ci["currency"] == "USD"
assert ci["city_slug"] == "washington-dc-us"
assert len(ci["events"]) == len(ev["events"]), "city_input/events list length mismatch"

print("GATE2 field + quote replay checks:", "PASS (0 missing)" if not fails else f"FAIL ({len(fails)})")
for f in fails:
    print("  -", f)
sys.exit(1 if fails else 0)