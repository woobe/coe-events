#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
fetch() {
  local name="$1" url="$2"
  local out="captures/${name}.html" code
  code=$(curl -sS -L --compressed --max-time 60 -A "$UA" -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"captures/${name}.err")
  printf '%-26s %s  %s\n' "$name" "$code" "$url" | tee -a captures/fetch_status.txt
}
fetch com_hello_luma    "https://luma.com/hello-7dyn"
fetch com_hello_luma2   "https://luma.com/hello-39lf"
fetch com_web3miami     "https://luma.com/web3miami"
fetch com_cryptomondays "https://www.meetup.com/cryptomondaysmiami/"
fetch com_purple        "https://purplehorizons.io/events"
fetch hist_weddings     "https://temp.historymiami.org/weddings-special-occasions/"
fetch newman_catering   "https://www.newmanalumnicenter.com/catering-event-services"
fetch newman_map        "https://www.newmanalumnicenter.com/map-parking-directions"
