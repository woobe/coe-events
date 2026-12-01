from pathlib import Path
caps = Path('captures')
stems = ['com_agora','ev_aiweek_hs','ev_aiweek_launch','iconic_contact','lab_about','lab_contact',
         'lab_contact-us','lab_contact2','lab_contact_hs','lab_contact_json','lab_home','lab_host-event',
         'lab_membership','mind_about','mind_contact','mind_contact-us','mind_contact2','mind_space',
         'mindwarehouse_contact','mindwarehouse_reserve','newman_home','newman_site','refresh_events']
lines = ["", "## Additional probe files (supporting, not record sources)", ""]
for s in stems:
    errs = list(caps.glob(s + '.*.err'))
    status = 'captured'
    url = ''
    if errs:
        first = errs[0].read_text(errors='replace').strip().splitlines()
        if first:
            status = first[0].strip()
    # find the URL from fetch_status if present
    for ln in (caps / 'fetch_status.txt').read_text().splitlines():
        parts = ln.split()
        if parts and parts[0] == s and len(parts) >= 4:
            url = parts[3]
    lines.append(f"- `{s}` — {status} — {url or 'URL in the capture body / operator page'}")
lines.append("")
with open(caps / 'INDEX.md', 'a') as f:
    f.write("\n".join(lines))
print('appended', len(stems), 'probe entries')
