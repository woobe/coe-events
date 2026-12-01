#!/usr/bin/env bash
# Fetch round 9: Stone Soup event space (Exarchia edge). Usage: ./fetch9.sh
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
fetch ex_stonesoup_event "https://www.stonesoup.io/event-space/"
fetch ex_stonesoup_rooms "https://www.stonesoup.io/meeting-rooms/"
for f in captures/ex_stonesoup_event.html captures/ex_stonesoup_rooms.html; do
  [ -s "$f" ] && python3 extract.py "$f"
done
