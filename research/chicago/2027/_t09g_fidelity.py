#!/usr/bin/env python3
"""T09g final fidelity: every merged record dict-equal to its part record; structure spot-check."""
import json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
doc = json.load(open(os.path.join(BASE, "photo-verdicts.json"), encoding="utf-8"))
parts = [json.load(open(os.path.join(BASE, f"photo-verdicts.part{i}.json"), encoding="utf-8")) for i in range(1, 6)]

part_recs = {}
for i, d in enumerate(parts, 1):
    for slug, vd in d.items():
        for kind, lst in (("allowed", vd.get("allowed", [])), ("excluded", vd.get("excluded", []))):
            for rec in lst:
                part_recs[rec["idx"]] = (i, slug, kind, rec)

mismatch = 0
for kind, lst in (("allowlist", doc["allowlist"]), ("withheld", doc["withheld"])):
    for rec in lst:
        idx = rec["idx"]
        src = part_recs.get(idx)
        if src is None:
            print(f"FIDELITY FAIL: merged {kind} idx={idx} has no part source"); mismatch += 1; continue
        pi, pslug, pkind, prec = src
        exp_kind = "allowed" if kind == "allowlist" else "excluded"
        if rec != prec:
            diff_keys = [k for k in set(rec) | set(prec) if rec.get(k) != prec.get(k)]
            print(f"FIDELITY FAIL: idx={idx} differs from part{pi}/{pslug} on keys {diff_keys}")
            mismatch += 1
        elif pkind != exp_kind:
            print(f"FIDELITY FAIL: idx={idx} kind {pkind} vs merged {exp_kind}")
            mismatch += 1
print(f"fidelity: {len(doc['allowlist']) + len(doc['withheld'])} records compared, {mismatch} mismatches")

# coverage: every part record appears in the merged doc
merged_idx = {r["idx"] for r in doc["allowlist"]} | {r["idx"] for r in doc["withheld"]}
missing = set(part_recs) - merged_idx
print(f"coverage: part records {len(part_recs)}, merged idx {len(merged_idx)}, missing from merge: {sorted(missing)}")

# structure spot-check (small output only)
print("\nStructure spot-check:")
print("  top-level key order:", list(doc.keys()))
print("  meta key order:", list(doc["meta"].keys()))
print("  first allowlist item keys:", list(doc["allowlist"][0].keys()))
print("  first withheld item keys:", list(doc["withheld"][0].keys()))
print("  per_venue key count:", len(doc["meta"]["per_venue"]))
print("  note length:", len(doc["meta"]["note"]))
sys.exit(1 if (mismatch or missing) else 0)