#!/usr/bin/env bash
# Fetch Miami candidate pages. Usage: ./fetch.sh
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="captures/${name}.${ext}"
  local code
  code=$(curl -sS -L --compressed --max-time 45 -A "$UA" -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.${ext}.err")
  printf '%-28s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
: > captures/fetch_status.txt
fetch cosuite_event       "https://cosuite.com/event-space"
fetch element_brickell    "https://www.marriott.com/en-us/hotels/miaek-element-miami-brickell/events/"
fetch historymiami_event  "https://museumofmiami.org/about-us/plan-your-event-at-hmm/"
fetch pamm_spaces         "https://www.pamm.org/en/event-spaces/"
fetch frost_rentals       "https://www.frostscience.org/meetings-and-event-rentals/"
fetch frost_catalog       "https://www.frostscience.org/wp-content/uploads/2025/07/Event-Catalog-2025.pdf" pdf
fetch mdpls_reserve       "https://mdpls.org/miami-dade-public-library-system/room-reservation"
fetch mdpls_main          "https://mdpls.org/miami-dade-public-library-system/branch-main"
fetch olympia_rental      "https://www.theolympiatheater.org/rental"
fetch lab_host            "https://thelabmiami.com/host"
fetch mana_rentals        "https://manacontemporary.com/venue-rental/"
fetch superblue_events    "https://www.superblue.com/private-events"
fetch rubell_events       "https://rubellmuseum.org/private-events"
fetch moore_events        "https://themooremiami.com/private-events"
fetch ica_rental          "https://icamiami.org/venue-rental/"
fetch graffiti_events     "https://museumofgraffiti.com/private-events/"
fetch nws_rent            "https://www.nws.edu/rent-nws/rent-overview/"
fetch lincoln_events      "https://www.1111lincolnrd.com/event-space"
fetch lincoln_ratecard    "https://prod-partyslate.s3.amazonaws.com/prices-pdf/297/pdf-cb7a36c9-1214-40c1-8e98-96ce6dfde100.pdf" pdf
fetch mbcc_rentals        "https://www.miamibeachconvention.com/plan-an-event/venue-rentals/"
fetch mbgarden_rentals    "https://www.mbgarden.org/rentals"
fetch bandshell_rental    "https://www.northbeachbandshell.com/rental"
fetch mdpls_miamibeach    "https://mdpls.org/miami-dade-public-library-system/branch-miami-beach-regional"
fetch colony_rental       "https://www.colonytheatre.com/rental"
fetch ocinema_rental      "https://ocineamiami.com/rental"
fetch gables_museum       "https://coralgablesmuseum.org/weddingsandprivateevents/"
fetch um_shalala          "https://studentcenter.miami.edu/events/index.html"
fetch lowe_rental         "https://www.lowemuseum.org/venue-rental/"
fetch actors_rental       "https://www.actorsplayhouse.org/rental"
fetch biltmore_meetings   "https://www.biltmorehotel.com/meetings-events/"
fetch books_events        "https://www.booksandbooks.com/events/"
