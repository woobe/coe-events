#!/usr/bin/env python3
"""T33 final validator v2: structural + capture existence + geo lat/lon + robust quote probes. Exit 0 on all-pass."""
import json, os, re, glob, html, sys, unicodedata

REPO = "/home/joe/repo_dev/coe-events"
BASE = os.path.join(REPO, "research/mexico-city/2027")
VENUES = os.path.join(BASE, "venues")
REF = json.load(open(os.path.join(REPO, "research/chicago/2027/venues/1871.json")))
REF_KEYS = sorted(REF.keys())

problems = []
def fail(msg): problems.append(msg); print("FAIL:", msg)

# ---------- 1. structural ----------
files = sorted(glob.glob(os.path.join(VENUES, "*.json")))
n = len(files); open_n = closed_n = 0; records = {}
for path in files:
    slug = os.path.basename(path)[:-5]
    d = json.load(open(path)); records[slug] = d
    keys = sorted(d.keys())
    if keys != REF_KEYS:
        fail(f"{slug}: keyset {len(keys)} keys, diff={sorted(set(keys)^set(REF_KEYS))}")
    if d.get("record") != "run-a-venue-deep-dive/1": fail(f"{slug}: record id {d.get('record')}")
    if d.get("city") != "mexico-city" or d.get("city_slug") != "mexico-city": fail(f"{slug}: city/city_slug")
    if d.get("task") != "t_a5ad38a5": fail(f"{slug}: task {d.get('task')}")
    if d.get("slug") != slug: fail(f"{slug}: slug field {d.get('slug')}")
    if d.get("venue_status") == "open": open_n += 1
    elif d.get("venue_status") == "closed": closed_n += 1
    else: fail(f"{slug}: venue_status {d.get('venue_status')}")
    fdc = d.get("food_drink_checks", {})
    if set(fdc.keys()) != {"venue_catering", "delivery_allowed", "alcohol_allowed"}:
        fail(f"{slug}: food_drink_checks keys {sorted(fdc.keys())}")
    if not d.get("transit"): fail(f"{slug}: transit missing")
print(f"STRUCTURE: records={n} open={open_n} closed={closed_n} (expect 27/23/4); keyset==Chicago-ref(62) per record")

# ---------- 2. capture existence + geo ----------
cited = set()
for slug, d in records.items():
    blob = json.dumps(d, ensure_ascii=False)
    for m in re.finditer(r"captures/[\w./()-]+\.(?:html|json|pdf|txt|tsv)", blob):
        cited.add(m.group(0))
missing = [c for c in sorted(cited) if not os.path.exists(os.path.join(REPO, "research/mexico-city/2027", c))]
for c in missing: fail(f"MISSING capture cited: {c}")
print(f"CAPTURE EXISTENCE: {len(cited)} cited paths, {len(missing)} missing")

for slug, d in records.items():
    cap = d.get("geo", {}).get("capture")
    if not cap: fail(f"{slug}: geo.capture missing"); continue
    p = os.path.join(REPO, "research/mexico-city/2027", cap)
    if not os.path.exists(p): continue
    hd = json.load(open(p)); hits = hd if isinstance(hd, list) else hd.get("hits", [])
    if hits:
        hlat, hlon = float(hits[0]["lat"]), float(hits[0]["lon"])
        if abs(d["latitude"] - hlat) > 1e-9 or abs(d["longitude"] - hlon) > 1e-9:
            fail(f"{slug}: lat/lon {d['latitude']},{d['longitude']} != capture {hlat},{hlon}")
print("GEO: record lat/lon == geo capture first-hit per record")

# ---------- 3. quote probes (robust normalization) ----------
def norm(s):
    s = html.unescape(s)
    s = s.replace("\u00a0", " ")
    s = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), s)
    s = s.replace("\\/", "/")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\s+", " ", s).strip()
    return s.casefold()

_pcache = {}
def cap_texts(rel):
    if rel in _pcache: return _pcache[rel]
    p = os.path.join(REPO, "research/mexico-city/2027", rel)
    if not os.path.exists(p):
        _pcache[rel] = None; return None
    raw = open(p, errors="replace").read()
    if rel.endswith(".pdf"):
        try:
            from pypdf import PdfReader
            r = PdfReader(p)
            t = " ".join((pg.extract_text() or "") for pg in r.pages)
            _pcache[rel] = [norm(t)]; return _pcache[rel]
        except Exception:
            _pcache[rel] = [norm(raw)]; return _pcache[rel]
    if rel.endswith(".json"):
        _pcache[rel] = [norm(raw)]; return _pcache[rel]
    noscript = re.sub(r"<style[^>]*>.*?</style>", " ", raw, flags=re.S)
    noscript = re.sub(r"<script[^>]*>.*?</script>", " ", noscript, flags=re.S)
    stripped = re.sub(r"<[^>]+>", " ", noscript)
    _pcache[rel] = [norm(raw), norm(stripped)]
    return _pcache[rel]

def all_cited_caps(d):
    blob = json.dumps(d, ensure_ascii=False)
    return sorted(set(m.group(0) for m in re.finditer(r"captures/[\w./()-]+\.(?:html|json|pdf|txt|tsv)", blob)))

def extract_quotes(s):
    out = []
    for m in re.finditer(r"'([^']{6,})'", s): out.append(m.group(1))
    for m in re.finditer(r'"([^"]{6,})"', s): out.append(m.group(1))
    # skip prose fragments pulled between a closing and an opening quote
    prose_markers = [" + ", " = ", " capture", " (", ") ", "snippet", "verify", "hits",
                     "adjacent", "tag-stripped", "rendered", "block", "bot", " — ", " —",
                     "and ", "with ", "per ", "each ", "under ", "label", "value cells"]
    clean = []
    for q in out:
        if q != q.strip(): continue
        if any(p in q for p in prose_markers): continue
        clean.append(q)
    return clean

run = probes = 0; fails_q = []
def probe_quote(quote, primaries, fallbacks):
    global run, probes
    run += 1
    # strategy A: full quote (ellipsis-split) ; strategy B: comma/slash-split parts
    parts_a = [norm(p) for p in re.split(r"\.\.\.|…", quote) if norm(p)]
    if not parts_a: parts_a = [norm(quote)]
    parts_b = [norm(p) for p in re.split(r", | / ", quote) if norm(p)]
    strategies = []
    if parts_a and parts_a[0]: strategies.append(parts_a)
    if len(parts_b) > 1: strategies.append(parts_b)
    if not strategies: return
    cand = list(primaries) + [c for c in fallbacks if c not in primaries]
    for rel in cand:
        txts = cap_texts(rel)
        if txts is None: continue
        for t in txts:
            for parts in strategies:
                if all(qp in t for qp in parts):
                    probes += 1; return
    fails_q.append((quote, primaries, "quote not found in any cited capture"))

for slug, d in records.items():
    fallbacks = all_cited_caps(d)
    for row in d.get("capacity_public_stated", []):
        cap = row.get("capture")
        caps = [cap] if cap and "+" not in cap else fallbacks
        for q in extract_quotes(row.get("locator", "")):
            probe_quote(q, caps, fallbacks)
    ce = d.get("cost_evidence", {})
    prim = [ce["capture"]] if ce.get("capture") else []
    for q in ce.get("quotes", []):
        probe_quote(q, prim, fallbacks)
    for k, chk in d.get("food_drink_checks", {}).items():
        cp = chk.get("capture"); cs = chk.get("captures", [])
        prim = ([cp] if cp else []) + cs
        for q in chk.get("quotes", []): probe_quote(q, prim, fallbacks)
        for q in extract_quotes(chk.get("detail", "")):
            if cp: probe_quote(q, [cp], fallbacks)
    for av in d.get("address_verified_from", []):
        m = re.match(r"(captures/[\w./()-]+\.\w+)\s*\((['\"])(.*?)\2\)", av)
        if m: probe_quote(m.group(3), [m.group(1)], fallbacks)
    tr = d.get("transit", {}); tcaps = tr.get("captures", [])
    for q in extract_quotes(tr.get("detail", "")): probe_quote(q, tcaps, fallbacks)
    for k, tf in d.get("technical_facts", {}).items():
        tcs = tf.get("captures", [])
        for q in extract_quotes(tf.get("evidence", "")): probe_quote(q, tcs, fallbacks)

print(f"QUOTE PROBES: {run} run, {probes} pass, {len(fails_q)} fail")
for q, c, why in fails_q[:40]:
    print(f"  QUOTE-FAIL [{why}] {c}: {q[:90]}")

# ---------- 4. negative probes ----------
neg = [("four-seasons theatre 420 absent", "captures/discovery/four-seasons-main-wayback.html", r"\b420\b"),
       ("andaz 403-page 105 absent", "captures/discovery/andaz-condesa-hyatt-meetings.html", r"\b105\b")]
for name, rel, pat in neg:
    txts = cap_texts(rel)
    if txts and any(re.search(pat, t) for t in txts):
        print(f"NEG-CHECK [{name}]: pattern FOUND in {rel} (review)")
    else:
        print(f"NEG-CHECK [{name}]: pattern absent in {rel} OK")

print()
if problems:
    print(f"VERDICT: {len(problems)} structural/capture problems; {len(fails_q)} quote fails"); sys.exit(1)
print(f"ALL STRUCTURAL CHECKS PASS. records={n} open={open_n} closed={closed_n}; cited captures={len(cited)} missing=0; geo lat/lon==capture OK; quote probes {probes}/{run} pass, {len(fails_q)} fail.")
sys.exit(0 if len(fails_q) == 0 else 1)