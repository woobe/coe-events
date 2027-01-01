#!/usr/bin/env python3
"""T09g step 1: inspect shapes of Munich precedent, part files, manifest.
Prints structure summaries only (keys, counts, sample value types) — never dumps full records.
"""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(p) as f:
        return json.load(f)

def shape(obj, depth=0, max_depth=3):
    """Return a compact shape description."""
    if depth > max_depth:
        return "..."
    if isinstance(obj, dict):
        return {k: shape(v, depth+1, max_depth) for k, v in list(obj.items())[:20]}
    if isinstance(obj, list):
        if not obj:
            return "[]"
        return [shape(obj[0], depth+1, max_depth), f"list[{len(obj)}]"]
    if isinstance(obj, str):
        return f"str(len={len(obj)})"
    return type(obj).__name__

# 1. Munich precedent
munich_path = os.path.join(BASE, "..", "..", "munich", "2027", "photo-verdicts.json")
print("=" * 70)
print("MUNICH PRECEDENT:", munich_path)
if os.path.exists(munich_path):
    m = load(munich_path)
    print("top-level keys:", list(m.keys()))
    for k, v in m.items():
        if isinstance(v, list):
            print(f"  {k}: list[{len(v)}]")
            if v:
                print(f"    first item keys: {list(v[0].keys()) if isinstance(v[0], dict) else type(v[0]).__name__}")
        else:
            print(f"  {k}: {shape(v)}")
else:
    print("  NOT FOUND")

# 2. Part files
print("=" * 70)
print("PART FILES")
for i in range(1, 6):
    p = os.path.join(BASE, f"photo-verdicts.part{i}.json")
    d = load(p)
    print(f"--- part{i}: top-level keys: {list(d.keys()) if isinstance(d, dict) else f'list[{len(d)}]'}")
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, list):
                print(f"    {k}: list[{len(v)}]", end="")
                if v and isinstance(v[0], dict):
                    print(f"  item keys: {sorted(v[0].keys())}")
                else:
                    print()
            elif isinstance(v, dict):
                print(f"    {k}: dict keys={sorted(v.keys())[:10]}{'...' if len(v)>10 else ''}")
            else:
                print(f"    {k}: {type(v).__name__} = {repr(v)[:100]}")
    elif isinstance(d, list):
        print(f"    first item keys: {sorted(d[0].keys()) if isinstance(d[0], dict) else type(d[0]).__name__}")

# 3. Manifest
print("=" * 70)
print("MANIFEST: research/chicago/2027/captures/photos/liveness-manifest.json")
mp = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")
man = load(mp)
if isinstance(man, dict):
    print("top-level keys:", list(man.keys()))
    for k, v in man.items():
        if isinstance(v, list):
            print(f"  {k}: list[{len(v)}]")
            if v and isinstance(v[0], dict):
                print(f"    item keys: {sorted(v[0].keys())}")
                # venue distribution
                slugs = collections.Counter(r.get("venue_slug") or r.get("slug") for r in v)
                print(f"    distinct venue keys: {len(slugs)}")
                for s, c in sorted(slugs.items()):
                    print(f"      {s}: {c}")
        elif isinstance(v, dict):
            print(f"  {k}: dict keys={sorted(v.keys())[:15]}")
        else:
            print(f"  {k}: {type(v).__name__} = {repr(v)[:200]}")
elif isinstance(man, list):
    print(f"list[{len(man)}]")
    if man and isinstance(man[0], dict):
        print("item keys:", sorted(man[0].keys()))
        slugs = collections.Counter(r.get("venue_slug") or r.get("slug") for r in man)
        print(f"distinct venue keys: {len(slugs)}")
        for s, c in sorted(slugs.items()):
            print(f"  {s}: {c}")
        # status distribution
        st = collections.Counter(str(r.get("status")) for r in man)
        print("status distribution:", dict(st))
        # non-200s
        for r in man:
            s = str(r.get("status"))
            if s not in ("200", "ok", "OK"):
                print("NON-200:", {k: r.get(k) for k in ("idx", "slug", "venue_slug", "status", "url")})