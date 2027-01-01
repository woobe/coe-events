#!/usr/bin/env python3
"""Extract candidate image URLs per venue from all captures (card t_ac57226c).
Scans .html (img src / og:image / link href images) and _jina.txt (markdown
image links). Prints per-venue candidate lists for curation. Run from
research/doha/2027/."""
import os, re

root = "captures/venues"
pat_html = re.compile(r'(?:src|href|content)="(https?://[^"]+\.(?:jpg|jpeg|png|webp)(?:\?[^"]*)?)"', re.I)
pat_og = re.compile(r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', re.I)
pat_md = re.compile(r'!\[[^\]]*\]\((https?://[^)\s]+\.(?:jpg|jpeg|png|webp)(?:\?[^)\s]*)?)\)', re.I)

for slugdir in sorted(os.listdir(root)):
    d = os.path.join(root, slugdir)
    if not os.path.isdir(d):
        continue
    print(f"== {slugdir} ==")
    seen = set()
    for fn in sorted(os.listdir(d)):
        p = os.path.join(d, fn)
        if fn.endswith(".html"):
            raw = open(p, encoding="utf-8", errors="replace").read()
            urls = set(pat_html.findall(raw)) | set(pat_og.findall(raw))
        elif fn.endswith(".txt") and ("jina" in fn or "jina" in p):
            raw = open(p, encoding="utf-8", errors="replace").read()
            urls = set(pat_md.findall(raw))
        else:
            continue
        for u in sorted(urls):
            if u in seen:
                continue
            seen.add(u)
            print(f"  {fn}: {u[:130]}")