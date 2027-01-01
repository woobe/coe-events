#!/usr/bin/env python3
"""T09f URL re-check: curl every batch-5 venue URL at verdict time with a
browser UA, follow redirects, record status/effective URL/timestamps.
Usage: python3 _t09f_recheck.py <venue_slug> [<venue_slug> ...]
Merges results into _t09f_recheck.json (keyed by idx)."""
import json, os, subprocess, sys, datetime, html, concurrent.futures

BASE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(BASE, "captures", "photos", "liveness-manifest.json")
RECHECK = os.path.join(BASE, "_t09f_recheck.json")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")

man = json.load(open(MANIFEST))
recs = {r["idx"]: r for r in man["records"]}

state = {}
if os.path.exists(RECHECK):
    state = json.load(open(RECHECK))

def check(idx):
    r = recs[idx]
    url = html.unescape(r["url"])
    try:
        p = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", "25", "-o", "/dev/null",
             "-w", "%{http_code}\t%{url_effective}\t%{num_redirects}\t%{content_type}\t%{size_download}",
             "-A", UA, "-H", "Accept: image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
             "-H", "Referer: " + url.split("/")[0] + "//" + url.split("/")[2] + "/",
             url],
            capture_output=True, text=True, timeout=35)
        code, eff, nred, ctype, size = (p.stdout.split("\t") + ["", "", "", "", ""])[:5]
        now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        return idx, {"rechecked_at": now, "http_status": int(code) if code.isdigit() else None,
                     "url_effective": eff, "redirects": int(nred) if nred.isdigit() else None,
                     "content_type_at_recheck": ctype, "bytes_at_recheck": int(size) if size.isdigit() else None,
                     "curl_stderr": p.stderr.strip()[:200] if p.returncode != 0 else None}
    except Exception as e:
        now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        return idx, {"rechecked_at": now, "http_status": None, "error": f"{type(e).__name__}: {e}"}

targets = []
for slug in sys.argv[1:]:
    targets += [r["idx"] for r in man["records"] if r["venue_slug"] == slug]
targets = sorted(set(targets))
print("rechecking idx:", targets)

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for idx, res in ex.map(check, targets):
        state[str(idx)] = res
        print(f"idx={idx}: status={res['http_status']} redirects={res.get('redirects')} "
              f"bytes={res.get('bytes_at_recheck')} ct={res.get('content_type_at_recheck', '')[:30]}")

json.dump(state, open(RECHECK, "w"), indent=1)
print("wrote", RECHECK, "entries:", len(state))