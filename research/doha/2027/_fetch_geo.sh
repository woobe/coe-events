#!/usr/bin/env bash
# Nominatim geocoding for the 12 Doha venue leads (card t_ac57226c).
# Run from research/doha/2027/. Saves one JSON response per venue under captures/geo/
# and appends the query URL + result to _fetchlog_geo.jsonl. 1 req/s per Nominatim policy.
set -u
UA="coe-events-research/venue-depth (card t_ac57226c)"
LOG="_fetchlog_geo.jsonl"
mkdir -p captures/geo

geo() {
  local slug="$1" query="$2"
  local enc
  enc=$(sed 's/ /%20/g; s/,/%2C/g' <<< "$query")
  local url="https://nominatim.openstreetmap.org/search?format=json&limit=3&q=${enc}"
  local out="captures/geo/nominatim_${slug}.json"
  curl -s --max-time 30 -A "$UA" -o "$out" "$url"
  local bytes=$(stat -c%s "$out" 2>/dev/null || echo 0)
  printf '{"ts":"%s","url":"%s","slug":"%s","bytes":%s}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$slug" "$bytes" >> "$LOG"
  echo "$slug: $bytes bytes"
  sleep 1.2
}

geo decc "Doha Exhibition and Convention Center, Doha, Qatar"
geo qncc "Qatar National Convention Centre, Doha, Qatar"
geo msheireb "Doha Design District, Msheireb, Doha, Qatar"
geo aspire "Aspire Dome, Doha, Qatar"
geo khalifa "Khalifa International Tennis and Squash Complex, Doha, Qatar"
geo golf "Doha Golf Club, Doha, Qatar"
geo old-doha-port "Old Doha Port, Doha, Qatar"
geo lusail-circuit "Lusail International Circuit, Qatar"
geo al-janoub "Al Janoub Stadium, Al Wakrah, Qatar"
geo lusail-stadium "Lusail Stadium, Lusail, Qatar"
geo al-attiyah "Ali Bin Hamad Al Attiyah Arena, Doha, Qatar"
geo duhail "Duhail Arena, Doha, Qatar"

echo "DONE geo batch"