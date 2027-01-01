#!/usr/bin/env python3
"""T09g: merge photo-verdicts.part1..5.json -> photo-verdicts.json (Munich shape).

Read-only with respect to all inputs (part files, liveness manifest, store, HTML).
Aborts before writing if any gate check fails. Prints a compact summary only.
"""
import json, os, collections, hashlib, sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "photo-verdicts.json")
MANIFEST = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")

# Renderer semantics (plan-event/scripts/city_page.py):
POOL_KINDS = {"interior", "layout", "floor_plan", "past_event"}  # VIEW_PRIORITY < 2
GALLERY_SLOTS = 4  # tiles max 4; fallback to all views when pool empty

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

errors = []

# ---------- load inputs ----------
part_paths = [os.path.join(BASE, f"photo-verdicts.part{i}.json") for i in range(1, 6)]
input_hashes = {os.path.basename(p): sha256_file(p) for p in part_paths}
input_hashes["liveness-manifest.json"] = sha256_file(MANIFEST)
parts = [load(p) for p in part_paths]
man = load(MANIFEST)
mrec = {r["idx"]: r for r in man["records"]}

# ---------- gate 1: part-level integrity ----------
venue_part = {}
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        if slug in venue_part:
            errors.append(f"venue {slug} appears in part{venue_part[slug]} and part{i}")
        venue_part[slug] = i
        al, ex = vd.get("allowed", []), vd.get("excluded", [])
        if vd.get("allowed_count") != len(al):
            errors.append(f"part{i}/{slug}: allowed_count {vd.get('allowed_count')} != len {len(al)}")
        if vd.get("excluded_count") != len(ex):
            errors.append(f"part{i}/{slug}: excluded_count {vd.get('excluded_count')} != len {len(ex)}")
        if vd.get("candidates") != len(al) + len(ex):
            errors.append(f"part{i}/{slug}: candidates {vd.get('candidates')} != allowed+excluded {len(al)+len(ex)}")
        for rec in al + ex:
            if rec.get("venue_slug") != slug:
                errors.append(f"part{i}/{slug}: record idx={rec.get('idx')} venue_slug={rec.get('venue_slug')} mismatch")

# ---------- gate 2: manifest cross-check for every record ----------
# The manifest itself carries one duplicate (venue,url) pair (association-forum idx 13/14:
# the same tagvenue asset captured twice, byte-identical sha256 26b69c6a..., both excluded).
# Excluded records may duplicate ONLY if the manifest duplicates the same pair; allowed
# records must be unique per (venue,url) — no asset is ever double-allowed.
man_vu = collections.Counter((r["venue_slug"], r["url"]) for r in man["records"])
man_dup_pairs = {k for k, c in man_vu.items() if c > 1}
seen_idx = set()
seen_vu = set()
inherited_dups = []
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        for kind, lst in (("allowed", vd.get("allowed", [])), ("excluded", vd.get("excluded", []))):
            for rec in lst:
                idx = rec.get("idx")
                if idx in seen_idx:
                    errors.append(f"duplicate idx {idx} (part{i}/{slug}/{kind})")
                seen_idx.add(idx)
                vu = (rec.get("venue_slug"), rec.get("url"))
                if vu in seen_vu:
                    if kind == "excluded" and vu in man_dup_pairs:
                        inherited_dups.append((slug, idx))
                    else:
                        errors.append(f"duplicate (venue,url) {vu} (part{i}/{slug}/{kind} idx={idx})")
                seen_vu.add(vu)
                m = mrec.get(idx)
                if m is None:
                    errors.append(f"part{i}/{slug}/{kind} idx={idx}: not in manifest")
                    continue
                if m.get("url") != rec.get("url"):
                    errors.append(f"part{i}/{slug}/{kind} idx={idx}: url mismatch vs manifest")
                if m.get("venue_slug") != rec.get("venue_slug"):
                    errors.append(f"part{i}/{slug}/{kind} idx={idx}: venue_slug mismatch vs manifest")
                if kind == "allowed":
                    if str(m.get("status")) != "200":
                        errors.append(f"part{i}/{slug} allowed idx={idx}: manifest status {m.get('status')} != 200")
                    if m.get("sha256") != rec.get("sha256"):
                        errors.append(f"part{i}/{slug} allowed idx={idx}: sha256 mismatch vs manifest")
                    if m.get("local_path") != rec.get("local_path"):
                        errors.append(f"part{i}/{slug} allowed idx={idx}: local_path mismatch vs manifest")

# ---------- gate 3: totals + per-venue counts vs manifest ----------
man_by_venue = collections.Counter(r["venue_slug"] for r in man["records"])
if set(man_by_venue) != set(venue_part):
    errors.append(f"venue set mismatch: manifest-only={sorted(set(man_by_venue)-set(venue_part))} part-only={sorted(set(venue_part)-set(man_by_venue))}")
for slug in sorted(set(man_by_venue) & set(venue_part)):
    vd = parts[venue_part[slug] - 1][slug]
    if vd.get("candidates") != man_by_venue[slug]:
        errors.append(f"{slug}: part candidates {vd.get('candidates')} != manifest {man_by_venue[slug]}")
if len(seen_idx) != len(mrec):
    errors.append(f"idx coverage: parts {len(seen_idx)} vs manifest {len(mrec)}")
if seen_idx != set(mrec):
    errors.append(f"idx set differs from manifest: missing={sorted(set(mrec)-seen_idx)} extra={sorted(seen_idx-set(mrec))}")

# verified_on / verifier_profile uniformity
von = {vd.get("verified_on") for d in parts for vd in d.values()}
vp = {vd.get("verifier_profile") for d in parts for vd in d.values()}
if len(von) != 1 or len(vp) != 1:
    errors.append(f"non-uniform verified_on={von} verifier_profile={vp}")

if errors:
    print(f"GATE FAILURES ({len(errors)}):")
    for e in errors[:40]:
        print("  -", e)
    sys.exit(1)
verified_on_val = next(iter(von))
verifier_profile_val = next(iter(vp))
print(f"gates passed: {len(venue_part)} venues, {len(seen_idx)} records, idx set == manifest, "
      f"verified_on={verified_on_val}, verifier_profile={verifier_profile_val}")
if inherited_dups:
    print(f"  finding: manifest-inherited duplicate (venue,url) faithfully carried: {inherited_dups} "
          f"(association-forum idx 13/14, byte-identical tagvenue asset, both excluded)")

# ---------- build merged doc (Munich shape) ----------
allowlist, withheld = [], []
for d in parts:
    for slug, vd in d.items():
        allowlist.extend(vd.get("allowed", []))
        withheld.extend(vd.get("excluded", []))
# Munich shape: venue blocks alphabetical, idx order within venue
allowlist.sort(key=lambda r: (r["venue_slug"], r["idx"]))
withheld.sort(key=lambda r: (r["venue_slug"], r["idx"]))

per_venue = {}
for slug in sorted(venue_part):
    vd = parts[venue_part[slug] - 1][slug]
    al = vd.get("allowed", [])
    kinds = collections.Counter(a.get("view_kind") for a in al)
    pool = sum(c for k, c in kinds.items() if k in POOL_KINDS)
    per_venue[slug] = {
        "candidates": vd.get("candidates"),
        "allowed": len(al),
        "withheld": len(vd.get("excluded", [])),
        "view_kinds": dict(sorted(kinds.items())),
        "room_view_pool": pool,
        "tile_prediction": min(GALLERY_SLOTS, pool) if pool else min(GALLERY_SLOTS, len(al)),
    }

NOTE = (
    "Chicago assembly (T09g): merge of five independently validator-checked batch files - "
    "photo-verdicts.part1.json (t_83a3ac99: 1871/chicago-history-museum/eurostars), "
    "part2 (t_04ca06f6: the-rookery/uic/aloft), part3 (t_708ca317: impact-house/thalia-hall/association-forum), "
    "part4 (t_25895a85: wndr-museum/mhub/pianoforte/worklife/cultural-center), "
    "part5 (t_b421eaba: logan/hotel-505/HWLC/CAC/DuSable/Wheeler/Two Thirty/IIT/Platform), all dated 2026-12-07 - "
    "into one artifact in the Munich shape ({allowlist, withheld, meta}). Inputs were read-only: no part file, "
    "liveness manifest, store or page HTML was modified. Every candidate was vision-verified with vision_analyze on "
    "the local captures (captures/photos/) inside its batch, and every allowed URL was re-checked at verdict time: "
    "all 108 allowed records are HTTP 200 with per-record rechecked_at timestamps; every capture was strict-decoded "
    "and sha256-verified against the dated liveness manifest (checked 2026-12-07, run 868; 157 records, 23 venues). "
    "Verdicts: 108 allowed (venue-space photographs - 78 interior, 27 past_event, 3 exterior; all source=operator); "
    "49 excluded - 31 wrong_room (29 aggregator-carousel provenance, 2 other-venue/amenity spaces), "
    "9 view_kind_mismatch, 5 identity_unconfirmed, 3 other (each with detailed forensic reasoning), "
    "1 url_unreachable_at_verdict (idx 154, worklife-meetings-at-the-mart 'The Founders Room', HTTP 404 at verdict "
    "time - the manifest's only non-200). Schema note: allowed records carry the batches' full #211 evidence set "
    "(verified, verified_status, http_status_at_verdict, rechecked_at, checked_on, rights, licence, url, "
    "url_effective, venue_slug, observed, view_kind, local_path, sha256, integrity, bytes, content_type, source, "
    "idx) - a superset of the Munich allowlist item keys except the short 'reason'/'rights_basis' summary fields "
    "Munich carried; those were not invented here because the batches did not produce them. Rights/licence text is "
    "carried verbatim from the venue records; 7 Thalia Hall records quote 'All rights reserved' inside a longer "
    "credit sentence, which clears the renderer's RIGHTS_REFUSED gate (rejects only the bare sentinel after "
    "whitespace-collapse + casefold). room_view_pool = allowed records whose view_kind is in "
    "{interior, layout, floor_plan, past_event} (renderer VIEW_PRIORITY < 2); tile_prediction = min(4, "
    "room_view_pool), falling back to min(4, allowed) when the pool is empty (renderer falls back to all views)."
)

merged = {
    "allowlist": allowlist,
    "withheld": withheld,
    "meta": {
        "verified_on": verified_on_val,
        "verifier_profile": verifier_profile_val,
        "candidate_count": len(allowlist) + len(withheld),
        "allow_count": len(allowlist),
        "withhold_count": len(withheld),
        "per_venue": per_venue,
        "note": NOTE,
    },
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(merged, f, indent=2, ensure_ascii=False)

# ---------- summary ----------
out_hash = sha256_file(OUT)
out_size = os.path.getsize(OUT)
print(f"WROTE {OUT}")
print(f"  sha256={out_hash}")
print(f"  bytes={out_size}")
print(f"  allowlist={len(allowlist)} withheld={len(withheld)} candidate_count={merged['meta']['candidate_count']}")
print(f"  venues={len(per_venue)} zero-allowed-venues={[s for s, pv in per_venue.items() if pv['allowed'] == 0]}")
print("input hashes (read-only evidence):")
for name, h in input_hashes.items():
    print(f"  {name}: {h}")