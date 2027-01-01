#!/usr/bin/env bash
# Retry batch for blocked/failed URLs (card t_ac57226c). Run from research/doha/2027/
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

fetch "https://www.decc.qa/organizers/meeting-suites/" "captures/venues/decc/decc_meeting_suites.html"
fetch "https://www.decc.qa/organizers/" "captures/venues/decc/decc_organizers.html"
fetch "https://www.msheireb.com/work/book-a-venue/" "captures/venues/msheireb/msheireb_book_a_venue.html"
fetch "https://www.ddd.com.qa/spaces/" "captures/venues/msheireb/ddd_spaces.html"
fetch "https://www.ddd.com.qa/space/atrium/" "captures/venues/msheireb/ddd_atrium.html"
fetch "https://lcsc.qa/" "captures/venues/lusail-circuit/lcsc_home.html"
fetch "https://lcsc.qa/en/1/Article/ABOUT-US" "captures/venues/lusail-circuit/lcsc_about.html"
fetch "https://www.lcsc.qa/circuit-and-venue-hire" "captures/venues/lusail-circuit/lcsc_venue_hire_www.html"
echo "DONE retry batch"