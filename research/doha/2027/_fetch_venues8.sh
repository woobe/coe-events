#!/usr/bin/env bash
# Batch 8: curl retries now that decc.qa origin recovered (card t_ac57226c).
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

fetch "https://www.decc.qa/getting-here/" "captures/venues/decc/decc_getting_here.html"
fetch "https://www.decc.qa/about-decc/" "captures/venues/decc/decc_about.html"
fetch "https://www.decc.qa/organizers/meeting-suites/" "captures/venues/decc/decc_meeting_suites.html"
fetch "https://www.msheireb.com/wp-content/uploads/2025/09/Msheireb-Venue-Hire-Brochure-1.pdf" "captures/venues/msheireb/msheireb_venue_hire_brochure.pdf"
fetch "https://www.msheireb.com/work/book-a-venue/" "captures/venues/msheireb/msheireb_book_a_venue.html"
fetch "https://www.ddd.com.qa/spaces/" "captures/venues/msheireb/ddd_spaces.html"

echo "DONE batch 8"