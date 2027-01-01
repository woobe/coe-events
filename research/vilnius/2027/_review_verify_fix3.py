#!/usr/bin/env python3
"""Fix-3 verification: accessibility note wording vs capture content.
For every venue record, classify the access note and check the phrase
'accessible for people with disabilities' against the captures the record
references (nbsp/entity/tag tolerant). Read-only analysis."""
import json, os, re, glob, sys

B = os.path.dirname(os.path.abspath(__file__))

def norm(html: str) -> str:
    html = html.replace("&nbsp;", " ").replace("&#160;", " ").replace("\u00a0", " ")
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"\s+", " ", html)
    return html.lower()

PHRASE = "accessible for people with disabilities"
NEW = "no per-room accessibility statement"
OLD = "no accessibility statement on the captured page"

records = sorted(glob.glob(os.path.join(B, "venues", "*.json")))
print(f"records: {len(records)}")
problems = []
counts = {"new": 0, "old": 0, "other": 0}
for rp in records:
    name = os.path.basename(rp)
    rec = json.load(open(rp))
    blob = json.dumps(rec, ensure_ascii=False)
    # collect referenced captures
    caps = sorted(set(re.findall(r"captures/[A-Za-z0-9_./\-]+\.(?:html|json|txt|png|jpg|webp)", blob)))
    note = None
    for arr_key in ("notes", "accessibility_notes", "verification_notes"):
        for n in rec.get(arr_key, []) or []:
            if isinstance(n, str) and ("accessibility statement" in n or "per-room accessibility" in n):
                note = n
                break
        if note:
            break
    if note is None:
        # search whole record text
        if NEW in blob:
            counts["new"] += 1
            print(f"{name}: NEW phrase (field not located by key scan)")
            continue
        if OLD in blob:
            counts["old"] += 1
            print(f"{name}: OLD phrase (field not located by key scan)")
            continue
        counts["other"] += 1
        print(f"{name}: NO accessibility note (exception candidate)")
        continue

    kind = "new" if NEW in note else ("old" if OLD in note else "?")
    counts[kind] += 1
    # check phrase against referenced captures
    prints = []
    for c in caps:
        p = os.path.join(B, c)
        if not os.path.exists(p):
            problems.append(f"{name}: referenced capture missing: {c}")
            continue
        txt = norm(open(p, encoding="utf-8", errors="replace").read())
        if PHRASE in txt:
            prints.append(c)
    if kind == "new":
        if not prints:
            problems.append(f"{name}: NEW note but NO referenced capture prints '{PHRASE}' (caps={caps})")
        else:
            print(f"{name}: NEW note OK — prints in {prints}")
    elif kind == "old":
        if prints:
            problems.append(f"{name}: OLD note but capture(s) DO print the line: {prints}")
        else:
            print(f"{name}: OLD note OK — no capture prints the line")
    else:
        problems.append(f"{name}: unclassified note: {note[:120]}")

print("counts:", counts)
if problems:
    print("PROBLEMS:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("FIX-3 CHECK: ALL CONSISTENT")
