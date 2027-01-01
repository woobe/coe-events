#!/usr/bin/env bash
# Capture batch for Doha 2027 events research (card t_ceb7d20a).
# Usage: bash _fetch1.sh   (run from research/doha/2027/)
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

fetch "https://qatar.websummit.com/" "websummit_qatar_home.html"
fetch "https://www.gco.gov.qa/en/media-centre/major-events/web-summit-qatar/overview/" "gco_websummit_overview.html"
fetch "https://www.qatareconomicforum.com/" "qef_home.html"
fetch "https://wtatennis.com/tournaments/1003/doha/2027" "wta_doha_2027.html"
fetch "https://www.atptour.com/-/media/files/calendar-pdfs/2026/2027-atp-tour-calendar-14-january-2026-updated.pdf" "atp_calendar_2027.pdf"
fetch "https://www.europeantour.com/dpworld-tour/qatar-masters-2027/" "qatar_masters_2027.html"
fetch "https://www.formula1.com/en/racing/2027/qatar" "f1_qatar_gp_2027.html"
fetch "https://qatar.worldsummit.ai/" "worldsummit_ai_qatar_home.html"
fetch "https://www.dohaais.com/" "doha_ai_security.html"
fetch "https://qna.org.qa/en/News-Area/News/2026-7/7/doha-hosts-annual-strategic-meeting-ahead-of-web-summit-qatar-2027" "qna_wsq_strategic_meeting.html"
fetch "https://www.sportstourismnews.com/qatar-targets-sports-travellers-with-packed-2026-2027-events-calendar/" "qatar_sports_calendar_2627.html"
fetch "http://iared.org/Conference/8390/GCNBCDG/" "iared_gcnbcdg.html"
echo "DONE batch 1"
