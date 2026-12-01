#!/usr/bin/env bash
# Athens fetch round 4.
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
fetch meropion_home     "https://www.meropion.com/"
fetch goldenage_conf    "https://hotelgoldenage.com/el/athens-synedria-ekdiloseis/"
fetch loco_events       "https://www.thisisloco.gr/events-page/"
fetch electra_alkyoni   "https://www.electrahotels.gr/en/hotels/electra-palace-athens/events/alkyoni/"
fetch electra_events_el "https://www.electrahotels.gr/el/hotels/electra-palace-athens/events/"
fetch ih_contact        "https://athens.impacthub.net/contact?lang=en"
python3 extract.py captures/meropion_home.html captures/goldenage_conf.html captures/loco_events.html captures/electra_alkyoni.html captures/electra_events_el.html captures/ih_contact.html > captures/extract_round4.log 2>&1
tail -2 captures/extract_round4.log
