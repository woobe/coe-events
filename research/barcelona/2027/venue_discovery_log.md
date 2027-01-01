# Venue discovery log — Barcelona 2027

Access date **2026-12-24**. Sources read in Catalan, Spanish and English. Work root `/home/joe/repo_dev/coe-events`, research only.

## Lanes opened

| Lane | Opened | Result |
|---|---|---|
| Venue-owned sites (search + direct fetch) | yes | the only lane that produced scored records |
| Saved geocoder responses (`captures/geo_*.json`) | yes | 10 numeric coordinates, 3 failures (503 / q-parameter) |
| Photon street pins | yes | Diputació street pin; Travessera de Gràcia street pin |

## Records by cluster

| Cluster | Records | shortlist_ready | lead | Coordinates |
|---|---|---|---|---|
| Eixample | 6 | 0 | 6 | 4 |
| Gràcia | 6 | 0 | 6 | 3 |
| Ciutat Vella | 6 | 0 | 6 | 1 |
| Poblenou / 22@ | 6 | 0 | 6 | 2 |
| **Total** | **24** | **0** | **24** | **10** |

## Rules applied

- Every coordinate comes from a saved geocoder response, or the pin is marked unsourced.
- Every number in prose equals what the JSON and captures contain.
- A claim with no capture behind it is written as `unknown`.
- Catering, food delivery and alcohol are three separate yes/no/unknown checks per room.
- School-break spans are copied verbatim from the approved registry row, never from prose.
- Never recommend a date.

## Closed

- Google for Startups Campus Barcelona — closed end of 2025, kept and separated in `venues.closed.json`.

## Declared gaps

1. 14 of 24 venue pins are unsourced (no saved geocoder response).
2. No venue prints a confirmed recording capability.
3. The Social Hub, Utopicus, HolaPlace and Roof Agency prices are on request or not printed in the captures.
4. The `ES:barcelona` school row `Vacances d'estiu` (2027-06-22 → 2027-09-07) is flagged `needs_human_verify` — recorded as a declared gap.
5. No operator image naming any room was captured; every room carries a declared photo gap.
