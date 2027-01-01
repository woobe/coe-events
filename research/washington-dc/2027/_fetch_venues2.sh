#!/bin/bash
# DC V2 venue fetch batch 2 — retries + Wayback fallbacks. Card t_9c7d056d.
cd "$(dirname "$0")" || exit 2
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
LOG="captures/_fetchlog_venues.jsonl"
fetch() {
  slug="$1"; file="$2"; url="$3"
  mkdir -p "captures/venues/$slug"
  out="captures/venues/$slug/$file"
  code=$(curl -sS -L --max-time 60 -A "$UA" --compressed -o "$out" -w "%{http_code}" "$url" 2>>"captures/_fetcherr_venues.txt")
  bytes=$(wc -c < "$out" 2>/dev/null || echo 0)
  sha=$(sha256sum "$out" 2>/dev/null | cut -d' ' -f1)
  ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  printf '{"file":"venues/%s/%s","url":"%s","http_status":"%s","bytes":%s,"sha256":"%s","fetched_at":"%s"}\n' \
    "$slug" "$file" "$url" "$code" "$bytes" "$sha" "$ts" >> "$LOG"
  echo "$code $slug/$file $url"
}
# direct retries
fetch capital-turnaround rentals.html "https://capitalturnaround.com/rentals/"
fetch capital-turnaround home.html "https://capitalturnaround.com/"
fetch station-dc events.html "https://stationdc.org/events"
fetch station-dc home.html "https://stationdc.com/"
# Wayback fallbacks for curl-blocked operator pages
fetch national-press-club wayback-event-facilities.html "https://web.archive.org/web/2026/https://www.press.org/event-facilities"
fetch national-press-club wayback-host-your-event.html "https://web.archive.org/web/2026/https://www.press.org/host-your-event-national-press-club"
fetch national-press-club wayback-room-specs-pricing-2020.pdf "https://web.archive.org/web/2026/https://www.press.org/sites/default/files/2020-04/NPC_Room_Specs_Pricing_2020.pdf"
fetch sixth-and-i wayback-rentals.html "https://web.archive.org/web/2026/https://www.sixthandi.org/rentals/"
fetch sixth-and-i wayback-floorplans.html "https://web.archive.org/web/2026/https://www.sixthandi.org/rentals/photos-floor-plans/"
fetch union-market wayback-venues.html "https://web.archive.org/web/2026/https://unionmarketdc.com/venues"
fetch national-union-building wayback-direct-booking.html "https://web.archive.org/web/2026/https://nationalunionbuildingdc.com/direct-booking"
fetch national-union-building wayback-host-your-event.html "https://web.archive.org/web/2026/https://nationalunionbuildingdc.com/host-your-event"
fetch national-union-building wayback-privateevents.html "https://web.archive.org/web/2026/https://nationalunionbuildingdc.com/privateevents"
echo DONE