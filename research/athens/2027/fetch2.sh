#!/usr/bin/env bash
# Athens fetch round 2: operator venue pages.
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
fetch tech_machineworks "https://athens-technopolis.gr/index.php/en/machine-works"
fetch tech_newretorts   "https://athens-technopolis.gr/index.php/en/new-retorts"
fetch tech_oldretorts   "https://athens-technopolis.gr/index.php/en/old-retorts"
fetch tech_purifier     "https://athens-technopolis.gr/index.php/en/purifier"
fetch tech_gasholder    "https://athens-technopolis.gr/index.php/en/gasholder-1-auditorium-miltiadis-evert"
fetch tech_courtyard    "https://athens-technopolis.gr/index.php/en/central-courtyard"
fetch tech_contact      "https://athens-technopolis.gr/index.php/en/contact-us-eng"
fetch tech_catalog      "https://athens-technopolis.gr/images/etairikos_katalogos/ETAIRIKOS_105X210_ENG_2024.pdf" pdf
fetch vios_eventspaces  "https://vios.gr/event-spaces/"
fetch vios_contact      "https://vios.gr/contact/"
fetch cycladic_hire     "https://cycladic.gr/en/diathesi-choron/"
fetch thf_hire_el       "https://thf.gr/diathesi-choron/"
fetch athenscentre_fac  "https://athenscentre.gr/facilities/"
fetch electra_room      "https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/electra/"
fetch amr_summit        "https://www.athensmeetingrooms.com/the-summit-room"
fetch amr_atlas         "https://www.athensmeetingrooms.com/atlas-room"
fetch amr_agora         "https://www.athensmeetingrooms.com/agora"
fetch amr_hall23        "https://www.athensmeetingrooms.com/hall2-3"
fetch amr_mainhall      "https://www.athensmeetingrooms.com/meeting-rooms"
fetch amr_athinas       "https://www.athensmeetingrooms.com/athinas-hall"
python3 extract.py captures/tech_*.html captures/vios_*.html captures/cycladic_hire.html captures/thf_hire_el.html captures/athenscentre_fac.html captures/electra_room.html captures/amr_*.html > captures/extract_round2.log 2>&1
tail -3 captures/extract_round2.log
