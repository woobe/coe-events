#!/usr/bin/env bash
# Batch 6: remaining jina/curl fetches (card t_ac57226c). Run from research/doha/2027/
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_venues.jsonl"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"batch6"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$LOG"
  echo "$out: $meta"
}

fetch "https://r.jina.ai/https://www.msheireb.com/wp-content/uploads/2025/09/Msheireb-Venue-Hire-Brochure-1.pdf" "captures/venues/msheireb/msheireb_brochure_jina.txt"
fetch "https://r.jina.ai/https://www.ddd.com.qa/space/mada/" "captures/venues/msheireb/ddd_mada_jina.txt"
fetch "https://r.jina.ai/https://www.ddd.com.qa/space/sada/" "captures/venues/msheireb/ddd_sada_jina.txt"
fetch "https://r.jina.ai/https://www.ddd.com.qa/contact/" "captures/venues/msheireb/ddd_contact_jina.txt"
fetch "https://www.qncc.qa/catering" "captures/venues/qncc/qncc_catering.html"

echo "DONE batch 6"