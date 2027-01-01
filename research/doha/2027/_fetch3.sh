#!/usr/bin/env bash
# Capture batch 3 for Doha 2027 events research (card t_ceb7d20a).
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog.jsonl"

fetch() {
  local url="$1" slug="$2"
  local out="captures/${slug}"
  local meta
  meta=$(curl -sL --max-time 60 -A "$UA" \
    -H "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8" \
    -H "Accept-Language: en-US,en;q=0.9" \
    --compressed -o "$out" -w "%{http_code} %{size_download} %{url_effective}" "$url" 2>>_fetcherr.txt)
  local code=$(echo "$meta" | awk '{print $1}')
  local bytes=$(echo "$meta" | awk '{print $2}')
  local eff=$(echo "$meta" | awk '{print $3}')
  printf '{"ts":"%s","url":"%s","effective_url":"%s","slug":"%s","http_code":"%s","bytes":%s}\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$url" "$eff" "$slug" "$code" "$bytes" >> "$LOG"
  echo "$slug: $code $bytes"
}

fetch "https://www.olympic.qa/media-center/qatar-olympic-committee-opens-registration-2027-half-marathon" "qoc_half_marathon.html"
fetch "https://visitqatar.com/intl-en/events-calendar/ironman" "visitqatar_ironman.html"
fetch "https://dohaforum.org/" "dohaforum_home.html"
fetch "https://www.atptour.com/en/tournaments" "atp_tournaments.html"
fetch "https://www.qatartennis.org/" "qtf_tennis.html"
fetch "https://hashtagweb3.com/web-summit-qatar-doha" "hashtagweb3_wsq.html"
fetch "https://r.jina.ai/https://www.ironman.com/races/im703-doha" "ironman_jina.txt"
echo "DONE batch 3"
