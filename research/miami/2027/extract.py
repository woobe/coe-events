#!/usr/bin/env python3
"""Minimal HTML->text extractor for captures (stdlib only)."""
import sys, re, html
from pathlib import Path

def strip_html(raw: str) -> str:
    raw = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?is)<!--.*?-->", " ", raw)
    raw = re.sub(r"(?i)<br\s*/?>", "\n", raw)
    raw = re.sub(r"(?i)</(p|div|li|h[1-6]|tr|section|article|td|th)>", "\n", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = html.unescape(raw)
    lines = [re.sub(r"[ \t\r\f\v]+", " ", ln).strip() for ln in raw.split("\n")]
    out, blank = [], False
    for ln in lines:
        if ln:
            out.append(ln); blank = False
        elif not blank:
            out.append(""); blank = True
    return "\n".join(out).strip() + "\n"

for arg in sys.argv[1:]:
    p = Path(arg)
    try:
        txt = strip_html(p.read_text(errors="replace"))
    except Exception as e:
        print(f"{p}: ERROR {e}")
        continue
    p.with_suffix(p.suffix + ".txt").write_text(txt)
    print(f"{p}: {len(txt)} chars")
