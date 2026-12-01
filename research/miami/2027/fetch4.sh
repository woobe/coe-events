#!/usr/bin/env bash
set -u
cd "$(dirname "$0")"
HS=~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell
grab() {
  local name="$1" url="$2"
  "$HS" --no-sandbox --disable-gpu --virtual-time-budget=40000 --dump-dom "$url" > "captures/${name}.html" 2>"captures/${name}.hs.err"
  printf '%-28s HS %s  %s\n' "$name" "$(wc -c < "captures/${name}.html")" "$url" | tee -a captures/fetch_status.txt
}
grab pamm_spaces_hs      "https://www.pamm.org/en/event-spaces/"
grab pamm_host_hs        "https://www.pamm.org/en/host/"
grab cg_museum_hs        "https://coralgablesmuseum.org/weddingsandprivateevents/"
grab mbcc_rentals_hs     "https://www.miamibeachconvention.com/plan-an-event/venue-rentals/"
grab books_events_hs     "https://www.booksandbooks.com/events/"
grab colony_hs           "https://www.colonytheatre.com/"
grab ocinema_hs          "https://ocineamiami.com/"
grab um_studentcenter_hs "https://studentcenter.miami.edu/"
grab lowe_hs             "https://www.lowemuseum.org/venue-rental/"
grab moore_hs            "https://themooremiami.com/private-events"
grab ica_hs              "https://icamiami.org/venue-rental/"
grab graffiti_hs         "https://museumofgraffiti.com/private-events/"
grab mbcc_home_hs        "https://www.miamibeachconvention.com/"
