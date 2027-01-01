#!/usr/bin/env bash
# Batch 3: Old Doha Port official site + Wayback fallbacks for 502 pages (card t_ac57226c).
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_venues.jsonl"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 60 -A "$UA" \
    -H "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8" \
    -H "Accept-Language: en-US,en;q=0.9" \
    --compressed -o "$out" -w "%{http_code} %{size_download} %{url_effective}" "$url" 2>>_fetcherr_venues.txt)
  local code=$(echo "$meta" | awk '{print $1}')
  local bytes=$(echo "$meta" | awk '{print $2}')
  local eff=$(echo "$meta" | awk '{print $3}')
  printf '{"ts":"%s","url":"%s","effective_url":"%s","out":"%s","http_code":"%s","bytes":%s}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$eff" "$out" "$code" "$bytes" >> "$LOG"
  echo "$out: $code $bytes"
}

# Old Doha Port official site
fetch "https://www.odp.qa/" "captures/venues/old-doha-port/odp_home.html"
fetch "https://www.odp.qa/events" "captures/venues/old-doha-port/odp_events.html"

# Wayback availability check for the 502 pages
for u in "https://www.msheireb.com/work/book-a-venue/" "https://www.ddd.com.qa/spaces/" "https://www.decc.qa/organizers/meeting-suites/"; do
  api=$(curl -s --max-time 30 "http://archive.org/wayback/available?url=$u" 2>>_fetcherr_venues.txt)
  echo "WB-AVAIL $u :: $api"
done

echo "DONE batch 3"