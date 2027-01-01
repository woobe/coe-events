#!/usr/bin/env python3
"""T09g step 3: pre-merge checks — reason classes, rights/licence, status codes, manifest cross-check."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

def trunc(v, n=120):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + f"...(+{len(s)-n})"

parts = [load(os.path.join(BASE, f"photo-verdicts.part{i}.json")) for i in range(1, 6)]
man = load(os.path.join(BASE, "captures", "photos", "liveness-manifest.json"))
mrec = {r["idx"]: r for r in man["records"]}

# 1. excluded reason distribution
print("=" * 70)
print("EXCLUDED reason distribution:")
reasons = collections.Counter()
reason_samples = {}
for d in parts:
    for slug, vd in d.items():
        for e in vd.get("excluded", []):
            r = e.get("reason")
            key = r if isinstance(r, str) else str(r)
            reasons[key] += 1
            if key not in reason_samples:
                reason_samples[key] = {"venue": slug, "idx": e.get("idx"), "detail": trunc(e.get("detail"), 100), "url": trunc(e.get("url"), 90)}
for r, c in reasons.most_common():
    print(f"  {c:3d}  {trunc(r, 90)}")
print("samples per reason class:")
for r, s in reason_samples.items():
    print(f"  [{trunc(r, 60)}] -> {s}")

# 2. rights/licence checks on allowed
print("=" * 70)
print("ALLOWED rights/licence checks:")
n_rights_eq_licence = n_empty = 0
rights_lens = []
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            rl = a.get("rights") or ""
            lic = a.get("licence") or ""
            rights_lens.append(len(lic))
            if rl == lic: n_rights_eq_licence += 1
            if not rl.strip() or not lic.strip(): n_empty += 1
print(f"  rights==licence on {n_rights_eq_licence}/108; empty rights or licence: {n_empty}")
print(f"  licence len min={min(rights_lens)} max={max(rights_lens)}")
# any rights string containing 'rights reserved' etc (nuance check)
nuance = []
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            lc = (a.get("licence") or "").casefold().strip()
            if "all rights reserved" in lc or lc in ("all rights reserved", "copyright", "no licence", "unknown"):
                nuance.append((slug, a.get("idx"), trunc(a.get("licence"), 100)))
print(f"  rights-licence nuance hits (bare sentinels / 'all rights reserved' inside): {len(nuance)}")
for x in nuance[:8]:
    print("   ", x)

# 3. http_status_at_verdict distribution on allowed + verified flag
print("=" * 70)
print("ALLOWED status/verified checks:")
hs = collections.Counter()
vs = collections.Counter()
bad = []
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            hs[str(a.get("http_status_at_verdict"))] += 1
            vs[str(a.get("verified"))] += 1
            if not (isinstance(a.get("http_status_at_verdict"), int) and 200 <= a["http_status_at_verdict"] < 300):
                bad.append((slug, a.get("idx"), a.get("http_status_at_verdict")))
            if a.get("verified") is not True:
                bad.append((slug, a.get("idx"), "verified!=true"))
print("  http_status_at_verdict:", dict(hs))
print("  verified:", dict(vs))
print("  problems:", bad if bad else "none")

# 4. venue_slug consistency: record venue_slug == containing part's venue key
print("=" * 70)
print("VENUE KEY CONSISTENCY:")
mismatch = []
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        for a in vd.get("allowed", []) + vd.get("excluded", []):
            if a.get("venue_slug") != slug:
                mismatch.append((i, slug, a.get("venue_slug"), a.get("idx")))
print("  mismatches:", mismatch if mismatch else "none")
# counts vs list lengths
cnt_bad = []
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        if vd.get("allowed_count") != len(vd.get("allowed", [])):
            cnt_bad.append((i, slug, "allowed_count", vd.get("allowed_count"), len(vd.get("allowed", []))))
        if vd.get("excluded_count") != len(vd.get("excluded", [])):
            cnt_bad.append((i, slug, "excluded_count", vd.get("excluded_count"), len(vd.get("excluded", []))))
        cand = vd.get("candidates")
        if isinstance(cand, int) and cand != len(vd.get("allowed", [])) + len(vd.get("excluded", [])):
            cnt_bad.append((i, slug, "candidates", cand, len(vd.get("allowed", [])) + len(vd.get("excluded", []))))
print("  count/list-length problems:", cnt_bad if cnt_bad else "none")
# per-venue candidate totals vs manifest
print("  per-venue candidates vs manifest:")
man_by_venue = collections.Counter(r["venue_slug"] for r in man["records"])
part_by_venue = {}
for d in parts:
    for slug, vd in d.items():
        part_by_venue[slug] = vd.get("candidates")
for slug in sorted(set(man_by_venue) | set(part_by_venue)):
    mv, pv = man_by_venue.get(slug), part_by_venue.get(slug)
    flag = "" if mv == pv else "  <<< MISMATCH"
    print(f"    {slug}: manifest={mv} part={pv}{flag}")

# 5. idx cross-check vs manifest: url + venue + (allowed: sha256, local_path, status 200)
print("=" * 70)
print("IDX CROSS-CHECK vs MANIFEST:")
xbad = []
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        for kind, lst in (("allowed", vd.get("allowed", [])), ("excluded", vd.get("excluded", []))):
            for rec in lst:
                idx = rec.get("idx")
                m = mrec.get(idx)
                if m is None:
                    xbad.append((i, slug, kind, idx, "idx not in manifest")); continue
                if m.get("url") != rec.get("url"):
                    xbad.append((i, slug, kind, idx, f"url mismatch manifest={trunc(m.get('url'),70)} record={trunc(rec.get('url'),70)}"))
                if m.get("venue_slug") != rec.get("venue_slug"):
                    xbad.append((i, slug, kind, idx, "venue_slug mismatch"))
                if kind == "allowed":
                    if m.get("sha256") and rec.get("sha256") and m["sha256"] != rec["sha256"]:
                        xbad.append((i, slug, kind, idx, "sha256 mismatch"))
                    if m.get("local_path") != rec.get("local_path"):
                        xbad.append((i, slug, kind, idx, f"local_path mismatch manifest={m.get('local_path')} record={rec.get('local_path')}"))
                    if str(m.get("status")) != "200":
                        xbad.append((i, slug, kind, idx, f"manifest status={m.get('status')}"))
print("  cross-check problems:", len(xbad))
for x in xbad[:20]:
    print("   ", x)

# 6. idx 154 record in parts
print("=" * 70)
print("IDX 154 (worklife Founders Room) record in parts:")
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        for kind, lst in (("allowed", vd.get("allowed", [])), ("excluded", vd.get("excluded", []))):
            for rec in lst:
                if rec.get("idx") == 154:
                    print(f"  part{i} {slug} {kind}: reason={trunc(rec.get('reason'),120)} detail={trunc(rec.get('detail'),120)} http={rec.get('http_status_at_verdict')}")

# 7. duplicate url check (allowed)
print("=" * 70)
print("DUPLICATE URL CHECK (allowed):")
urls = collections.Counter()
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            urls[a.get("url")] += 1
dups = {u: c for u, c in urls.items() if c > 1}
print(f"  distinct allowed urls={len(urls)} dup urls={len(dups)}")
for u, c in list(dups.items())[:10]:
    print("   ", c, trunc(u, 100))
# also (venue,url) pairs
vu = collections.Counter()
for d in parts:
    for slug, vd in d.items():
        for a in vd.get("allowed", []):
            vu[(a.get("venue_slug"), a.get("url"))] += 1
vdup = {k: c for k, c in vu.items() if c > 1}
print(f"  dup (venue,url) pairs: {len(vdup)}")
for k, c in list(vdup.items())[:10]:
    print("   ", c, k[0], trunc(k[1], 90))

# 8. Munich allowed item 'reason' value (shape reference)
print("=" * 70)
print("MUNICH allowed-item reason values (first 3):")
m = load(os.path.join(BASE, "..", "..", "munich", "2027", "photo-verdicts.json"))
for x in m["allowlist"][:3]:
    print("  reason:", trunc(x.get("reason"), 140))
    print("  rights_basis:", trunc(x.get("rights_basis"), 140))