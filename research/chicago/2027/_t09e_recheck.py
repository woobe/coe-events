#!/usr/bin/env python3
"""T09e: re-check candidate URLs at verdict time via plain curl (same tool family as manifest).
Usage: python3 _t09e_recheck.py IDX [IDX ...] -> prints results, saves _t09e_recheck_<tag>.json
Decodes &amp; -> & in manifest URLs before fetching."""
import html as htmlmod
import json
import subprocess
import sys
from datetime import datetime, timezone

MAN = json.load(open("captures/photos/liveness-manifest.json"))
_rec_list = MAN if isinstance(MAN, list) else MAN.get("records", MAN.get("photos", []))
RECS = {r["idx"]: r for r in _rec_list}


def recheck(idx):
    r = RECS[idx]
    url = htmlmod.unescape(r["url"])  # &amp; -> &
    cmd = ["curl", "-sS", "-L", "-o", "/dev/null", "--max-time", "60",
           "-w", "%{http_code}\t%{url_effective}\t%{content_type}\t%{size_download}\t%{num_redirects}",
           url]
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = {"idx": idx, "venue_slug": r["venue_slug"], "url": url,
           "rechecked_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if p.returncode != 0:
        out.update({"http_status": None, "curl_error": p.stderr.strip()[:200]})
    else:
        code, eff, ct, size, nred = (p.stdout.strip().split("\t") + ["", "", "", "", ""])[:5]
        out.update({"http_status": int(code) if code.isdigit() else code,
                    "url_effective": eff, "content_type": ct,
                    "bytes_served": int(size) if size.isdigit() else size,
                    "redirects": nred})
    return out


if __name__ == "__main__":
    idxs = [int(x) for x in sys.argv[1:]]
    tag = sys.argv[0].replace("_t09e_recheck.py", "").strip("_") or "run"
    results = [recheck(i) for i in idxs]
    for res in results:
        print(json.dumps(res, ensure_ascii=False))
    outpath = "_t09e_recheck_%s.json" % (sys.argv[1] if len(sys.argv) > 1 else "all")
    json.dump(results, open(outpath, "w"), indent=1)
    print("saved", outpath)
