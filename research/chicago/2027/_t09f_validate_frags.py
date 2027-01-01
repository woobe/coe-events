#!/usr/bin/env python3
"""T09f fragment validation: parse all _t09f_v_*.json, count verdicts,
cross-check idx coverage against the 36 batch-5 manifest records, and
verify allowed/excluded field presence per the part4 contract."""
import json, pathlib, sys

R = pathlib.Path("/home/joe/repo_dev/coe-events/research/chicago/2027")
FRAGS = sorted(R.glob("_t09f_v_*.json"))
print("fragments found:", len(FRAGS))
expected_idx = set()
seen = {}
counts = {}
problems = []
for f in FRAGS:
    d = json.loads(f.read_text())  # raises if invalid
    slug = d["venue_slug"]
    n_allow = n_excl = 0
    for img in d["images"]:
        idx = img["idx"]
        if idx in seen:
            problems.append(f"DUPLICATE idx {idx} in {slug} and {seen[idx]}")
        seen[idx] = slug
        if img["verdict"] == "allowed":
            n_allow += 1
            if not img.get("view_kind"): problems.append(f"{slug} idx {idx}: allowed missing view_kind")
            if not img.get("observed"): problems.append(f"{slug} idx {idx}: allowed missing observed")
        elif img["verdict"] == "excluded":
            n_excl += 1
            if not img.get("reason"): problems.append(f"{slug} idx {idx}: excluded missing reason")
            if not img.get("detail"): problems.append(f"{slug} idx {idx}: excluded missing detail")
            if not img.get("observed"): problems.append(f"{slug} idx {idx}: excluded missing observed")
        else:
            problems.append(f"{slug} idx {idx}: unknown verdict {img['verdict']!r}")
    counts[slug] = (len(d["images"]), n_allow, n_excl)
    print(f"  {slug}: {len(d['images'])} imgs -> {n_allow} allowed / {n_excl} excluded")

# cross-check against manifest batch-5 idx set
man = json.loads((R / "captures/photos/liveness-manifest.json").read_text())
batch5 = {"logan-center-for-the-arts","hotel-505-river-north","harold-washington-library-center",
          "chicago-architecture-center","dusable-black-history-museum","the-wheeler-mansion",
          "two-thirty","iit-event-services","platform-conference-center-320-s-canal"}
expected_idx = {r["idx"] for r in man["records"] if r["venue_slug"] in batch5}
missing = expected_idx - set(seen)
extra = set(seen) - expected_idx
print(f"expected idx count: {len(expected_idx)}; seen: {len(seen)}; missing: {sorted(missing)}; extra: {sorted(extra)}")
tot = sum(c[0] for c in counts.values())
print(f"total images across fragments: {tot}")
if problems:
    print("PROBLEMS:"); [print(" -", p) for p in problems]; sys.exit(1)
print("FRAGMENT VALIDATION OK")