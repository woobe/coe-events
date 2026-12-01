#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="captures/${name}.${ext}" code
  code=$(curl -sS -L --compressed --max-time 45 -A "$UA" -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.${ext}.err")
  printf '%-28s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
chrome() {
  local name="$1" url="$2"
  local out="captures/${name}.html"
  ~/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome --headless=new --no-sandbox --disable-gpu --virtual-time-budget=45000 --dump-dom "$url" > "$out" 2>"captures/${name}.chrome.err"
  printf '%-28s CHROME %s  %s\n' "$name" "$(wc -c < "$out")" "$url" | tee -a captures/fetch_status.txt
}
fetch rubell_events2      "https://rubellmuseum.org/plan-your-private-event"
fetch mana_plan           "https://www.manacontemporary.com/plan-an-event/"
fetch mana_wynwood        "https://manawynwood.com/event-spaces/"
fetch mbgarden_events     "https://www.mbgarden.org/private-events"
fetch coral_gables_fees   "https://coralgablesmuseum.org/venue-rental-inquiry/"
fetch lowe_events         "https://www.lowemuseum.org/rentals/"
fetch um_events           "https://studentcenter.miami.edu/event-services/index.html"
fetch mbcc_home           "https://www.miamibeachconvention.com/"
fetch colony_home         "https://www.colonytheatre.com/"
fetch ocinema_home        "https://ocineamiami.com/"
fetch moore_home          "https://themooremiami.com/"
fetch olympia_home        "https://www.theolympiatheater.org/"
fetch bandshell_home      "https://www.northbeachbandshell.com/"
fetch biltmore_home       "https://www.biltmorehotel.com/"
fetch booksandbooks_home  "https://www.booksandbooks.com/"
fetch miami_irish         "https://www.miamiirishbar.com/"
fetch co_lab              "https://www.thelabmiami.com/contact"
fetch nws_faq             "https://www.nws.edu/rent-nws/new-world-center-faqs/"
fetch frost_capacity      "https://www.frostscience.org/meetings-and-event-rentals/event-venue-capacity-chart/"
chrome pamm_chrome        "https://www.pamm.org/en/event-spaces/"
chrome pamm_host_chrome   "https://www.pamm.org/en/host/"
chrome mbcc_chrome        "https://www.miamibeachconvention.com/plan-an-event/venue-rentals/"
