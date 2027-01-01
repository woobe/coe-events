#!/usr/bin/env bash
# Batch 7: DECC contact/getting-here/about via jina; Msheireb PDF retry; QNCC weddings (card t_ac57226c).
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_venues.jsonl"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"batch7"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$LOG"
  echo "$out: $meta"
}

fetchj() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "https://r.jina.ai/$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"jina-fallback"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$LOG"
  echo "$out: $meta"
}

fetchj "https://www.decc.qa/contact-us/" "captures/venues/decc/decc_contact_jina.txt"
fetchj "https://www.decc.qa/getting-here/" "captures/venues/decc/decc_getting_here_jina.txt"
fetchj "https://www.decc.qa/about-decc/" "captures/venues/decc/decc_about_jina.txt"
fetch "https://www.msheireb.com/wp-content/uploads/2025/09/Msheireb-Venue-Hire-Brochure-1.pdf" "captures/venues/msheireb/msheireb_venue_hire_brochure.pdf"
fetch "https://www.qncc.qa/weddings" "captures/venues/qncc/qncc_weddings.html"

echo "DONE batch 7"