#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="captures/${name}.${ext}" code
  code=$(curl -sS -L --compressed --max-time 60 -A "$UA" -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.${ext}.err")
  printf '%-28s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
fetch com_miamiaihub       "https://miamiaihub.com/"
fetch com_miamiaihub_ct    "https://miamiaihub.com/contact"
fetch com_aitinkerers      "https://miami.aitinkerers.org/"
fetch com_aiprofessionals  "https://www.meetup.com/miamiai/"
fetch com_aibuilders       "https://www.meetup.com/ai-builders-club/events"
fetch com_refresh          "https://refreshmiami.com/"
fetch com_refresh_ct       "https://refreshmiami.com/contact/"
fetch com_bitdevs          "https://miamibitdevs.org/"
fetch com_bitdevs_about    "https://miamibitdevs.org/about"
fetch com_startupgrind     "https://www.startupgrind.com/miami/"
fetch com_startupgrind2    "https://www.startupgrind.com/events/details/startup-grind-miami-presents-the-startup-grind-post-conference-reception-emerge-edition/"
fetch com_pydata           "https://www.meetup.com/miami-machine-learning-meetup/"
fetch com_hello            "https://refreshmiami.com/news/coding-cafecito-and-community-get-to-know-5-groups-powering-miamis-tech-scene/"
fetch ev_emerge            "https://emergeamericas.com/about/events/"
fetch ev_consensus         "https://consensus.coindesk.com/"
fetch ev_aiweek            "https://miamiaiweek.co/"
fetch ev_aiengineer        "https://ai.engineer/miami/2027"
fetch ev_ultra             "https://ultramusicfestival.com/festival-info"
fetch ev_miamiopen         "https://www.miamiopen.com/faq-items/when-is-the-2027-miami-open-presented-by-itau/"
fetch ev_marathon          "https://www.themiamimarathon.com/race/"
fetch ev_israeltech        "https://www.israeltechweek.com/agenda"
fetch ev_aidigital         "https://us.america-digital.com/"
