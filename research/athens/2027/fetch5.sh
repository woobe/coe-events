#!/usr/bin/env bash
# Athens fetch round 5: communities.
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
fetch com_athens_ai_ml   "https://www.meetup.com/athens-ai-machine-learning-data-science/"
fetch com_ai_community   "https://www.meetup.com/ai-community-athens-meetup/"
fetch com_aitinkerers    "https://athens.aitinkerers.org/"
fetch com_mindstone      "https://community.mindstone.com/events/mindstone-athens-october-ai-meetup-2026"
fetch com_web3_greece    "https://www.meetup.com/web3-greece/"
fetch com_blockchain_gr  "https://www.meetup.com/blockchaingreece-0/"
fetch com_opencoffee     "https://www.meetup.com/open-coffee-athens/"
fetch com_orangegrove    "https://orangegrove.eu/"
fetch com_gdg_athens     "https://gdgathens.gr/"
fetch com_panathenea     "https://www.panathenea.org/panathnea-2026/side-events1/blockchain-and-web3-applications/"
fetch com_foundation     "https://foundation.gr/"
python3 extract.py captures/com_*.html > captures/extract_round5.log 2>&1
tail -2 captures/extract_round5.log
