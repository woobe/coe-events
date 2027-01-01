#!/usr/bin/env bash
# Nominatim retry batch 4 + extra page fetches (card t_ac57226c).
set -u
UAG="coe-events-research/venue-depth (card t_ac57226c, joe@lablocal.co)"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_geo.jsonl"
VLOG="_fetchlog_venues.jsonl"

geo() {
  local slug="$1" query="$2"
  local enc
  enc=$(sed 's/ /%20/g; s/,/%2C/g' <<< "$query")
  local url="https://nominatim.openstreetmap.org/search?format=json&limit=3&q=${enc}"
  local out="captures/geo/nominatim_${slug}_v3.json"
  curl -s --max-time 30 -A "$UAG" -o "$out" "$url"
  local bytes=$(stat -c%s "$out" 2>/dev/null || echo 0)
  printf '{"ts":"%s","url":"%s","slug":"%s","bytes":%s,"note":"retry4"}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$slug" "$bytes" >> "$LOG"
  echo "$slug: $bytes bytes"
  sleep 3
}

geo aspire "Aspire Dome"
geo msheireb "Doha Design District"
geo al-attiyah "Al Attiyah Arena Doha"
geo old-doha-port "Old Doha Port"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 60 -A "$UA" -H "Accept-Language: en-US,en;q=0.9" --compressed -o "$out" -w "%{http_code} %{size_download}" "$url" 2>>_fetcherr_venues.txt)
  printf '{"ts":"%s","url":"%s","out":"%s","http_code_bytes":"%s","logged":"batch9"}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$out" "$meta" >> "$VLOG"
  echo "$out: $meta"
}

fetch "https://www.dohagolfclub.com/weddings" "captures/venues/golf/golf_weddings.html"

echo "DONE geo retry 4 + batch 9"