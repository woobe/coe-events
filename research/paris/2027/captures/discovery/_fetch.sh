#!/usr/bin/env bash
# Discovery capture fetcher — Paris Run A (t_54a74426)
# Saves consulted source pages as HTML; logs HTTP code + effective URL per fetch.
set -u
DIR="/home/joe/repo_dev/coe-events/research/paris/2027/captures/discovery"
mkdir -p "$DIR"
LOG="$DIR/_fetch.log"
: > "$LOG"
UA="Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"

fetch() { # $1=safe-name $2=url
  local name="$1" url="$2"
  local out="$DIR/$name.html"
  local meta
  meta=$(curl -sSL -A "$UA" --max-time 40 -o "$out" -w "%{http_code} %{url_effective}" "$url" 2>>"$LOG")
  local code=${meta%% *}
  local size
  size=$(stat -c %s "$out" 2>/dev/null || echo 0)
  echo "$name | $code | $size | $meta | $url" >> "$LOG"
  echo "FETCHED $name code=$code size=$size"
}

fetch station-f-booking-faq        "https://faq.stationf.co/hc/en-us/articles/360006896813-Booking-a-Venue-at-STATION-F"
fetch liberte-living-lab-privateaser "https://privateaser.com/lieu/49317-liberte-living-lab"
fetch espace-batignolles-100p      "https://www.espace-batignolles.com/seminaire-paris/salle-seminaire-100-personnes"
fetch morning-laffitte             "https://www.morning.fr/en/evenementiel/laffitte"
fetch centquatre-104-location      "https://104.fr/location-d-espaces"
fetch gaite-lyrique-privatisation  "https://www.gaite-lyrique.net/privatisation/"
fetch villette-makerz              "https://villettemakerz.com/"
fetch woma                         "https://woma.fr/"
fetch dauphine-location-espaces    "https://dauphine.psl.eu/entreprise/location-espaces/salles-reunion-paris-16"
fetch sorbonne-universite-location "https://www.sorbonne-universite.fr/universite/location-despaces"
fetch sorbonne-location-espaces    "https://www.sorbonne.fr/la-sorbonne/location-espaces/"
fetch philanthro-lab-lochall       "https://loc-hall.fr/en/lieux/le-philanthro-lab"
fetch bpifrance-le-hub-location    "https://blog.lehub.bpifrance.fr/location-du-hub-bpi-france"
fetch chooseandwork-15-conference  "https://www.chooseandwork.fr/space/czw-p1398-conferencede45a100pers-salledeconference-paris"
fetch hotel-bowmann-abcsalles      "https://www.abcsalles.com/lieu/hotel-bowmann"
fetch galerie-art-concept-snapevent "https://www.snapevent.fr/location-de-salle/paris/galerie-art-concept-3789"
fetch artivistast-snapevent        "https://www.snapevent.fr/location-de-salle/paris/galerie-art-artivistast-4100"
fetch galerie-24b-abcsalles        "https://www.abcsalles.com/lieu/loft-24b"
fetch fondation-cartier-privatisations "https://www.fondationcartier.com/pages/privatisations"
fetch le14avenue-galerie           "https://www.le14avenue.com/salle-galerie"
fetch epita-kaspa-hackathon-gdg    "https://gdg.community.dev/events/details/google-gdg-on-campus-epita-paris-france-presents-hackathon-build-ai-on-kaspa/cohost-gdg-on-campus-epita-paris-france/"
fetch tour-initiale-finaxys        "https://finaxys.com/2026/09/hackathon-ia-by-finaxys/"
fetch hack-the-block-xrpl-commons  "https://www.xrpl-commons.org/hackathons/hack-the-block-2026-paris-blockchain-week-xrpl-hackathon"
fetch faiencerie-lesitedelevenementiel "https://lesitedelevenementiel.com/privatisation-location-la-faiencerie-paris-10e"
fetch faiencerie-snapevent         "https://snapevent.fr/location-de-salle/paris/faiencerie-3297"
fetch hack-the-block-yard          "https://www.yard.global/event/hack-the-block-2026/"
fetch afterwork-web3-avalon-allevents "https://allevents.in/paris/afterwork-web3-02-paris-onchain/100002005534317130"
fetch cryptomondays-paris          "https://cryptomondaysparis.org/"
fetch paris-ai-community           "https://parisaicommunity.tech/"
fetch impact-cafe-coworking-stc    "https://www.servethecity.paris/2025/02/01/impact-cafe-and-coworking/"
fetch ethereum-france-evenements   "https://ethereum-france.com/evenements/"
fetch necmergitur                  "https://necmergitur.xyz/"
echo "DONE $(date -u +%FT%TZ)" >> "$LOG"
