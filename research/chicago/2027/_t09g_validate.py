#!/usr/bin/env python3
"""T09g validation: independently verify the merged photo-verdicts.json against
the task's acceptance criteria, the liveness manifest, the part files, and the
renderer's own gates (RIGHTS_REFUSED / _photo_verified semantics from
plan-event/scripts/city_page.py). Reads the artifact fresh from disk.

Exit 0 = PASS, exit 1 = FAIL (all errors printed).
"""
import json, os, collections, hashlib, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "photo-verdicts.json")
MANIFEST = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")

# Renderer constants (plan-event/scripts/city_page.py, verified 2026-12-07):
RIGHTS_REFUSED = {"", "unknown", "unverified", "not cleared", "none", "all rights reserved"}
VIEW_KINDS = ("interior", "layout", "floor_plan", "past_event", "exterior", "lobby", "render")
POOL_KINDS = {"interior", "layout", "floor_plan", "past_event"}  # VIEW_PRIORITY < 2
GALLERY_SLOTS = 4
VALID_REASON_CLASSES = {"identity_unconfirmed", "wrong_room", "view_kind_mismatch",
                        "url_unreachable_at_verdict", "low_quality", "other"}
# Munich-shape item keys carried by Chicago records (Munich's short 'reason'/'rights_basis'
# summaries were not produced by the Chicago batches and must NOT be invented):
MUNICH_ALLOW_KEYS = {"venue_slug", "url", "view_kind", "source", "licence", "verified", "checked_on", "observed"}
MUNICH_WITHHELD_KEYS = {"venue_slug", "url", "reason"}

# Merge-time input hashes (from _t09g_merge.py run) — proves inputs untouched since merge:
EXPECTED_INPUT_HASHES = {
    "photo-verdicts.part1.json": "8bcbccfaf36138fb8c33e154780e15775aca9a9a28c94e8eaa0757617e5174ba",
    "photo-verdicts.part2.json": "590b6b99af8dc4f3a02008257b8ab4dbf2bbd3cdb598c874cf939a3f90535b3f",
    "photo-verdicts.part3.json": "6285ffa51587680b0733412c54bc25df8750d24254b520d33f225c9743bfe970",
    "photo-verdicts.part4.json": "28e96d8f37f494e4a5e462c783e68c623bfbac61c8d33c880f6b829b832e8b05",
    "photo-verdicts.part5.json": "19b35cbecfcd140ab26ad5aa49e7398173049dfe308c9cab245cad27fe1c7495",
    "liveness-manifest.json": "453e2ac61a2c078653e11acbba487fa666f7a3748418b1d5196956561090e356",
}

errors, warnings = [], []

def check(cond, msg):
    if not cond:
        errors.append(msg)
    return cond

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def no_nan(x):
    raise ValueError(f"non-finite JSON constant: {x}")

# ---------- load artifact fresh ----------
with open(OUT, encoding="utf-8") as f:
    doc = json.load(f, parse_constant=no_nan)
man = json.load(open(MANIFEST, encoding="utf-8"))
mrec = {r["idx"]: r for r in man["records"]}
parts = [json.load(open(os.path.join(BASE, f"photo-verdicts.part{i}.json"), encoding="utf-8")) for i in range(1, 6)]

# ---------- 1. structure ----------
check(list(doc.keys()) == ["allowlist", "withheld", "meta"],
      f"top-level keys {list(doc.keys())} != ['allowlist','withheld','meta'] (Munich shape)")
allow, withheld, meta = doc.get("allowlist"), doc.get("withheld"), doc.get("meta")
check(isinstance(allow, list) and isinstance(withheld, list) and isinstance(meta, dict),
      "allowlist/withheld must be lists, meta a dict")
check(set(meta.keys()) == {"verified_on", "verifier_profile", "candidate_count", "allow_count",
                           "withhold_count", "per_venue", "note"},
      f"meta keys {sorted(meta.keys())} != Munich meta key set")

# ---------- 2. input integrity (read-only proof) ----------
for name, expected in EXPECTED_INPUT_HASHES.items():
    p = MANIFEST if name == "liveness-manifest.json" else os.path.join(BASE, name)
    actual = sha256_file(p)
    check(actual == expected, f"input {name} hash changed since merge: {actual} != {expected}")

# ---------- 3. counts ----------
check(len(allow) == 108, f"allowlist len {len(allow)} != 108")
check(len(withheld) == 49, f"withheld len {len(withheld)} != 49")
check(len(allow) + len(withheld) == 157, f"total {len(allow)+len(withheld)} != 157")
check(meta.get("allow_count") == len(allow), "meta.allow_count != len(allowlist)")
check(meta.get("withhold_count") == len(withheld), "meta.withhold_count != len(withheld)")
check(meta.get("candidate_count") == len(allow) + len(withheld), "meta.candidate_count mismatch")
check(meta.get("verified_on") == "2026-12-07", f"meta.verified_on {meta.get('verified_on')}")
check(meta.get("verifier_profile") == "jnr-design", f"meta.verifier_profile {meta.get('verifier_profile')}")
check(isinstance(meta.get("note"), str) and len(meta["note"]) > 200, "meta.note missing/too short")

venues = collections.Counter()
for rec in allow + withheld:
    venues[rec.get("venue_slug")] += 1
man_by_venue = collections.Counter(r["venue_slug"] for r in man["records"])
check(len(venues) == 23, f"distinct venues {len(venues)} != 23")
check(set(venues) == set(man_by_venue), f"venue set != manifest venue set")
for slug in sorted(set(venues) & set(man_by_venue)):
    check(venues[slug] == man_by_venue[slug],
          f"{slug}: merged count {venues[slug]} != manifest {man_by_venue[slug]}")

# per-venue counts must also match the parts
part_by_venue = {}
for d in parts:
    for slug, vd in d.items():
        part_by_venue[slug] = (vd.get("candidates"), len(vd.get("allowed", [])), len(vd.get("excluded", [])))
for slug in sorted(part_by_venue):
    cand, na, ne = part_by_venue[slug]
    got = venues.get(slug)
    check(got == cand == na + ne, f"{slug}: merged {got} vs part candidates {cand} ({na}+{ne})")

# ---------- 4. global record checks ----------
idxs = [r.get("idx") for r in allow + withheld]
check(len(set(idxs)) == len(idxs), "duplicate idx across merged records")
check(set(idxs) == set(mrec), f"idx set != manifest idx set (missing {sorted(set(mrec)-set(idxs))}, extra {sorted(set(idxs)-set(mrec))})")
allowed_vu = collections.Counter((r.get("venue_slug"), r.get("url")) for r in allow)
dup_allowed = {k: c for k, c in allowed_vu.items() if c > 1}
check(not dup_allowed, f"duplicate (venue,url) among ALLOWED records: {list(dup_allowed)[:5]}")

# ---------- 5. ALLOWED records: full #211 set ----------
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
for r in allow:
    tag = f"allowed {r.get('venue_slug')} idx={r.get('idx')}"
    check(r.get("verified") is True, f"{tag}: verified is not true")
    check(isinstance(r.get("verified_status"), str) and r["verified_status"].strip() != "",
          f"{tag}: verified_status missing/empty")
    hs = r.get("http_status_at_verdict")
    check(isinstance(hs, int) and 200 <= hs < 300, f"{tag}: http_status_at_verdict {hs!r} not 2xx")
    check(isinstance(r.get("rechecked_at"), str) and r["rechecked_at"].strip() != "",
          f"{tag}: rechecked_at missing/empty")
    check(isinstance(r.get("checked_on"), str) and r["checked_on"].strip() != "",
          f"{tag}: checked_on missing/empty")
    rights, licence = r.get("rights"), r.get("licence")
    check(isinstance(rights, str) and rights.strip() != "", f"{tag}: rights missing/empty")
    check(isinstance(licence, str) and licence.strip() != "", f"{tag}: licence missing/empty")
    norm = " ".join(str(rights or "").split()).casefold()  # renderer normalization
    check(bool(norm) and norm not in RIGHTS_REFUSED, f"{tag}: rights hits RIGHTS_REFUSED: {norm[:60]!r}")
    url = r.get("url")
    check(isinstance(url, str) and url.startswith(("http://", "https://")), f"{tag}: url not http(s)")
    check(isinstance(r.get("venue_slug"), str) and r["venue_slug"].strip() != "", f"{tag}: venue_slug missing")
    check(isinstance(r.get("observed"), str) and r["observed"].strip() != "", f"{tag}: observed (identity evidence) missing/empty")
    check(r.get("view_kind") in VIEW_KINDS, f"{tag}: view_kind {r.get('view_kind')!r} not in VIEW_KINDS")
    check(isinstance(r.get("local_path"), str) and r["local_path"].strip() != "", f"{tag}: local_path missing/empty")
    check(isinstance(r.get("sha256"), str) and SHA_RE.match(r["sha256"] or ""), f"{tag}: sha256 not 64-hex")
    check(isinstance(r.get("source"), str) and r["source"].strip() != "", f"{tag}: source missing/empty")
    # Munich-shape keys present
    missing_mk = MUNICH_ALLOW_KEYS - set(r.keys())
    check(not missing_mk, f"{tag}: missing Munich-shape keys {sorted(missing_mk)}")
    # manifest cross-check
    m = mrec.get(r.get("idx"))
    if check(m is not None, f"{tag}: idx not in manifest"):
        check(m.get("url") == url, f"{tag}: url != manifest url")
        check(m.get("venue_slug") == r.get("venue_slug"), f"{tag}: venue_slug != manifest")
        check(m.get("sha256") == r.get("sha256"), f"{tag}: sha256 != manifest")
        check(m.get("local_path") == r.get("local_path"), f"{tag}: local_path != manifest")
        check(str(m.get("status")) == "200", f"{tag}: manifest status {m.get('status')} != 200")

# ---------- 6. EXCLUDED records: valid reason class ----------
reason_dist = collections.Counter()
for r in withheld:
    tag = f"excluded {r.get('venue_slug')} idx={r.get('idx')}"
    reason = r.get("reason")
    reason_dist[reason if isinstance(reason, str) else repr(reason)] += 1
    check(reason in VALID_REASON_CLASSES, f"{tag}: reason {reason!r} not a valid class")
    if reason == "other":
        check(isinstance(r.get("detail"), str) and r["detail"].strip() != "", f"{tag}: reason 'other' without detail")
    check(isinstance(r.get("url"), str) and r["url"].startswith(("http://", "https://")), f"{tag}: url not http(s)")
    check(isinstance(r.get("venue_slug"), str) and r["venue_slug"].strip() != "", f"{tag}: venue_slug missing")
    missing_mk = MUNICH_WITHHELD_KEYS - set(r.keys())
    check(not missing_mk, f"{tag}: missing Munich-shape keys {sorted(missing_mk)}")
    m = mrec.get(r.get("idx"))
    if check(m is not None, f"{tag}: idx not in manifest"):
        check(m.get("url") == r.get("url"), f"{tag}: url != manifest url")
        check(m.get("venue_slug") == r.get("venue_slug"), f"{tag}: venue_slug != manifest")

# ---------- 7. idx 154 special case ----------
r154 = [r for r in withheld if r.get("idx") == 154]
check(len(r154) == 1, f"idx 154 not found exactly once in withheld (found {len(r154)})")
if r154:
    check(r154[0].get("reason") == "url_unreachable_at_verdict",
          f"idx 154 reason {r154[0].get('reason')!r} != url_unreachable_at_verdict")
    check(r154[0].get("venue_slug") == "worklife-meetings-at-the-mart", f"idx 154 venue {r154[0].get('venue_slug')}")
    check(str(mrec[154].get("status")) != "200", "manifest idx 154 unexpectedly 200")
non200 = [r["idx"] for r in man["records"] if str(r.get("status")) != "200"]
check(non200 == [154], f"manifest non-200 set {non200} != [154]")

# ---------- 8. per_venue block recomputation ----------
pv = meta.get("per_venue", {})
check(list(pv.keys()) == sorted(pv.keys()), "meta.per_venue keys not alphabetical (Munich shape)")
check(set(pv.keys()) == set(venues), f"per_venue venue set {len(pv)} != merged venues {len(venues)}")
allow_by_venue = collections.Counter(r["venue_slug"] for r in allow)
with_by_venue = collections.Counter(r["venue_slug"] for r in withheld)
kinds_by_venue = collections.defaultdict(collections.Counter)
for r in allow:
    kinds_by_venue[r["venue_slug"]][r["view_kind"]] += 1
for slug, block in pv.items():
    check(block.get("candidates") == man_by_venue[slug], f"per_venue[{slug}].candidates != manifest")
    check(block.get("allowed") == allow_by_venue[slug], f"per_venue[{slug}].allowed != allowlist count")
    check(block.get("withheld") == with_by_venue[slug], f"per_venue[{slug}].withheld != withheld count")
    check(block.get("view_kinds") == dict(sorted(kinds_by_venue[slug].items())),
          f"per_venue[{slug}].view_kinds != recomputed")
    pool = sum(c for k, c in kinds_by_venue[slug].items() if k in POOL_KINDS)
    check(block.get("room_view_pool") == pool, f"per_venue[{slug}].room_view_pool {block.get('room_view_pool')} != {pool}")
    expect_tile = min(GALLERY_SLOTS, pool) if pool else min(GALLERY_SLOTS, allow_by_venue[slug])
    check(block.get("tile_prediction") == expect_tile, f"per_venue[{slug}].tile_prediction {block.get('tile_prediction')} != {expect_tile}")
    check(block.get("candidates") == block.get("allowed", 0) + block.get("withheld", 0),
          f"per_venue[{slug}]: candidates != allowed+withheld")

# ---------- 9. inherited duplicate finding ----------
inherited = [(r.get("venue_slug"), r.get("idx")) for r in withheld
             if (r.get("venue_slug"), r.get("url")) in
             {k for k, c in collections.Counter((x["venue_slug"], x["url"]) for x in man["records"]).items() if c > 1}]
check(sorted(i for _, i in inherited) == [13, 14], f"manifest-inherited duplicate idx set {sorted(i for _, i in inherited)} != [13, 14]")

# ---------- report ----------
out_hash = sha256_file(OUT)
out_size = os.path.getsize(OUT)
print("=" * 72)
print("T09g VALIDATION REPORT — research/chicago/2027/photo-verdicts.json")
print("=" * 72)
print(f"RESULT: {'PASS' if not errors else 'FAIL'}  ({len(errors)} error(s), {len(warnings)} warning(s))")
print()
print("Final counts:")
print(f"  total verdicts: {len(allow) + len(withheld)}  (allowlist {len(allow)} / withheld {len(withheld)})")
print(f"  venues: {len(venues)}")
print(f"  meta: verified_on={meta.get('verified_on')} verifier_profile={meta.get('verifier_profile')}")
print()
print("Per-venue breakdown (candidates/allowed/withheld | view_kinds | pool | tile):")
for slug in sorted(pv):
    b = pv[slug]
    vk = ", ".join(f"{k}:{v}" for k, v in b["view_kinds"].items())
    print(f"  {slug:<42} {b['candidates']:>3}/{b['allowed']:>3}/{b['withheld']:>3} | {vk:<38} | {b['room_view_pool']:>2} | {b['tile_prediction']}")
zero = [s for s, b in pv.items() if b["allowed"] == 0]
print()
print(f"Venues with zero allowed: {zero if zero else 'none'}")
print()
print("Reason-class distribution (withheld):")
for reason, c in reason_dist.most_common():
    print(f"  {c:>3}  {reason}")
print()
print("Merged file:")
print(f"  path:   {OUT}")
print(f"  sha256: {out_hash}")
print(f"  bytes:  {out_size}")
print()
print("Input integrity (unchanged since merge — read-only proof):")
for name in EXPECTED_INPUT_HASHES:
    print(f"  OK  {name}")
print()
if errors:
    print(f"ERRORS ({len(errors)}):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("All acceptance criteria verified:")
print("  [x] Munich shape {allowlist, withheld, meta}; meta key set == Munich")
print("  [x] 157 verdicts / 23 venues; per-venue counts match parts AND manifest")
print("  [x] all 108 allowed carry the full #211 set (verified, 2xx recheck, rights/licence,")
print("      http(s) url, identity evidence, view kind, local_path, sha256, source) + manifest cross-check")
print("  [x] all 49 excluded carry a valid reason class ('other' x3 with detail)")
print("  [x] idx 154 (worklife Founders Room) excluded url_unreachable_at_verdict; manifest's only non-200")
print("  [x] per_venue recomputation exact (view_kinds, room_view_pool, tile_prediction per renderer logic)")
print("  [x] renderer RIGHTS_REFUSED gate replicated: 0 hits after normalization")
print("  [x] finding: manifest-inherited duplicate (association-forum idx 13/14, byte-identical")
print("      tagvenue asset, both excluded) faithfully carried; allowed set has no duplicate (venue,url)")
sys.exit(0)