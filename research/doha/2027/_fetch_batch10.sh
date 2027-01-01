#!/usr/bin/env bash
# Batch 10: final geo attempts + aggregator rate checks (card t_ac57226c).
set -u
UAG="coe-events-research/venue-depth (card t_ac57226c, joe@lablocal.co)"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
VLOG="_fetchlog_venues.jsonl"
GLOG="_fetchlog_geo.jsonl"

geo() {
  local slug="$1" query="$2"
  local enc
  enc=$(sed 's/ /%20/g; s/,/%2C/g' <<< "$query")
  local url="https://nominatim.openstreetmap.org/search?format=json&limit=3&q=${enc}"
  local out="captures/geo/nominatim_${slug}_v4.json"
  curl -s --max-time 30 -A "$UAG" -o "$out" "$url"
  local bytes=$(stat -c%s "$out" 2>/dev/null || echo 0)
  printf '{"ts":"%s","url":"%s","slug":"%s","bytes":%s,"note":"retry5"}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$slug" "$bytes" >> "$GLOG"
  echo "$slug: $bytes bytes"
  sleep 4
}

fetchj() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 90 -A "$UA" -o "$out" -w "%{http_code} %{size_download}" "https://r.jina.ai/$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"jina-fallback"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$VLOG"
  echo "$out: $meta"
}

geo al-attiyah "Al Sadd Sports Club"
geo duhail "Duhail Sports City"
geo msheireb "Msheireb Downtown Doha district"

fetchj "https://www.cvent.com/venues/doha/golf-course/doha-golf-club/venue-7b994846-b00a-4488-a1a9-d77f6597334f" "captures/venues/golf/golf_cvent_jina.txt"
fetchj "https://qatarvenues.com/venue/meeting-rooms-decc/" "captures/venues/decc/decc_qatarvenues_jina.txt"

echo "DONE batch 10"