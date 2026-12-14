# Flag assets

Thirty-nine public-domain national flag SVGs used as the city chip on `index.html`.
Every file is stored locally under `assets/flags/<country-code>.svg`; nothing is
hotlinked and no page loads an image from another origin.

- **Source:** `https://flagcdn.com/<code>.svg` — Flagpedia's CDN (`flagpedia.net`).
  Retrieved 2026-11-24 for the H3 direction mockups and copied unchanged from
  `local/mockups/home-v2/images/flags/` into this directory.
- **Licence: public domain.** Flagpedia states that its flag images are in the
  public domain (exempt from copyright); `<code>` is the ISO 3166-1 alpha-2
  country code.
- **Geometry:** the SVGs keep their own source coordinates and aspect ratios
  (viewBoxes from `8×5` to `9600×4800`; Hong Kong, Japan and Portugal carry
  `width`/`height` instead). The chip is a fixed 24×18 CSS box and each flag keeps
  its own aspect inside it, so no flag is stretched. Each `<img>` carries `alt=""`
  because the city name is the adjacent text; the flag adds recognition, not information.

## Files in use

- `ca.svg` — Canada (Montreal)
- `us.svg` — United States (Boston, New York, San Francisco)
- `hu.svg` — Hungary (Budapest)
- `ch.svg` — Switzerland (Geneva)
- `pt.svg` — Portugal (Lisbon)
- `pl.svg` — Poland (Warsaw)
- `hk.svg` — Hong Kong SAR
- `jp.svg` — Japan (Kyoto)
- `kr.svg` — South Korea (Seoul)
- `sg.svg` — Singapore
- `it.svg` — Italy (Milan)
- `se.svg` — Sweden (Stockholm), retrieved 2026-12-01 from the same `flagcdn.com`
  source and kept unchanged
- `es.svg` — Spain (Madrid), retrieved 2026-12-01 from the same `flagcdn.com`
  source and kept unchanged
- `gr.svg` — Greece (Athens), retrieved 2026-12-01 from the same `flagcdn.com`
  source and kept unchanged
- `au.svg` — Australia (Sydney), retrieved 2026-12-02 from the same `flagcdn.com`
  source and kept unchanged
- `vn.svg` — Vietnam (Ho Chi Minh City), retrieved 2026-12-02 from the same
  `flagcdn.com` source and kept unchanged
- `tw.svg` — Taiwan (Taipei), retrieved 2026-12-02 from the same `flagcdn.com`
  source and kept unchanged
- `cz.svg` — Czechia (Prague), retrieved 2026-12-02 from the same `flagcdn.com`
  source and kept unchanged
- `cn.svg` — China (Shanghai), retrieved 2026-12-02 from the same `flagcdn.com`
  source and kept unchanged
- `ro.svg` — Romania (Bucharest), retrieved 2026-12-02 from the same
  `flagcdn.com` source and kept unchanged
- `fr.svg` — France (Paris), retrieved 2026-12-05 from the same
  `flagcdn.com` source and kept unchanged
- `de.svg`, `my.svg`, `no.svg` and `th.svg` follow the same source and licence.
- `ar.svg` — Argentina (Buenos Aires), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `br.svg` — Brazil (Rio de Janeiro, São Paulo), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `cl.svg` — Chile (Santiago), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `id.svg` — Indonesia (Jakarta), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `ph.svg` — Philippines (Manila), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `tr.svg` — Turkey (Istanbul), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `qa.svg` — Qatar (Doha), retrieved 2026-12-11 from the same `flagcdn.com`
  source and kept unchanged
- `nl.svg` — Netherlands (Amsterdam), retrieved 2026-12-11 from the same
  `flagcdn.com` source and kept unchanged
- `lt.svg` — Lithuania (Vilnius), retrieved 2026-12-14 from the same
  `flagcdn.com` source and kept unchanged
- `ee.svg` — Estonia (Tallinn), retrieved 2026-12-14 from the same
  `flagcdn.com` source and kept unchanged
- `dk.svg` — Denmark (Copenhagen), retrieved 2026-12-14 from the same
  `flagcdn.com` source and kept unchanged

`plan-event/scripts/city_index.py` fails loudly if a city in
`research/published-cities.json` names a country code with no SVG here.
