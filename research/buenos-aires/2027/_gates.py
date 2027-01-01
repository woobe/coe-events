#!/usr/bin/env python3
"""_gates.py — BUENOS AIRES R1 (card t_9d0cd08f) evidence gates.

Gate 2: every event in events.json carries source_url + accessed_on +
quoted_spans (each with a capture path that exists on disk); zero missing.
Quote fidelity: every quoted span is replayed against its capture with
HTML tags stripped, entities unescaped and whitespace runs folded to single
spaces on both sides (Manila/Rio containment rule).
Gate 1: counts by relevance class + excluded-candidate count.
Consistency: city_input.json event list matches events.json (ids, dates,
classes, kinds) and calendar_conflicts.json covers exactly the included set.
"""
import html
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
FAILS = []


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_html(raw: str) -> str:
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    return html.unescape(raw)


def text_pool(raw: str) -> str:
    """Matched text pool: tag-stripped visible text + the capture's published
    meta/OG content attributes (organiser-published description text lives in
    <meta content="..."> on JS-rendered sites and is part of the live source)."""
    base = norm(strip_html(raw))
    attrs = " ".join(re.findall(r'content="([^"]*)"', raw))
    return norm(base + " " + attrs)


def main() -> int:
    events = json.loads((BASE / "events.json").read_text(encoding="utf-8"))
    city_input = json.loads((BASE / "city_input.json").read_text(encoding="utf-8"))
    conflicts = json.loads((BASE / "calendar_conflicts.json").read_text(encoding="utf-8"))

    # ---- Gate 2: field completeness + capture existence + quote fidelity
    checked_quotes = 0
    for ev in events["events"]:
        eid = ev.get("event_id", "?")
        for field in ("source_url", "accessed_on"):
            if not ev.get(field):
                FAILS.append(f"{eid}: missing {field}")
        spans = ev.get("quoted_spans") or []
        if not spans:
            FAILS.append(f"{eid}: no quoted_spans")
        for span in spans:
            capture_rel = span.get("capture")
            quote = span.get("quote")
            if not capture_rel or not quote:
                FAILS.append(f"{eid}: span missing capture or quote")
                continue
            cap = BASE / capture_rel
            if not cap.exists():
                FAILS.append(f"{eid}: capture file missing on disk: {capture_rel}")
                continue
            text = text_pool(cap.read_text(encoding="utf-8", errors="replace"))
            if norm(quote) not in text:
                FAILS.append(f"{eid}: quote NOT contained in {capture_rel}: {quote[:80]!r}")
            checked_quotes += 1
        for field in ("venue", "relevance_class", "kind", "start_date", "end_date",
                      "class_support", "needs_human_verify"):
            if field not in ev:
                FAILS.append(f"{eid}: missing {field}")
        if ev["kind"] == "related" and ev["relevance_class"] not in ("ai", "ml", "data_science", "web3", "crypto", "fintech", "quant", "deai", "agent"):
            FAILS.append(f"{eid}: related record with relevance {ev['relevance_class']!r}")
        if ev["kind"] == "major_other" and ev["relevance_class"] != "other":
            FAILS.append(f"{eid}: major_other record must carry relevance 'other'")

    # ---- Gate 1: class counts
    classes = {}
    for ev in events["events"]:
        key = (ev["kind"], ev["relevance_class"])
        classes[key] = classes.get(key, 0) + 1
    excluded = events.get("excluded_candidates") or []
    print("GATE 1 — events by relevance class:")
    for (kind, rel), n in sorted(classes.items()):
        print(f"  kind={kind} relevance={rel}: {n}")
    print(f"  TOTAL included: {len(events['events'])}")
    print(f"  excluded_candidates: {len(excluded)}")
    for entry in excluded:
        if not entry.get("reason"):
            FAILS.append(f"excluded candidate without reason: {entry.get('candidate', '?')[:60]}")

    # ---- Consistency: city_input vs events.json
    ci = {e["event_id"]: e for e in city_input["events"]}
    evs = {e["event_id"]: e for e in events["events"]}
    if set(ci) != set(evs):
        FAILS.append(f"city_input/events id mismatch: {set(ci) ^ set(evs)}")
    for eid in sorted(set(ci) & set(evs)):
        for field in ("event_name", "start_date", "end_date", "relevance_class", "kind"):
            if ci[eid].get(field) != evs[eid].get(field):
                FAILS.append(f"{eid}: city_input.{field} != events.{field}")
    if city_input.get("excluded_candidates_count") != len(excluded):
        FAILS.append("excluded_candidates_count != len(excluded_candidates)")

    # ---- Consistency: calendar_conflicts covers exactly the included set
    cc_names = {(c["event_name"], c["start_date"], c["end_date"]) for c in conflicts}
    ev_triples = {(e["event_name"], e["start_date"], e["end_date"]) for e in events["events"]}
    if cc_names != ev_triples:
        FAILS.append(f"calendar_conflicts mismatch: {cc_names ^ ev_triples}")
    for c in conflicts:
        if c["city_slug"] != city_input["city_slug"]:
            FAILS.append(f"{c['event_name'][:40]}: city_slug mismatch")
        if c["kind"] == "major_other" and c["conflict_severity"] != "none":
            FAILS.append(f"{c['event_name'][:40]}: major_other severity must be none")
        if c["kind"] == "related" and c["relevance"] == "other":
            FAILS.append(f"{c['event_name'][:40]}: related relevance must not be other")
        ev = c.get("evidence") or {}
        if not ev.get("observed_facts"):
            FAILS.append(f"{c['event_name'][:40]}: empty evidence.observed_facts")

    # ---- Window check: all dates inside 2027
    for e in events["events"]:
        for field in ("start_date", "end_date"):
            if not (e[field].startswith("2027-")):
                FAILS.append(f"{e['event_id']}: {field} outside 2027 window: {e[field]}")
        if e["end_date"] < e["start_date"]:
            FAILS.append(f"{e['event_id']}: end_date before start_date")

    print(f"Quote fidelity: {checked_quotes} quoted spans replayed against captures "
          "(tag-stripped visible text + meta/OG content attribute pool).")
    print(f"Files checked: events.json, city_input.json, calendar_conflicts.json, captures/.")
    if FAILS:
        print(f"\nGATE RESULT: FAIL ({len(FAILS)} problems)")
        for f in FAILS:
            print("  -", f)
        return 1
    print("\nGATE RESULT: PASS — zero missing fields, all quotes contained, counts consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())