# Source uncertainty notes — Barcelona 2027

Access date **2026-12-24**. What is weak, what is inferred, and what a reader should not conclude.

## 1. Geocoder failures

- Two saved geocoder responses failed: `geo_C.+Crist%C3%B3bal+de.json` and `geo_Carrer+de+Pujades+94.json` returned HTTP 503; `geo_Av.+Portal+de+l%27%C.json` returned "q parameter is required". The 10 successful responses are used for coordinates; the failures are recorded, not retried.
- The Diputació pin is street-tier (no house number) — it fixes a street, not a door.

## 2. Prices

- Hourly rates are printed in EUR and converted at the ECB rate dated 2026-12-23 (EUR 1 = USD 1.0678) at the 8-hour fallback window.
- The Social Hub capture is a React shell head only: no price, capacity, screen or Wi-Fi statement was captured.
- The Roof Agency, HolaPlace and Utopicus prices are on request — no printed figure was captured.

## 3. Holidays

- The `ES:barcelona` school row `Vacances d'estiu` (2027-06-22 → 2027-09-07) is flagged `needs_human_verify` — recorded as a declared gap, never treated as settled.
- `ES` national public holidays are taken from the approved registry edition `school_holidays-07e70224.json`; school spans are copied verbatim from the registry row, never from prose.

## 4. Events

- The card's event sources were checked: `miragather.com`, `miragather.com/?tab=side`, `miragather.com/ai`, `aitinkerers.org/all_cities` (Barcelona filter) and `luma.com/decentralized_ai_events?period=past`. The miragather and aitinkerers captures are Cloudflare/challenge shells; the dated 2027 events rest on the chapter page (barcelona.aitinkerers.org) and the organiser page (aisummitbarcelona.com). The luma past view carries no 2027 Barcelona date.
- Every organiser-dated 2027 event appears in `calendar_conflicts.json` with its printed venue and source capture, or is declared excluded with the reason.
