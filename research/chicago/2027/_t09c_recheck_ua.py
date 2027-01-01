#!/usr/bin/env python3
"""Re-check idx 7-11 (cache.marriott.com) with browser UA + img-style request; compare bytes to manifest."""
import json, os, subprocess, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(BASE, 'captures', 'photos', 'liveness-manifest.json')))
recs = {r['idx']: r for r in man['records']}

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
out = {'rechecked_at_browser_ua': now, 'results': []}
for idx in (7, 8, 9, 10, 11):
    r = recs[idx]
    p = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '--max-time', '30',
                        '-A', UA,
                        '-H', 'Accept: image/avif,image/webp,image/apng,image/*,*/*;q=0.8',
                        '-e', 'https://www.marriott.com/en-us/hotels/chicc-aloft-chicago-downtown-river-north/events/',
                        '-w', '%{http_code}\t%{content_type}\t%{size_download}\t%{num_redirects}\t%{url_effective}',
                        r['url']], capture_output=True, text=True, timeout=60)
    parts = p.stdout.split('\t')
    row = {'idx': idx, 'url': r['url'], 'manifest_bytes': r['bytes'],
           'manifest_content_type': r['content_type']}
    if len(parts) >= 3:
        row['http_status'] = int(parts[0]) if parts[0].isdigit() else None
        row['content_type'] = parts[1]
        row['bytes_downloaded'] = int(parts[2]) if parts[2].isdigit() else None
        row['redirects'] = int(parts[3]) if len(parts) > 3 and parts[3].isdigit() else None
        row['url_effective'] = parts[4] if len(parts) > 4 else r['url']
        row['bytes_match_manifest'] = (row.get('bytes_downloaded') == r['bytes'])
    else:
        row['error'] = p.stdout[:120] + p.stderr[:120]
    out['results'].append(row)
    print(json.dumps(row))

with open(os.path.join(BASE, '_t09c_recheck_marriott_ua.json'), 'w') as f:
    json.dump(out, f, indent=1)
print('WROTE _t09c_recheck_marriott_ua.json at', now)
