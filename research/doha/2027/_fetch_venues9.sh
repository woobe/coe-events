#!/usr/bin/env bash
# Batch 9: DECC organizer pages via jina (card t_ac57226c).
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
VLOG="_fetchlog_venues.jsonl"

fetchj() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "https://r.jina.ai/$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"jina-fallback"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$VLOG"
  echo "$out: $meta"
}

fetchj "https://www.decc.qa/planning-an-event/" "captures/venues/decc/decc_planning_an_event_jina.txt"
fetchj "https://www.decc.qa/organizers/versatile-venues/" "captures/venues/decc/decc_versatile_venues_jina.txt"

echo "DONE batch 9"