#!/usr/bin/env bash
# Nominatim retry batch 3 — improved UA, 3s spacing (card t_ac57226c).
set -u
UA="coe-events-research/venue-depth (card t_ac57226c, joe@lablocal.co)"
LOG="_fetchlog_geo.jsonl"

geo() {
  local slug="$1" query="$2"
  local enc
  enc=$(sed 's/ /%20/g; s/,/%2C/g' <<< "$query")
  local url="https://nominatim.openstreetmap.org/search?format=json&limit=3&q=${enc}"
  local out="captures/geo/nominatim_${slug}_v2.json"
  curl -s --max-time 30 -A "$UA" -o "$out" "$url"
  local bytes=$(stat -c%s "$out" 2>/dev/null || echo 0)
  printf '{"ts":"%s","url":"%s","slug":"%s","bytes":%s,"note":"retry3"}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$slug" "$bytes" >> "$LOG"
  echo "$slug: $bytes bytes"
  sleep 3
}

geo decc "Doha Exhibition and Convention Centre"
geo qncc "Qatar National Convention Center"
geo msheireb "Msheireb Downtown Doha"
geo aspire "Aspire Zone Doha"
geo old-doha-port "Doha Port Qatar"
geo al-attiyah "Al Sadd Sports Club Doha"
geo lusail-stadium "Lusail Stadium"
geo duhail "Abdullah bin Khalifa Stadium Doha"

echo "DONE geo retry 3"