#!/usr/bin/env bash
# Fetch Athens candidate pages (round 1: discovery). Usage: ./fetch1.sh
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
: > captures/fetch_status.txt
fetch amr_home         "https://www.athensmeetingrooms.com/"
fetch capbc_rooms      "https://capitalbusinesscenter.gr/meeting-rooms/"
fetch piraeus_bc       "https://serviced-office.gr/services/conference-hall/?lang=en"
fetch vios_meeting     "https://vios.gr/el/meeting-rooms/"
fetch vios_home        "https://vios.gr/en/"
fetch electra_events   "https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/"
fetch technopolis_old  "https://old.cityofathens.gr/en/technopolis-venues-0"
fetch technopolis_rent "https://athens-technopolis.gr/index.php/en/event-space-rental"
fetch ih_spaces        "https://athens.impacthub.net/our-spaces?lang=en"
fetch ih_eventspaces   "https://athens.impacthub.net/_event-spaces?lang=en"
fetch ih_book          "https://athens.impacthub.net/book-a-space?lang=en"
fetch acropolis_hire   "https://theacropolismuseum.gr/en/node/677"
fetch thf_hire         "https://thf.gr/en/venue-hire"
fetch megaron_home     "https://www.megaron.gr/en/"
fetch cycladic_home    "https://www.cycladic.gr/en/"
fetch goulandris_home  "https://goulandris.gr/en/"
fetch hau_home         "https://www.hau.gr/"
fetch athenscentre_home "https://www.athenscentre.gr/"
fetch sixdogs_home     "https://www.sixdogs.gr/"
fetch ifg_home         "https://www.ifg.gr/"
fetch iicatene_home    "https://iicatene.esteri.it/"
fetch aueb_home        "https://www.aueb.gr/en"
fetch acg_home         "https://www.acg.edu/"
fetch wyndham_home     "https://www.wyndhamgrandathens.com/"
fetch conservatoire_home "https://www.athensconservatoire.gr/"
fetch snfcc_home       "https://www.snfcc.org/en"
fetch onassis_venue    "https://www.onassis.org/el/whats-on/venues"
python3 extract.py captures/*.html > captures/extract_round1.log 2>&1
tail -3 captures/extract_round1.log
