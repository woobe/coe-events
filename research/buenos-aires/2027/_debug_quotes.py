#!/usr/bin/env python3
"""Debug: locate why each failing quote does not match its capture."""
import html
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent

def norm(text):
    return re.sub(r"\s+", " ", text).strip()

def strip_html(raw):
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    return html.unescape(raw)

events = json.loads((BASE / "events.json").read_text(encoding="utf-8"))
for ev in events["events"]:
    for span in ev.get("quoted_spans", []):
        cap = BASE / span["capture"]
        text = norm(strip_html(cap.read_text(encoding="utf-8", errors="replace")))
        q = norm(span["quote"])
        if q in text:
            continue
        # find longest prefix of q that appears in text
        lo, hi = 0, len(q)
        best = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if q[:mid] in text:
                best = mid
                lo = mid + 1
            else:
                hi = mid - 1
        pos = text.find(q[:best]) if best else -1
        print(f"--- {ev['event_id']} :: {span['capture']}")
        print(f"  quote[:{best}] ok; diverges at: {q[best:best+60]!r}")
        if pos >= 0:
            print(f"  capture context: ...{text[max(0,pos+best-40):pos+best+80]!r}...")