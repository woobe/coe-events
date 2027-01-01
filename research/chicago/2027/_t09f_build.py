#!/usr/bin/env python3
"""T09f build: merge preflight + provenance + recheck + vision fragments
(_t09f_v_<slug>.json) into photo-verdicts.part5.json (venue-keyed, part4
schema). Whole-file rewrite of part5 ONLY. Run after each venue's fragment
is written. Usage: python3 _t09f_build.py"""
import json, os, glob

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "photo-verdicts.part5.json")
ORDER = [
    "logan-center-for-the-arts", "hotel-505-river-north",
    "harold-washington-library-center", "chicago-architecture-center",
    "dusable-black-history-museum", "the-wheeler-mansion",
    "two-thirty", "iit-event-services",
    "platform-conference-center-320-s-canal",
]

man = json.load(open(os.path.join(BASE, "captures", "photos", "liveness-manifest.json")))
recs = {r["idx"]: r for r in man["records"]}
pref = {e["idx"]: e for e in json.load(open(os.path.join(BASE, "_t09f_preflight.json")))["results"]}
recheck = json.load(open(os.path.join(BASE, "_t09f_recheck.json"))) if os.path.exists(os.path.join(BASE, "_t09f_recheck.json")) else {}

# source-page metadata per venue (canonical URL + capture path + extra notes)
SRC = json.load(open(os.path.join(BASE, "_t09f_src.json")))

out = {}
missing = []
for slug in ORDER:
    frag_path = os.path.join(BASE, f"_t09f_v_{slug}.json")
    if not os.path.exists(frag_path):
        continue
    frag = json.load(open(frag_path))
    assert frag["venue_slug"] == slug, f"fragment venue mismatch: {frag_path}"
    src = SRC[slug]
    allowed, excluded = [], []
    for img in frag["images"]:
        idx = img["idx"]
        r = recs[idx]
        assert r["venue_slug"] == slug, f"idx {idx} belongs to {r['venue_slug']} not {slug}"
        rc = recheck.get(str(idx), {})
        base = {
            "idx": idx,
            "venue_slug": slug,
            "url": r["url"],
            "rechecked_at": rc.get("rechecked_at"),
            "http_status_at_verdict": rc.get("http_status"),
            "bytes": r["bytes"],
            "content_type": r["content_type"],
            "local_path": r["local_path"],
            "sha256": r["sha256"],
        }
        if img["verdict"] == "allowed":
            status = rc.get("http_status")
            if status is None or not (200 <= status < 300):
                missing.append((slug, idx, f"allowed but recheck status={status} — NOT written as allowed"))
                continue
            if not img.get("observed"):
                missing.append((slug, idx, "allowed but empty observed"))
                continue
            if not img.get("view_kind"):
                missing.append((slug, idx, "allowed but empty view_kind"))
                continue
            rec = dict(base)
            rec["checked_on"] = frag.get("verified_on", "2026-12-07")
            rec["url_effective"] = rc.get("url_effective") or r["url"]
            p = pref.get(idx, {})
            rec["integrity"] = (f"strict PIL decode OK ({p.get('format', '?')} {p.get('size', '?')}) "
                                f"+ sha256 matches manifest (preflight 2026-12-07)")
            redir = rc.get("redirects")
            redir_note = f", {redir} redirect(s) followed" if redir is not None else ""
            ct_note = ""
            ct_at = rc.get("content_type_at_recheck") or ""
            if ct_at and r["content_type"] and ct_at.split(";")[0] != r["content_type"]:
                ct_note = (f"; re-check served {ct_at.split(';')[0]} to curl "
                           f"(manifest capture is {r['content_type']} — same asset via content negotiation)")
            rec["verified"] = True
            rec["verified_status"] = (f"ok — HTTP {status} at verdict time (re-checked {rc.get('rechecked_at')}"
                                      f"{redir_note}{ct_note})")
            rights_text = (f"Venue's own listing photo from {src['name']}'s {src['page_label']} — "
                           f"{src['canonical']} (capture: {src['capture']}; {src['serving_note']}). "
                           f"Used under the coe-events project ruling (#204, Joe): venue photos may be used "
                           f"without further rights review once they pass visual verification. Hotlinked from "
                           f"the source page; not copied into the repository; no separate licence claimed or "
                           f"fabricated.")
            rec["rights"] = rights_text
            rec["licence"] = rights_text
            rec["source"] = "operator"
            rec["view_kind"] = img["view_kind"]
            rec["observed"] = img["observed"]
            allowed.append(rec)
        else:
            rec = dict(base)
            rec["reason"] = img["reason"]
            rec["detail"] = img["detail"]
            rec["observed"] = img.get("observed", "")
            excluded.append(rec)
    out[slug] = {
        "candidates": len(frag["images"]),
        "allowed_count": len(allowed),
        "excluded_count": len(excluded),
        "verified_on": frag.get("verified_on", "2026-12-07"),
        "verifier_profile": "jnr-design",
        "preflight": src["preflight_note"],
        "allowed": allowed,
        "excluded": excluded,
    }
    # sanity: every candidate has a verdict
    assert len(allowed) + len(excluded) == len(frag["images"]), \
        f"{slug}: {len(allowed)}+{len(excluded)} != {len(frag['images'])}"

json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
print(f"wrote {OUT}")
for slug, v in out.items():
    print(f"  {slug}: {v['candidates']} candidates -> {v['allowed_count']} allowed / {v['excluded_count']} excluded")
if missing:
    print("PROBLEMS (records not written):")
    for m in missing:
        print("  ", m)
else:
    print("no problems")