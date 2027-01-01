#!/usr/bin/env bash
# Batch 5: jina fallbacks for persistent 502s (card t_ac57226c). Run from research/doha/2027/
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_venues.jsonl"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"jina-fallback"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$LOG"
  echo "$out: $meta"
}

fetch "https://r.jina.ai/https://www.decc.qa/organizers/meeting-suites/" "captures/venues/decc/decc_meeting_suites_jina.txt"
fetch "https://r.jina.ai/https://www.msheireb.com/work/book-a-venue/" "captures/venues/msheireb/msheireb_book_a_venue_jina.txt"
fetch "https://r.jina.ai/https://www.ddd.com.qa/spaces/" "captures/venues/msheireb/ddd_spaces_jina.txt"
fetch "https://r.jina.ai/https://www.ddd.com.qa/space/atrium/" "captures/venues/msheireb/ddd_atrium_jina.txt"

echo "DONE batch 5"