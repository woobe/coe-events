#!/bin/bash
# DC V2 venue fetch batch — card t_9c7d056d. Saves raw HTML/PDF under captures/venues/<slug>/
# and appends one JSON line per fetch to captures/_fetchlog_venues.jsonl.
cd "$(dirname "$0")" || exit 2
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36 coe-events-research/1.0"
LOG="captures/_fetchlog_venues.jsonl"
fetch() {
  slug="$1"; file="$2"; url="$3"
  mkdir -p "captures/venues/$slug"
  out="captures/venues/$slug/$file"
  code=$(curl -sS -L --max-time 60 -A "$UA" -o "$out" -w "%{http_code}" "$url" 2>>"captures/_fetcherr_venues.txt")
  bytes=$(wc -c < "$out" 2>/dev/null || echo 0)
  sha=$(sha256sum "$out" 2>/dev/null | cut -d' ' -f1)
  ts=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  printf '{"file":"venues/%s/%s","url":"%s","http_status":"%s","bytes":%s,"sha256":"%s","fetched_at":"%s"}\n' \
    "$slug" "$file" "$url" "$code" "$bytes" "$sha" "$ts" >> "$LOG"
  echo "$code $slug/$file $url"
}
fetch convene-hamilton-square main.html "https://convene.com/locations/washington-dc/600-14th-street-nw"
fetch convene-hamilton-square forum-north.html "https://convene.com/locations/washington-dc/600-14th-street-nw/meeting-rooms/600-14th-street-nw-forum-north"
fetch national-press-club event-facilities.html "https://www.press.org/event-facilities"
fetch national-press-club host-your-event.html "https://www.press.org/host-your-event-national-press-club"
fetch national-press-club room-specs-pricing-2020.pdf "https://www.press.org/sites/default/files/2020-04/NPC_Room_Specs_Pricing_2020.pdf"
fetch capital-turnaround rentals.html "https://capitalturnaround.com/rentals/"
fetch capital-turnaround home.html "https://capitalturnaround.com/"
fetch pubkey-dc book.html "https://dc.pubkey.com/book"
fetch pubkey-dc events.html "https://dc.pubkey.com/events"
fetch pubkey-dc locations.html "https://pubkey.com/locations"
fetch sixth-and-i rentals.html "https://www.sixthandi.org/rentals/"
fetch sixth-and-i floorplans.html "https://www.sixthandi.org/rentals/photos-floor-plans/"
fetch the-hamilton private-events.html "https://live.thehamiltondc.com/private-events/"
fetch the-hamilton pepacket.pdf "https://live.thehamiltondc.com/wp-content/uploads/2023/09/Jan2026PEPacket.pdf"
fetch national-union-building direct-booking.html "https://nationalunionbuildingdc.com/direct-booking"
fetch national-union-building host-your-event.html "https://nationalunionbuildingdc.com/host-your-event"
fetch national-union-building privateevents.html "https://nationalunionbuildingdc.com/privateevents"
fetch union-market venues.html "https://unionmarketdc.com/venues"
fetch rrb meetings.html "https://rrbitc.com/meetings-special-events/"
fetch washington-convention-center home.html "https://www.washconventionctr.com/"
fetch washington-hilton meetings.html "https://www.washingtonhilton.com/meetings/"
echo DONE