#!/usr/bin/env bash
# Athens fetch round 3.
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="captures/${name}.${ext}"
  local code
  code=$(curl -sS -L --compressed --max-time 45 -A "$UA" \
    -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8' \
    -H 'Accept-Language: en-US,en;q=0.9,el;q=0.8' \
    -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.${ext}.err")
  printf '%-30s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
fetch hub_home          "https://thehubevents.gr/"
fetch hub_java          "https://thehubevents.gr/our-venues-halls/javaen/"
fetch radisson_park     "https://www.rbathenspark.com/meetings-events-athens/"
fetch cocomat_home      "https://www.athensbc.com/"
fetch serafio_spaces    "https://serafio.gr/diathesi-choron"
fetch amr_booknow       "https://www.athensmeetingrooms.com/booknow"
fetch amr_atlas2        "https://www.athensmeetingrooms.com/atlas-room"
fetch benaki_pireos     "https://www.benaki.org/index.php?option=com_buildings&view=building&id=13&lang=en"
fetch acropolis_hire2   "https://www.theacropolismuseum.gr/en/venue-hire"
fetch megaron_rentals   "https://www.megaron.gr/en/venue-rental/"
fetch hau_venue         "https://www.hau.gr/en/venue-hire/"
python3 extract.py captures/hub_*.html captures/radisson_park.html captures/cocomat_home.html captures/serafio_spaces.html captures/amr_booknow.html captures/amr_atlas2.html captures/benaki_pireos.html captures/acropolis_hire2.html captures/megaron_rentals.html captures/hau_venue.html > captures/extract_round3.log 2>&1
tail -2 captures/extract_round3.log
