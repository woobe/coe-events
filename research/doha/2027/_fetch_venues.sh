#!/usr/bin/env bash
# Capture batch for Doha 2027 VENUE DEPTH (card t_ac57226c, DOHA V2).
# Usage: bash _fetch_venues.sh   (run from research/doha/2027/)
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog_venues.jsonl"

fetch() {
  local url="$1" out="$2"
  mkdir -p "$(dirname "$out")"
  local meta
  meta=$(curl -sL --max-time 60 -A "$UA" \
    -H "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8" \
    -H "Accept-Language: en-US,en;q=0.9" \
    --compressed -o "$out" -w "%{http_code} %{size_download} %{url_effective}" "$url" 2>>_fetcherr_venues.txt)
  local code=$(echo "$meta" | awk '{print $1}')
  local bytes=$(echo "$meta" | awk '{print $2}')
  local eff=$(echo "$meta" | awk '{print $3}')
  printf '{"ts":"%s","url":"%s","effective_url":"%s","out":"%s","http_code":"%s","bytes":%s}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$eff" "$out" "$code" "$bytes" >> "$LOG"
  echo "$out: $code $bytes"
}

# --- DECC (lead: doha-ev-wsq-2027) ---
fetch "https://www.decc.qa/" "captures/venues/decc/decc_home.html"
fetch "https://www.decc.qa/organizers/meeting-suites/" "captures/venues/decc/decc_meeting_suites.html"
fetch "https://www.decc.qa/organizers/" "captures/venues/decc/decc_organizers.html"
fetch "https://hukoomi.gov.qa/en/services/book-decc-spaces-and-services" "captures/venues/decc/decc_hukoomi_booking.html"

# --- QNCC (lead: doha-ev-halal-2027) ---
fetch "https://www.qncc.qa/" "captures/venues/qncc/qncc_home.html"
fetch "https://www.qncc.qa/meetingrooms" "captures/venues/qncc/qncc_meetingrooms.html"
fetch "https://www.qncc.qa/the-venue" "captures/venues/qncc/qncc_the_venue.html"
fetch "https://www.qncc.qa/conferencehall" "captures/venues/qncc/qncc_conferencehall.html"

# --- Msheireb Downtown / Doha Design District (lead: doha-ev-artbasel-2027) ---
fetch "https://www.msheireb.com/work/book-a-venue/" "captures/venues/msheireb/msheireb_book_a_venue.html"
fetch "https://www.ddd.com.qa/spaces/" "captures/venues/msheireb/ddd_spaces.html"
fetch "https://www.ddd.com.qa/space/atrium/" "captures/venues/msheireb/ddd_atrium.html"
fetch "https://www.msheireb.com/wp-content/uploads/2025/09/Msheireb-Venue-Hire-Brochure-1.pdf" "captures/venues/msheireb/msheireb_venue_hire_brochure.pdf"

# --- Aspire (lead: doha-ev-one-2027) ---
fetch "https://booking.aspirezone.qa/venues" "captures/venues/aspire/aspire_booking_venues.html"
fetch "https://www.aspirezone.qa/en/venues-and-facilities/aspire-dome" "captures/venues/aspire/aspire_dome.html"
fetch "https://www.aspirezone.qa/en/venues-and-facilities" "captures/venues/aspire/aspire_venues_index.html"

# --- Khalifa International Tennis and Squash Complex (leads: doha-ev-wta-2027, doha-ev-atp-2027) ---
fetch "https://visitqatar.com/intl-en/things-to-do/adventure-sports/sports-venues/khalifa-international-tennis-and-squash-complex" "captures/venues/khalifa/khalifa_visitqatar.html"
fetch "https://event.clinic/venues/khalifa-international-tennis-and-squash-complex/" "captures/venues/khalifa/khalifa_eventclinic.html"
fetch "https://venuewise.com/venue/khalifa-tennis-and-squash-complex" "captures/venues/khalifa/khalifa_venuewise.html"

# --- Doha Golf Club (lead: doha-ev-qm-2027) ---
fetch "https://www.dohagolfclub.com/" "captures/venues/golf/golf_home.html"
fetch "https://www.dohagolfclub.com/corporate_events_and_team_building" "captures/venues/golf/golf_corporate_events.html"

# --- Old Doha Port / Qatar Museums venues (lead: doha-ev-ironman-2027) ---
fetch "https://qm.org.qa/en/host-your-event/" "captures/venues/old-doha-port/qm_host_your_event.html"
fetch "https://qm.org.qa/en/host-your-event/mia-park-venue-hire/" "captures/venues/old-doha-port/qm_mia_park.html"
fetch "https://nmoq.org.qa/en/about-us/venue-rentals/" "captures/venues/old-doha-port/nmo_venue_rentals.html"

# --- Lusail International Circuit (lead: doha-ev-f1-2027) ---
fetch "https://lcsc.qa/circuit-and-venue-hire" "captures/venues/lusail-circuit/lcsc_venue_hire.html"
fetch "https://lcsc.qa/en/article/4/THE-CLUB" "captures/venues/lusail-circuit/lcsc_the_club.html"
fetch "https://lcsc.qa/en/article/3/RENT-THE-CIRCUIT" "captures/venues/lusail-circuit/lcsc_rent_the_circuit.html"

# --- FIBA 2027 arenas (lead: doha-ev-fiba-2027) ---
fetch "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/al-janoub-arena" "captures/venues/al-janoub/aljanoub_fiba.html"
fetch "https://www.qfa.qa/en/stadium-venue/al-janoub-stadium" "captures/venues/al-janoub/aljanoub_qfa.html"
fetch "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/lusail-arena" "captures/venues/lusail-stadium/lusailstadium_fiba.html"
fetch "https://www.qfa.qa/en/stadium-venue/lusail-stadium" "captures/venues/lusail-stadium/lusailstadium_qfa.html"
fetch "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/al-attiyah-arena" "captures/venues/al-attiyah/attiyah_fiba.html"
fetch "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027/event-guide/venues/duhail-arena" "captures/venues/duhail/duhail_fiba.html"
fetch "https://venuewise.com/venue/duhail-handball-sports-hall" "captures/venues/duhail/duhail_venuewise.html"
fetch "https://venuewise.com/venue/ali-bin-hamad-al-attiyah-arena" "captures/venues/al-attiyah/attiyah_venuewise.html"

echo "DONE batch venues"