#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
geo() {
  local name="$1" addr="$2"
  local out="captures/geo/${name}_census.json"
  curl -sS -G --max-time 40 -A 'Mozilla/5.0' \
    --data-urlencode "address=$addr" \
    --data-urlencode "benchmark=Public_AR_Current" \
    --data-urlencode "format=json" \
    -o "$out" "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress"
  local lat lon matched
  lat=$(jq -r '.result.addressMatches[0].coordinates.y // "null"' "$out" 2>/dev/null)
  lon=$(jq -r '.result.addressMatches[0].coordinates.x // "null"' "$out" 2>/dev/null)
  matched=$(jq -r '.result.addressMatches[0].matchedAddress // "NO_MATCH"' "$out" 2>/dev/null)
  printf '%-22s %s,%s  %s\n' "$name" "$lat" "$lon" "$matched" | tee -a captures/geo/summary.tsv
}
: > captures/geo/summary.tsv
geo flagler_main    "101 W Flagler St, Miami, FL 33130"
geo brickell_800    "800 Brickell Ave, Miami, FL 33131"
geo element_8st     "115 SW 8th St, Miami, FL 33130"
geo mind_1st        "111 NE 1st St, Miami, FL 33132"
geo iconic_2ave     "150 SE 2nd Ave, Miami, FL 33131"
geo frost_biscayne  "1101 Biscayne Blvd, Miami, FL 33132"
geo lab_3ave        "2750 NW 3rd Ave, Miami, FL 33127"
geo dock_26st       "400 NW 26th St, Miami, FL 33127"
geo rubell_23st     "1100 NW 23rd St, Miami, FL 33127"
geo superblue_23st  "1101 NW 23rd St, Miami, FL 33127"
geo nws_17st        "500 17th St, Miami Beach, FL 33139"
geo lincoln_1111    "1111 Lincoln Rd, Miami Beach, FL 33139"
geo mdpls_mb_22st   "227 22nd St, Miami Beach, FL 33139"
geo mbgarden_ccd    "2000 Convention Center Dr, Miami Beach, FL 33139"
geo bandshell_collins "7275 Collins Ave, Miami Beach, FL 33141"
geo newman_sanamaro "6200 San Amaro Dr, Coral Gables, FL 33146"
geo actors_miracle  "280 Miracle Mile, Coral Gables, FL 33134"
geo biltmore_anastasia "1200 Anastasia Ave, Coral Gables, FL 33134"
geo cg_museum_aragon "285 Aragon Ave, Coral Gables, FL 33134"
