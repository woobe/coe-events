#!/usr/bin/env python3
"""Diagnose the 403s on cache.marriott.com: try browser UA / referer variants."""
import subprocess

URL = 'https://cache.marriott.com/content/dam/marriott-renditions/CHICC/chicc-event-decor-2295-sq.jpg?output-quality=70&interpolation=progressive-bilinear&downsize=564px:*'

variants = [
    ('default-ua', []),
    ('browser-ua', ['-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36']),
    ('browser-ua+referer', ['-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36', '-e', 'https://www.marriott.com/']),
    ('curl-ua+referer', ['-e', 'https://www.marriott.com/']),
    ('img-tag-accept', ['-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36', '-H', 'Accept: image/avif,image/webp,image/apng,image/*,*/*;q=0.8', '-e', 'https://www.marriott.com/en-us/hotels/chicc-aloft-chicago-downtown-river-north/events/']),
]
for name, extra in variants:
    p = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '--max-time', '30', '-w', '%{http_code} %{content_type} %{size_download}'] + extra + [URL],
                       capture_output=True, text=True, timeout=60)
    print(f'{name:22s} -> {p.stdout}')
