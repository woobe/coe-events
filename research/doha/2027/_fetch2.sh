#!/usr/bin/env bash
# Capture batch 2 for Doha 2027 events research (card t_ceb7d20a).
set -u
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG="_fetchlog.jsonl"
mkdir -p captures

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

fetch "https://www.ironman.com/races/im703-doha" "ironman_doha.html"
fetch "https://www.artbasel.com/qatar" "artbasel_qatar.html"
fetch "https://www.dohafilm.com/en/funding-industry/qumra" "dfi_qumra.html"
fetch "https://qatar.websummit.com/tracks/ai-summit" "websummit_ai_track.html"
fetch "https://www.fiba.basketball/en/events/fiba-basketball-world-cup-2027" "fiba_wc_2027.html"
fetch "https://dohamarathonooredoo.com/en/" "doha_marathon.html"
fetch "https://visitqatar.com/intl-en/events-calendar" "visitqatar_calendar.html"
fetch "https://eatdoha.savrli.com/events" "eatdoha_events.html"
fetch "https://www.iloveqatar.net/events/sports/ironman-70-3-doha-2027" "iloveqatar_ironman.html"
fetch "https://web.archive.org/web/2026/https://www.gco.gov.qa/en/media-centre/major-events/web-summit-qatar/overview/" "gco_websummit_wayback.html"
fetch "https://web.archive.org/web/2026/https://www.atptour.com/-/media/files/calendar-pdfs/2026/2027-atp-tour-calendar-14-january-2026-updated.pdf" "atp_calendar_2027_wayback.pdf"
fetch "https://www.luminik.io/events/industry/ai-ml/" "luminik_ai_ml.html"
echo "DONE batch 2"
