#!/usr/bin/env python3
import json
from pathlib import Path

p = Path("communities.raw.json")
data = json.loads(p.read_text())

focus = {
    "Miami AI Hub": ["ai", "mixed"],
    "AI Tinkerers Miami": ["ai", "machine_learning"],
    "AI Professionals Miami": ["ai", "machine_learning"],
    "AI Builders Miami": ["ai", "other"],
    "Refresh Miami": ["mixed", "other"],
    "hello_miami": ["ai", "other"],
    "ÁgoraÑ": ["ai", "other"],
    "Purple Horizons — South Miami Tech Tuesday": ["mixed", "other"],
    "Miami BitDevs": ["web3", "other"],
    "CryptoMondays Miami": ["web3", "other"],
    "Web3 Miami Meetup by bd3.xyz": ["web3", "other"],
    "Startup Grind Miami": ["mixed", "other"],
    "PyData Miami / Miami Machine Learning Meetup": ["data_science", "machine_learning"],
}

labels = {
    "Miami AI Hub": "General inquiries and events email; partnership route through the eMerge Americas founder/Chief AI Officer",
    "AI Builders Miami": "Meetup group with organiser stage/demo route printed on event pages",
    "Miami BitDevs": "Organiser email and Meetup link",
}

intermittent = {"AI Professionals Miami", "AI Builders Miami", "ÁgoraÑ", "Miami BitDevs",
                "Web3 Miami Meetup by bd3.xyz", "Startup Grind Miami",
                "PyData Miami / Miami Machine Learning Meetup"}

dates = {
    "Miami AI Hub": " The page prints 'Friday, October 23, 2026 · 10:00 AM–6:30 PM' for the Miami AI Summit at Loews Coral Gables Hotel.",
    "AI Tinkerers Miami": " The chapter page lists a Miami event on 'November 20, 2026'.",
    "Refresh Miami": " The Refresh Miami events calendar lists an in-person event on 'December 1 @ 6:00 pm - 9:00 pm' at Bougainvillea's Old Florida Tavern.",
    "hello_miami": " The Luma page data prints a start date of '2026-11-05T18:30:00-05:00' for the South Beach hack night at Moonlighter FabLab.",
    "Purple Horizons — South Miami Tech Tuesday": " The Refresh Miami events calendar lists 'South Miami Tech Tuesdays – presented by Purple Horizons' on 'December 1 @ 6:00 pm - 9:00 pm' at Bougainvillea's Old Florida Tavern.",
    "CryptoMondays Miami": " The page prints 'Mon, Nov 16 · 5:30 PM EST' with the venue 'The HUB @ Office Logic, 1501 Biscayne Blvd, Suite 501, Miami, FL 33132'.",
}

for rec in data:
    name = rec["group_name"]
    rec["focus_tags"] = focus[name]
    if name in labels:
        rec["contact_info"]["label"] = labels[name]
    if name in intermittent:
        rec["activity_status"] = "intermittent"
    if name in dates:
        rec["evidence"]["observed_facts"] = rec["evidence"]["observed_facts"].rstrip() + dates[name]

p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
print("patched", len(data), "records")
