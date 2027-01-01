#!/usr/bin/env python3
"""T09f final validation: photo-verdicts.part5.json vs part4 schema + #211 contract."""
import json, re, sys

R = "/home/joe/repo_dev/coe-events/research/chicago/2027/"
p5 = json.load(open(R + "photo-verdicts.part5.json"))
p4 = json.load(open(R + "photo-verdicts.part4.json"))

problems = []

# 1. structural parity with part4: venue-keyed dict of {allowed, excluded, ...}
p4_venues = set(p4.keys())
p5_venues = set(p5.keys())
print("part4 venues:", len(p4_venues), "| part5 venues:", len(p5_venues))
print("part5 venue keys:", sorted(p5_venues))
# part4 is batch-4 venues; overlap not required, but shape per venue must match
sample4 = next(iter(p4.values()))
print("part4 venue-record keys:", sorted(sample4.keys()))
for slug, v in p5.items():
    extra = set(v.keys()) - set(sample4.keys())
    miss = set(sample4.keys()) - set(v.keys())
    if extra or miss:
        problems.append(f"{slug}: venue-record key diff extra={extra} missing={miss}")

# 2. allowed records: full #211 field set
n_allow = n_excl = 0
for slug, v in p5.items():
    for a in v["allowed"]:
        n_allow += 1
        for f in ["idx","venue_slug","url","local_path","sha256","bytes","content_type",
                  "verified","verified_status","rights","licence","source","view_kind",
                  "observed","checked_on","rechecked_at","http_status_at_verdict","integrity"]:
            if f not in a or a[f] in (None, "", []):
                problems.append(f"{slug} idx {a.get('idx')}: allowed missing/empty field '{f}'")
        if a.get("verified") is not True:
            problems.append(f"{slug} idx {a.get('idx')}: verified not True")
        s = a.get("http_status_at_verdict")
        if not (isinstance(s, int) and 200 <= s < 300):
            problems.append(f"{slug} idx {a.get('idx')}: http_status_at_verdict not 2xx: {s!r}")
        if not re.match(r"^https?://", a.get("url","")):
            problems.append(f"{slug} idx {a.get('idx')}: url not http(s)")
        if not re.match(r"^https?://", a.get("url_effective") or ""):
            problems.append(f"{slug} idx {a.get('idx')}: url_effective not http(s)")
        if not a.get("rights") or not a.get("licence"):
            problems.append(f"{slug} idx {a.get('idx')}: empty rights/licence")
    for e in v["excluded"]:
        n_excl += 1
        for f in ["idx","venue_slug","url","local_path","sha256","bytes","reason","detail"]:
            if f not in e or e[f] in (None, "", []):
                problems.append(f"{slug} idx {e.get('idx')}: excluded missing/empty field '{f}'")
        if e.get("reason") not in {"identity_unconfirmed","wrong_room","view_kind_mismatch",
                                    "url_unreachable_at_verdict","low_quality","other"}:
            problems.append(f"{slug} idx {e.get('idx')}: unknown reason class {e.get('reason')!r}")

# 3. counts
tot = n_allow + n_excl
print(f"allowed={n_allow} excluded={n_excl} total={tot}")
if tot != 36:
    problems.append(f"total verdicts {tot} != 36")
reason_classes = {}
for slug, v in p5.items():
    for e in v["excluded"]:
        reason_classes[e["reason"]] = reason_classes.get(e["reason"], 0) + 1
print("exclusion reason classes:", reason_classes)

# 4. url field preserved verbatim (incl. &amp; escapes) per part4 precedent
amp = sum(1 for slug,v in p5.items() for a in v["allowed"]+v["excluded"] if "&amp;" in a.get("url",""))
print("records keeping &amp; escapes in url field:", amp)

if problems:
    print("PROBLEMS:"); [print(" -", p) for p in problems]; sys.exit(1)
print("PART5 VALIDATION OK — valid JSON, venue-keyed, #211 field set complete on all allowed records")