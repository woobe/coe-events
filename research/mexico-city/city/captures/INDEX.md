# Captures — Mexico City five-city calendar cross-check (card t_9309092d, T40)

Generated 2026-12-09 (UTC) by jnr-research run 1162. READ-ONLY verification pass: this card wrote no capture files — it records the existing dated captures the cross-check reconciled against, with sha256 per capture (T31 Auckland precedent, card t_297bd90b; T21 Dubai contract, card t_7ec4c986).

## Pinned inputs (verified before checking)

- Target page `summary/mexico-city-summary.html` sha256 `ad00088b0bf8c895e8aeeafa04ac2e972e71dbc5ef68b4caf806cbef3dd3156f` — matches the card pin (T39, approved).
- Store `research/mexico-city/city/city.json` sha256 `26219d52731efbaa7641f3777bc1c6517d4dff4d4ce873622bc5b233c929367d` — matches the card pin prefix `26219d52731efbaa7641f377…` (T37).
- Registry: the store `holiday_registry` pin is `references/editions/school_holidays-c04e8293.json` sha256 `c04e8293567f258544970df84d60a8c14a37aa3c3d250f666268d482df5ced48` — the edition file matches the pin exactly in BOTH plan-event trees (live `~/.hermes/skills/plan-event/` + durable `~/repo_dev/hermes-skills/plan-event/`). The current registry `references/school_holidays.json` is sha256 `a2a180257ba5a00226077defaa1797a0f20739882cda05e1d6be54b2694008b7` in both trees, identical to edition `school_holidays-a2a18025.json`. The MX + MX:mexico-city rows (12 holiday rows + 4 coverage rows) are byte-identical across the two editions; the 7 ids added after c04e8293 (AE:abu-dhabi, AU-QLD, AU-QLD:brisbane, IN, IN-KA:bengaluru, US-GA, US-GA:atlanta) are all non-MX, 0 ids removed. The card body's `references/school_holidays.json` resolves tree-relative in the plan-event trees (same state T31 runs 982/983 recorded; the coe-events repo root carries no `references/` dir).
- Reference pages (the five-city reference set, T21/T31 precedent — JP/GR/NO/CZ/SG, five distinct countries), all `published` in `research/published-cities.json`, all parseable, script stderr 0 bytes (no substitution):
  - kyoto (jp) `summary/kyoto-summary.html` sha256 `b4c90a9afbfeba4b7da59a6b15d96bcf9ce957d2987b2681eed21f1af73f4a7c`
  - athens (gr) `summary/athens-summary.html` sha256 `bdecf83812071124ad7a14eeb769308cb4191c4c991a4b4b4a2cef1447928982`
  - oslo (no) `summary/oslo-summary.html` sha256 `c5a93e5fbc9692c5197df31e1ec7b0af3fa4df999831e75f0cb6b41a625e27c8`
  - prague (cz) `summary/prague-summary.html` sha256 `5dd89bcdbcea433f2fe7441d71686235da42c9d8e80247c17d3a6e78432a34dc`
  - singapore (sg) `summary/singapore-summary.html` sha256 `32d80656068894a8a91b9979da7233251368889e213ecc8fca8e80a0637891e7`

## T35 conflict captures (the card's permitted capture set)

`research/mexico-city/2027/captures/calendar/` — card t_06963de3 (T35), fetched 2026-12-08 (UTC) with curl + desktop UA; 127 fetches logged. Manifest files, sha256 each:

- `research/mexico-city/2027/captures/calendar/INDEX.md` sha256 `1e4bc954f6bba7d9f848a539dfaa065bb71007ed48654c6616f723cf0560a2ac`
- `research/mexico-city/2027/captures/calendar/_fetchlog.jsonl` sha256 `f6aa3396f220432370c82b97cbf54e72df2f5258902471777943b84a30de1651`
- `research/mexico-city/2027/captures/calendar/fetch_status.txt` sha256 `eb22828e30a268022d2236e7f16ddcfa3c4648cc38db9c3a9525f376094e44f6`
- `research/mexico-city/2027/captures/calendar/holiday_crossref.json` sha256 `0c12771f56f3203abf9ab3d5928b9aa62edf4d5bc3827ff0df1d535d46d77c75`
- `research/mexico-city/2027/calendar_conflicts.json` sha256 `299ce1d2452897ba136d511e7bbd78fa004543bf377af2ca9da831665e8b69e7` (== the T35 INDEX.md claim `299ce1d2…`, 72 records)

## Event source resolution (--strict-refs: every cited source resolves)

The store carries 72 events / 60 distinct evidence source_urls. **60/60 resolve via `research/mexico-city/2027/captures/calendar/_fetchlog.jsonl` to existing capture files** (0 unresolved, 0 heuristic-only). url → file → sha256:

- `https://articuladomx.com/ley-federal-del-trabajo/articulo-74` → `articuladomx_lft_art74.html` sha256 `d1594ae3ddf141cf673ec256b9b0596cfb32cf9d5a06c915de890d4599410458`
- `https://calendarioescolar.sep.gob.mx` → `sep_calendario_escolar_2026_2027.html` sha256 `8626d97ec0d397a2a68d4895defb02f0c6710cda8d91b78a0d4a0dc33f7268c3`
- `https://lu.ma/claude-enterprise` → `luma_claude_enterprise_feb12.html` sha256 `690f8543b1d3b8fb5ae3b1638707e086f5c55a3ea7e1929a7e8197371085aa6d`
- `https://lu.ma/claude-nyvq` → `luma_claude_workshop_jan23.html` sha256 `b070b5154c9ec8661b3a6fd633fac57b54e07258777b6cecbcc68e585d15dea8`
- `https://sidof.segob.gob.mx/notas/docFuente/5793645` → `sidof_acuerdo_07_07_26.html` sha256 `f6c8aa680bec59cbab2c56bbae8341e3c754cc54998d8358f6dfb4ca875cb96e`
- `https://www.eventbrite.co.uk/e/the-throne-of-the-system-raveology-2027-tickets-2004153453931` → `eb_event_2004153453931.html` sha256 `9d7d1e742d89f9ff13c8311605728c25479bd994b9f7fe64347ebbc3aab57f47`
- `https://www.eventbrite.com.au/e/bingo-loco-pinche-gringo-bbq-cdmx-sabado-16-de-enero-2026-tickets-2005308487668` → `eb_event_2005308487668.html` sha256 `4e1c3a6993ce60e4b989c6f63a35448850204e7486808d7df4bfa29b8e6bf400`
- `https://www.eventbrite.com.mx/e/2da-edicion-de-corriendo-con-causa-tickets-2005055962358` → `eb_event_2005055962358.html` sha256 `a8766fcfeb9f267a7fe9c136bfff20f7beece7da69864fe476d711d6ad140e6e`
- `https://www.eventbrite.com.mx/e/authentic-lucha-libre-tour-wrestling-school-pros-tacos-mezcal-tickets-2002998926709` → `eb_event_2002998926709.html` sha256 `11851341142204c27ca3535f532027a805bd365c96d6638967a32b57c88f1332`
- `https://www.eventbrite.com.mx/e/billets-degustation-de-mezcal-salsa-night-a-mexico-city-1992014879127` → `eb_event_1992014879127.html` sha256 `055713248b6ae03bc1a7c234a4afdf3403c8fc02774a2c11a711df435ab34ae7`
- `https://www.eventbrite.com.mx/e/billets-experience-mezcal-a-mexico-degustation-dune-heure-2005798076040` → `eb_event_2005798076040.html` sha256 `1516a20fac02a27032d706099ebddcefe237b3b4a1b112ac5a93e0a01dab2315`
- `https://www.eventbrite.com.mx/e/billets-experience-panier-pique-nique-tout-compris-pret-a-profiter-cdmx-1987563733631` → `eb_event_1987563733631.html` sha256 `f63d3aecffa701e4047e5a504100c40752d30ecd93fd6e61631545d85369e8bb`
- `https://www.eventbrite.com.mx/e/cata-de-mezcal-y-salsa-night-en-ciudad-de-mexico-tickets-1992012066715` → `eb_event_1992012066715.html` sha256 `01ebe73f51318cda913985688a73bdcb91645eecaa839654b99575f58fee5eb4`
- `https://www.eventbrite.com.mx/e/charly-mezcal-experience-mezcal-food-culture-in-mexico-city-tickets-2002178370403` → `eb_event_2002178370403.html` sha256 `f3b76b64bea3f86770066460507043a33754cb65b0b706b6b7bd4435c8630cc2`
- `https://www.eventbrite.com.mx/e/club-collage-experience-retratos-en-collage-tickets-2006006772256` → `eb_event_2006006772256.html` sha256 `aab1547ee0a8ecb57a373218766d79e4dbae6caf97085f3a0870d0ff0edb88f0`
- `https://www.eventbrite.com.mx/e/constelaciones-familiares-cdmx-roma-norte-se-representante-tickets-2006004277795` → `eb_event_2006004277795.html` sha256 `5525ada3267fe9e2d17e3348fea73b91e7aff28bc227660bc47fbd6baa3614af`
- `https://www.eventbrite.com.mx/e/constelaciones-familiares-cdmx-ven-como-representante-tickets-1999622315173` → `eb_event_1999622315173.html` sha256 `72570f3c3fea6e6ad7e8a40630317bae731dd6faeeaf6d956277435f83a250ee`
- `https://www.eventbrite.com.mx/e/daypass-casa-polanco-teva-wellness-tickets-1984087683672` → `eb_event_1984087683672.html` sha256 `329f605bfc493850b4208985b7c985f1c96ec69def14f944e84a912f12d9f81e`
- `https://www.eventbrite.com.mx/e/funny-friends-stand-up-comedy-showcase-tickets-1996648935715` → `eb_event_1996648935715.html` sha256 `23af4971ac5fc4b185774be42009e5c7f16d6103970c5f349726dd717e7bf876`
- `https://www.eventbrite.com.mx/e/kick-off-2027-zinzino-cdmx-tickets-2005996260816` → `eb_event_2005996260816.html` sha256 `b207db480b82cb9096f6a11594ca15446ea826b2350b07910dca4be3d062fa8d`
- `https://www.eventbrite.com.mx/e/le-tour-de-frankie-el-infierno-del-sur-2027-tickets-1994448280496` → `eb_event_1994448280496.html` sha256 `0a100e136187ede632e6d7510aa8cbdb91e7ac875d59ff543c94851f0ba6e6c6`
- `https://www.eventbrite.com.mx/e/leave-a-legacy-2027-tickets-2005421380333` → `eb_event_2005421380333.html` sha256 `9c2c3771477ecd747a4d264aa28bb42f43f16247d6d7288a35362758a37c11fa`
- `https://www.eventbrite.com.mx/e/mezcal-tasting-salsa-night-experience-in-mexico-city-tickets-1982327337429` → `eb_event_1982327337429.html` sha256 `ac3070ef10e321f6e7f0b8b1a074ca9ecfe2ef65334468c3fbacc906457d62d4`
- `https://www.eventbrite.com.mx/e/new-year-late-morning-recovery-brunch-at-la-terraza-tickets-2002081804572` → `eb_event_2002081804572.html` sha256 `ffba1f35e56d403ace7b1f3b11b3718dd8bfa002cdae1c4fe2472fb24ad579bd`
- `https://www.eventbrite.com.mx/e/paint-sip-workshop-drama-radio-bar-roma-norte-by-rban-tours-tickets-1992463611297` → `eb_event_1992463611297.html` sha256 `7378d215f34f4440147d3d2783b03dcb95065fc0c62d7f5a95db9f51f49f8af9`
- `https://www.eventbrite.com.mx/e/picnic-basket-all-inclusive-experience-ready-to-use-cdmx-rental-tickets-1995208681877` → `eb_event_1995208681877.html` sha256 `e5a94f76eccad138ddb98d4e77b2d68f3e973c673c42c1492f01cd8d4ad9a933`
- `https://www.eventbrite.com.mx/e/power-plunge-tickets-2004980481593` → `eb_event_2004980481593.html` sha256 `5caf01c1c86f523b86ac234547f3c30bf408a7b3a7943dacc94e6c09262a1783`
- `https://www.eventbrite.com.mx/e/pulque-mexican-flavors-experience-in-mexico-city-tickets-2004250313641` → `eb_event_2004250313641.html` sha256 `218041bb5a99bb8daf9896dbc593698ce2002af3584c05d8ec5121fcaa9fc141`
- `https://www.eventbrite.com.mx/e/salsa-night-experience-in-mexico-city-tickets-1978870118795` → `eb_event_1978870118795.html` sha256 `3f633fc3f0b14df5a1e0d6823e4e9675dcdc685c2ff589d8e58cb44e7d8c3dde`
- `https://www.eventbrite.com.mx/e/salsa-night-in-mexico-tickets-1978865293362` → `eb_event_1978865293362.html` sha256 `9fa468919b19c9ad6a6633e7ba18f501677eeff918c7dc2f49423fa022f1981b`
- `https://www.eventbrite.com.mx/e/saturday-lucha-libre-tacos-and-mezcal-in-downtown-night-fever-tickets-2001371995514` → `eb_event_2001371995514.html` sha256 `ec03244ec1fe5c3d3a612e16935b58f24f3e39137ae6163917c9e21e13a4bc96`
- `https://www.eventbrite.com.mx/e/speeddating-35-45-tickets-2005212857636` → `eb_event_2005212857636.html` sha256 `e3d91360d431cbea9b5a095e3b6372422b03c0630626640198d64b8bbe23f59f`
- `https://www.eventbrite.com.mx/e/sunset-music-sessions-alta-facha-la-fete-sauvage-tickets-2002399365405` → `eb_event_2002399365405.html` sha256 `acb7ef48b17cea9d2a9c0f7d71e350b4bc6562368e0c9b1c44d922c48366eea9`
- `https://www.eventbrite.com.mx/e/super-bowl-watch-party-2027-en-falling-piano-fabrica-tickets-2004314995105` → `eb_event_2004314995105.html` sha256 `ad6b13b9b063c53515aba969aa0bd7af191dee9ae963d30db11f454ab1b9f74a`
- `https://www.eventbrite.com.mx/e/taco-walking-tour-la-condesa-mexico-city-by-rban-tours-tickets-1992441415910` → `eb_event_1992441415910.html` sha256 `45a1012488046e8f392d860cd1a71f2eae99a0c1ffe674f30dcba6c465ae4058`
- `https://www.eventbrite.com.mx/e/taller-de-personalizacion-de-tenis-tickets-1985425074845` → `eb_event_1985425074845.html` sha256 `5a425a0fbb81331e4598511818400b510e2cd0bc2729978480804762e1b07508`
- `https://www.eventbrite.com.mx/e/the-mexico-city-pancakes-booze-art-show-tickets-2004784425183` → `eb_event_2004784425183.html` sha256 `87154deb4b8859bcfe732b314e3b7ecaa832079808423f4bf0fbef9b6575e1b9`
- `https://www.eventbrite.com.mx/e/urgehal-cdmx-tickets-1998710091688` → `eb_event_1998710091688.html` sha256 `c6eb8e7418b2b30ba6079d8917b40be0cbb945420f1d5df52b297327aacc1c9d`
- `https://www.eventbrite.com.mx/e/walking-tour-musical-de-discos-y-amigos-centro-historico-tickets-1988742646792` → `eb_event_1988742646792.html` sha256 `0a2c1c1ceb2ad181686613e930361bb64cf9bd1c1994049f9eeee428e13ee1bd`
- `https://www.eventbrite.com.mx/e/xochimilco-boat-party-social-experience-for-travelers-in-mexico-city-registration-1979058920506` → `eb_event_1979058920506.html` sha256 `b1124ae5bc17bce817bcde3733df599141a07aab72a9bc227847e1f085eab9d6`
- `https://www.eventbrite.com.mx/e/xochimilco-mexican-boat-party-with-guacamole-unlimited-drinks-tickets-1988868026807` → `eb_event_1988868026807.html` sha256 `e89e9f4cb70378f04f863dfe875a8056de76b8a2a8fbb9a3f7e5ad3dfe4b5cfe`
- `https://www.eventbrite.com/e/11o-congreso-tendencias-en-recursos-humanos-tickets-1998909729811` → `eb_event_1998909729811.html` sha256 `4332b7f6ea4ef5d80283f214649aaf12d4425d4f67242001f23d4d811d315645`
- `https://www.eventbrite.com/e/bhc-2027-annual-meeting-march-18-20-mexico-city-registration-2005636573983` → `eb_event_2005636573983.html` sha256 `6caa40ec7a8a35ab1e9db2fe21470e95e35ca622d750ebf9e8ac3ea042fbcbef`
- `https://www.eventbrite.com/e/campamento-desventura-doble-estreno-cdmx-tickets-2004805953575` → `eb_event_2004805953575.html` sha256 `ee6ef7c74f5beaf80200d8f3835c4cbac330ada0f3eb0e0215d829c75125d295`
- `https://www.eventbrite.com/e/cannabinoid-innovation-forum-tickets-1995562063852` → `eb_event_1995562063852.html` sha256 `14251c424e53a0a89082c5d21a9167cd456bf23d24cd2066b1a5608d06fa7c9c`
- `https://www.eventbrite.com/e/codechella-mexico-city-january-11th-14th-2027-tickets-1998929371560` → `eb_event_1998929371560.html` sha256 `dcd16fcfde1ee1fe687ff7bbda4db498f3058f424e7fd6ffb2bb20e156eb27fb`
- `https://www.eventbrite.com/e/el-pancakes-booze-art-show-mexico-city-tickets-2005668315924` → `eb_event_2005668315924.html` sha256 `b20b18e77e5f75dd149034196e50f8de13c0972191864bf304908a04d45ce7c1`
- `https://www.eventbrite.com/e/experiencia-atardecer-sobre-kayak-en-xochimilco-oculto-tickets-2004964426572` → `eb_event_2004964426572.html` sha256 `7265f0f62e382eec3e9c874c8df8ccf9d40f875da95272c69da78208c8bfab16`
- `https://www.eventbrite.com/e/experiencia-de-amanecer-sobre-kayak-en-xochimilco-oculto-tickets-2004963906015` → `eb_event_2004963906015.html` sha256 `512655ad4a76f3bbaad1de02aa1ba6cb21adfbac212cb9832c84edd67cc70c57`
- `https://www.eventbrite.com/e/kettlebell-101-simple-sinistertm-workshopciudad-de-mexico-mexico-tickets-2005997564716` → `eb_event_2005997564716.html` sha256 `16a02f29e98c6058934e815ac6fb28cd8edf7cad4048dbde787c32c1f2b3779f`
- `https://www.eventbrite.com/e/latin-american-pride-2027-tickets-2005518485778` → `eb_event_2005518485778.html` sha256 `bffe0ccf78f6f5d3bd225b2779c5a2a04395bd85c696b5797688534c360883d2`
- `https://www.eventbrite.com/e/mexico-tech-summit-tickets-96326080901` → `eb_event_96326080901.html` sha256 `94c387b08d1db5dbe0703190809b8e9b40d10842a8cb1fa783471473c3c912fa`
- `https://www.eventbrite.com/e/mujeres-en-tech-2027-ciudad-de-mexico-employer-ticket-englishspanish-tickets-1987119037533` → `eb_event_1987119037533.html` sha256 `a3e73df428af0a7f80cb8b5b0c00fe1a75192f22a6ccbfbe82bf5218c8d1c982`
- `https://www.eventbrite.com/e/mujeres-en-tech-ciudad-de-mexico-2027-outgeek-tickets-2003023806124` → `eb_event_2003023806124.html` sha256 `e0d64e6f677bd9af1b46d63c38234ef6f966e82ebca7392de18f8d2fb71ad508`
- `https://www.eventbrite.com/e/vip-latin-america-tour-april-21-may-4-2027-tickets-1991886200245` → `eb_event_1991886200245.html` sha256 `d0f035937e317e2278330d677c6904cc5c141dda22fdc81a5d1ff33933d820c7`
- `https://www.meetup.com/loqal-spanish/events/315439645` → `meetup_event_315439645.html` sha256 `318ce178db3275c96ffae8deef0b9914e839134b297dcf4d689139dbeeb2a1a2`
- `https://www.meetup.com/loqal-spanish/events/315439646` → `meetup_event_315439646.html` sha256 `91d22d5fd7a6a4a29b59d573bf2a6cd6733e5d3117a8316061a4c7344ee3cb62`
- `https://www.meetup.com/loqal-spanish/events/315439665` → `meetup_event_315439665.html` sha256 `d5c84bdf16e14194d31ebed13b124d32f1f661812ff4c28fbd1d33c1a8614fd2`
- `https://www.meetup.com/loqal-spanish/events/315439668` → `meetup_event_315439668.html` sha256 `4050fa77ba68132385e6dca1966f2d804465e498272ef74e52dd39f8a0b79fed`
- `https://www.meetup.com/thesocialclubmx/events/316337402` → `meetup_event_316337402.html` sha256 `5b77eafe6f5d4b89f7f452c169d82069c0aaf78fee6afcc5ecb223b8aa8267e5`

## MXH1 registry-source captures (plan-event `references/mx-captures/`)

Both trees byte-identical; filenames dated 2026-12-08 (== registry `accessed_on`); content-verified against the registry source URLs:

- `/home/joe/.hermes/skills/plan-event/references/mx-captures/ine-jornada-electoral-2027-2026-12-08.html` sha256 `d38f18d22c459ba8802b3a4d46e3c4ab3c4ef5fe7c40c5976b719fa4098e1933` — content check `ine.mx` + `Jornada Electoral` — captures the registry MX row 'Jornada electoral' 2027-06-06 source_url (`https://ine.mx/voto-y-elecciones/elecciones-2027/`)
- `/home/joe/.hermes/skills/plan-event/references/mx-captures/lft-art74-diputados-wayback-2026-12-08.pdf` sha256 `12f09393a1951a91c3f57f579bf611b034edf1a5f78cdbfb828e23ff3a9acbf7` — content check `%PDF` — captures the registry MX public-holiday source_url (Wayback snapshot `web.archive.org/web/20261208010646/https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf`, Ley Federal del Trabajo art. 74)
- `/home/joe/.hermes/skills/plan-event/references/mx-captures/sep-acuerdo-07-07-26-sidof-2026-12-08.html` sha256 `f6c8aa680bec59cbab2c56bbae8341e3c754cc54998d8358f6dfb4ca875cb96e` — content check `sidof` + `ACUERDO` — captures SEP Acuerdo 07/07/26 (DOF 15 July 2026), the registry school-calendar layer source
- `/home/joe/.hermes/skills/plan-event/references/mx-captures/sep-calendario-escolar-2026-2027-prensa-2026-12-08.html` sha256 `b06df295e62be9aa1d5007b16bfbf31cdc0a4cc93ee4231287f5d03d38d86d2d` — content check `sep.gob.mx` — captures the registry MX:mexico-city school-recess source_url (`https://educacionbasica.sep.gob.mx/publica-sep-calendario-escolar-2026-2027-para-educacion-basica-y-normal/`)
- `/home/joe/.hermes/skills/plan-event/references/mx-captures/sep-calendarioescolar-index-2026-2027-2026-12-08.html` sha256 `5bbe9b091d51592a285c9f71290468773e47958e6f16efe35fd2d76be443dd13` — content check `calendarioescolar` — captures the registry MX coverage source_url (`https://calendarioescolar.sep.gob.mx/`), incl. the declared 2027-2028 PENDING gap (never inferred)
- `/home/joe/.hermes/skills/plan-event/references/mx-captures/stps-dias-descanso-obligatorios-2026-12-08.html` sha256 `a558d960f266d107b8b5997c6ae4bdf9d2a5cecb9ca40678581cc865cad15e2b` — content check `gob.mx` — STPS mandatory-rest-days support capture

## Store supplement

`research/mexico-city/city/holiday-supplement.json` carries the MX layer the store build consumed (12 holiday rows + 4 coverage rows, jurisdictions MX + MX:mexico-city); verified byte-equal to the registry MX rows on all fields (see run log).

