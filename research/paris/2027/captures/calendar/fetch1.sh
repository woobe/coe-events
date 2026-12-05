#!/usr/bin/env bash
# Fetch Paris 2027 calendar official pages. Usage: ./fetch1.sh
set -u
cd "$(dirname "$0")"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
fetch() {
  local name="$1" url="$2" ext="${3:-html}"
  local out="${name}.${ext}"
  local code
  code=$(curl -sS -L --compressed --max-time 45 -A "$UA" \
    -H 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8' \
    -H 'Accept-Language: en-US,en;q=0.9,fr;q=0.8' \
    -o "$out" -w '%{http_code} %{size_download}' "$url" 2>"${name}.${ext}.err")
  printf '%-28s %s  %s\n' "$name" "$code" "$url" | tee -a fetch_status.txt
}
: > fetch_status.txt
fetch marathon_official      "https://www.asicsmarathondeparis.com/"
fetch hokasemi_official      "https://www.hokasemimarathondeparis.com/en"
fetch rolandgarros_official  "https://www.rolandgarros.com/en-us/"
fetch letour_official        "https://www.letour.fr/en/"
fetch vivatech_official      "https://vivatech.com/"
fetch siae_official          "https://www.siae.fr/en/"
fetch devoxx_official        "https://www.devoxx.fr/"
fetch signalweek_official    "https://www.signalweek.com/"
fetch raisesummit_official   "https://www.raisesummit.com/"
fetch machina_official       "https://machinasummit.com/"