# Community discovery log — Sydney 2027

Access date 2026-12-02. Discovery layer only: a directory, aggregator or Luma discover page never proves a group's current activity. Every retained record cites the group's own page or its own Meetup chapter page.

## Query enumeration (3 web queries)

1. `Sydney AI meetup group 2026 events Luma "Sydney" AI community monthly` — surfaced Luma's Sydney AI discover page (not used as evidence), `claudecommunity.com.au/events`, `aievents.now/sydney/meetups` (aggregator, discovery only), `sydneyaimeetup.org`, `vibethursday.com` and `luma.com/neurips-sydney` (NeurIPS 2026 side events, not a local group).
2. `Meetup Sydney data science group "Sydney" machine learning meetup 2026` — surfaced `meetup.com/data-science-sydney` (now "Sydney AI + Data"), `dataengbytes.com/sydney`, `sydneyaimeetup.org` again, and a Medium-style directory article (`mlai.au`, not used as evidence).
3. `Sydney web3 meetup 2026 Ethereum Sydney crypto community events` — surfaced `meetup.com/web3sydney`, `meetup.com/ethsydney`, `meetup.com/blockchain-sydney`, `ethsydney.github.io`, `auscryptocon.com` (calendar lane) and the Ethereum Foundation meetup directory (discovery only).

A fourth query, `Stanton Library meeting room hire North Sydney fees capacity`, incidentally surfaced the North Sydney council directory, not a community group.

## Direct group-page fetches (12 page loads, 11 records retained)

| group page | loaded | retained as | activity |
|---|---|---|---|
| https://sydney.aitinkerers.org/ | 200 | AI Tinkerers Sydney | intermittent |
| https://sydneyaimeetup.org/ | 200 | Sydney AI Meetup | active |
| https://www.meetup.com/data-science-sydney/ | 200 | Sydney AI + Data | active |
| https://dataengbytes.com/sydney | 200 | DataEngBytes Sydney | active |
| https://gdg.community.dev/gdg-sydney/ | 200 | GDG Sydney | active |
| https://claudecommunity.com.au/events | 200 | Claude Community Australia — Sydney | active |
| https://vibethursday.com/ | 200 | Vibe Thursday | active |
| https://www.meetup.com/blockchain-sydney/ | 200 | Blockchain Sydney | active |
| https://ethsydney.github.io/ + https://www.meetup.com/ethsydney/ | 200 + 200 | ETHSydney | dormant |
| https://www.meetup.com/web3sydney/ | 200 | Web3 Sydney | dormant |
| https://www.startupgrind.com/sydney/ | 200 | Startup Grind Sydney | intermittent |

## Refused or unusable lanes

- **Guessed Meetup slugs** `meetup.com/pydata-sydney/` and `meetup.com/gdg-sydney/` both returned a "Group not found" page. The GDG group was found instead on `gdg.community.dev`; no PyData Sydney record is asserted because no live group page was located.
- **Agents and event aggregators** (`aievents.now`, `hiddenevents.online`, `agentconfs.com`, `all-conf.com`, `conferencegrid.com`) were used only to discover names. No record cites them.
- **NeurIPS 2026** (Sydney, 6-12 December 2026) is a conference, not a local community, and is out of the 2027 calendar; its side events were not recorded.
- **CryptoCon Sydney** organiser page was used for the calendar lane, not as a community record.

## Why the shape looks like this

Sydney's AI layer is **organiser-rich and builder-thin**: the strongest dated activity is in developer tooling meetups (Claude Community, GDG, DataEngBytes), one weekly coffee format (Vibe Thursday) and two university-linked series (Sydney AI Meetup, Sydney AI + Data at UTS). The Web3 layer is one large active monthly (Blockchain Sydney, 5,057 members) next to two dormant names (ETHSydney, Web3 Sydney) that are kept and labelled rather than silently dropped.

No group in this set publishes explicit co-host or venue-partnership language on the captured pages, so `cohost_open` is false on all eleven records and no co-host badge is claimed. Two public contact routes are stored per record at most, and no email address, phone number or private handle is stored anywhere in the JSON.
