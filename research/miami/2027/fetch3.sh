#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="captures/${name}.${ext}" code
  code=$(curl -sS -L --compressed --max-time 60 -A "$UA" -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.${ext}.err")
  printf '%-30s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
fetch mindwarehouse        "https://mindwarehouse.com/office-floor-hourly-use"
fetch iconic_rooms         "https://connect.iconicworkspaces.com/meeting-rooms"
fetch um_newman_rates      "https://www.alumni.miami.edu/_assets/pdf/new-capacity-and-rate-sheet-060125.pdf" pdf
fetch historymiami_corp    "https://temp.historymiami.org/corporate-non-profit/"
fetch miamidda_downtown    "https://www.miamidda.com/files/assets/miamidda/v/1/business-development/documents/data-amp-research/research-amp-reports/downtown_venues_jan2025.pdf" pdf
fetch unarthodox_home      "https://unarthodox.com/"
fetch unarthodox_venue     "https://unarthodox.com/venue"
fetch iconic_home          "https://connect.iconicworkspaces.com/"
fetch cg_museum_home      "https://coralgablesmuseum.org/"
fetch cg_museum_weddings  "https://coralgablesmuseum.org/weddingsandprivateevents/"
fetch lowe_home            "https://www.lowemuseum.org/"
fetch um_studentcenter     "https://studentcenter.miami.edu/"
fetch um_eventservices     "https://studentcenter.miami.edu/event-services/"
fetch biltmore_events      "https://www.biltmorehotel.com/events/"
fetch biltmore_meeting     "https://www.biltmorehotel.com/meetings/"
fetch frost_breakout       "https://www.frostscience.org/meetings-and-event-rentals/breakout-rooms/"
fetch frost_conference     "https://www.frostscience.org/meetings-and-event-rentals/conference-suite/"
fetch pamm_alt             "https://pamm.org/en/event-spaces/"
fetch mbcc_alt             "https://www.miamibeachconvention.com/meetings/"
fetch colony_alt           "https://www.miamibeachfl.gov/colony-theatre/"
fetch ocinema_alt          "https://www.ocinema.org/"
fetch olympia_alt          "https://olympiatheater.org/"
