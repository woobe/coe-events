# Community discovery log — Nagoya (nagoya-jp) 2027

Access date **2026-12-30**. Sources read in Japanese and English. **5** records written in `communities.raw.json`, every one with a public HTTP(S) contact route and a saved capture; canonical `validate_schema.py local_community` exit **0** (5 rows). No date is recommended.

## Lanes opened

- Organisation-owned sites for Nagoya tech, AI, Web3 and startup communities (`captures/comm_*.html`, `captures/comm_*.txt`).
- `fetchlog_all.json` records all blocked attempts verbatim: 403 on `comm_ml_nagoya`, `comm_llm_nagoya`, `comm_blockchain_nagoya`, `comm_blockchain_study`, `comm_jedai_nagoya`; those groups are excluded from contact-route records.
- Required event-source lane checked separately: `miragather.com` family (403 Cloudflare shells), `aitinkerers.org/all_cities` (200 challenge/JS shell, 0 occurrences of "Nagoya"), `luma.com/decentralized_ai_events?period=past` (200 JS shell, no dated event text). None yielded a Nagoya community record.

## Records

- Nagoya.Tech — contact `https://nagoya.tech/contact` (`captures/comm_nagoyatech_contact.html`); homepage `captures/comm_nagoyatech.html` prints 「Our mission: to bring Central Japan's tech community together!」 and links Discord/Facebook/Instagram.
- NAGOYA AI YOUTH CAMP — contact `https://ayc-nagoya.com/` (`captures/comm_ayc.html`); page prints `contact@ayc-nagoya.com`, kept as a note rather than in `contact_info`.
- NAGOYA INNOVATOR'S GARAGE — contact `https://garage-nagoya.or.jp/contact/` (`captures/comm_garage.html`).
- NGK 名古屋合同懇親会 — contact `https://nagoya-godo-konshinkai.github.io/ngk2027s` (`captures/comm_ngk2027s.html`); also its own dated 2027 event capture.
- SWAN｜Social Web3 Association Nagoya — contact `http://swa-n.jp/` (`captures/comm_swan.txt`); page prints 「Contact us」「メールアドレスをコピー」 and 「運営事務局 株式会社DAOWORKS 株式会社R-pro」, with the email value hidden behind a JS copy button.

## Classification

- All 5 records carry `activity_status: intermittent` because no capture proves an in-person activity dated within 12 months of 2026-12-30; each carries a verification question about current in-person activity.
- All 5 carry `cohost_open: false` and `cohost_evidence_phrase: null` because no own-page phrase explicitly invites co-hosting; absence of evidence is not recorded as a negative claim.
- `contact_info` uses only public HTTP(S) routes; no email, phone, guessed or deep-search route appears in `contact_info`.

## Declared gaps

1. 5 community pages returned 403 and are excluded from the contact-route set (`fetchlog_all.json`).
2. SWAN's contact address is hidden behind a JS copy button; only the official site route is recorded.
3. No group prints a public member count or cadence; `member_size_public`, `cadence` and `typical_venue` are null in all 5 records.
4. No group prints a co-host-open phrase; co-host interest is unverified.
