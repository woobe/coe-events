#!/usr/bin/env python3
"""Curl re-check of all 30 batch URLs at verdict time. Writes recheck JSON."""
import json, os, subprocess, datetime

base = os.path.dirname(os.path.abspath(__file__))
MY = ('the-rookery', 'uic-meetings-and-conferences', 'aloft-chicago-downtown-river-north')

man = json.load(open(os.path.join(base, 'captures', 'photos', 'liveness-manifest.json')))
recs = [r for r in man['records'] if r['venue_slug'] in MY]

now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
out = {'rechecked_at': now, 'results': []}
for r in recs:
    url = r['url']
    p = subprocess.run(
        ['curl', '-s', '-o', '/dev/null', '-L', '--max-time', '30',
         '-w', '%{http_code}\t%{num_redirects}\t%{url_effective}\t%{content_type}\t%{size_download}',
         url],
        capture_output=True, text=True, timeout=60)
    parts = p.stdout.split('\t')
    row = {'idx': r['idx'], 'venue': r['venue_slug'], 'url': url}
    if len(parts) >= 3 and p.returncode == 0:
        row['http_status'] = int(parts[0]) if parts[0].isdigit() else None
        row['redirects'] = int(parts[1]) if parts[1].isdigit() else None
        row['url_effective'] = parts[2]
        row['content_type'] = parts[3] if len(parts) > 3 else None
        row['bytes_downloaded'] = parts[4] if len(parts) > 4 else None
    else:
        row['error'] = f'curl rc={p.returncode} out={p.stdout[:100]} err={p.stderr[:100]}'
    out['results'].append(row)
    print(json.dumps(row))

with open(os.path.join(base, '_t09c_recheck.json'), 'w') as f:
    json.dump(out, f, indent=1)
print('\nWROTE _t09c_recheck.json |', len(out['results']), 'results | non-2xx:',
      [r['idx'] for r in out['results'] if not (isinstance(r.get('http_status'), int) and 200 <= r['http_status'] < 300)])
