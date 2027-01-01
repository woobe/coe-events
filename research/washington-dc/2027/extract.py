#!/usr/bin/env python3
"""extract.py — text + keyword-context extraction for venue captures. Card t_9c7d056d.
Usage: python3 extract.py <capture-file> [more files...]
Prints plain text and context windows for venue-relevant keywords."""
import re, sys, html as htmlmod

KEYWORDS = [
    r"capacit\w*", r"\d+\s*(?:guests|people|persons|seated|standing)",
    r"seated|standing|reception|theater|theatre|classroom|banquet|cocktail|boardroom",
    r"rate|price|pricing|\$\s?\d[\d,]*|per hour|hourly|daily|day rate|half.day|package|minimum",
    r"deposit|cancel\w*|refund",
    r"\bAV\b|audio.?visual|screen|projector|microphone|\bPA\b|sound system|lighting|stream|record\w*",
    r"wi.?fi|internet",
    r"power|electric|outlet",
    r"cater\w*|food|bar\b|alcohol|beer|liquor|licen[cs]\w*|Beverage|F&B",
    r"access|hire|rent\w*|book\w*|availab\w*|open(?:ing)? hours|close[d]?|vacate|load.in|set.up",
    r"metro|transit|parking|elevator|lift|step.free|ADA|wheelchair|loading",
    r"contact|phone|@\w|events@",
    r"closed|permanently|temporarily|renovat",
    r"square (?:feet|ft)", r"\d,?\d{3}\s*sq",
]
PAT = re.compile("|".join("(?:%s)" % k for k in KEYWORDS), re.I)

def to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = htmlmod.unescape(raw)
    raw = re.sub(r"[ \t\u00a0]+", " ", raw)
    return re.sub(r"\s+", " ", raw).strip()

def pdf_text(path):
    from pypdf import PdfReader
    r = PdfReader(path)
    return "\n".join((p.extract_text() or "") for p in r.pages)

def windows(text, limit=60, width=170):
    out, seen, n = [], set(), 0
    for m in PAT.finditer(text):
        a, b = max(0, m.start() - width), min(len(text), m.end() + width)
        key = (a // 60, b // 60)
        if key in seen:
            continue
        seen.add(key)
        out.append(text[a:b].strip())
        n += 1
        if n >= limit:
            break
    return out

def main():
    for path in sys.argv[1:]:
        print("=" * 20, path)
        try:
            raw = open(path, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print("READ FAIL", e)
            continue
        if path.lower().endswith(".pdf") or raw[:5] == "%PDF-":
            try:
                text = pdf_text(path)
            except Exception as e:
                print("PDF FAIL", type(e).__name__, e)
                continue
        else:
            text = to_text(raw)
        print("TEXTLEN", len(text))
        for w in windows(text):
            print("---", w)

if __name__ == "__main__":
    main()