import re
from pathlib import Path
base = Path('.')
caps = base / 'captures'
missing = []
for line in (caps / 'INDEX.md').read_text().splitlines():
    m = re.match(r"- `([a-z0-9_-]+)` —", line)
    if m:
        name = m.group(1)
        if not any(caps.glob(name + '.*')):
            missing.append(name)
print('missing entries:', missing if missing else 'none')
# files not listed
listed = set()
for line in (caps / 'INDEX.md').read_text().splitlines():
    m = re.match(r"- `([a-z0-9_-]+)` —", line)
    if m:
        listed.add(m.group(1))
unlisted = sorted({p.name.split('.')[0] for p in caps.iterdir()
                   if p.is_file() and not p.name.endswith(('.txt', '.err', '.md', '.tsv', '.pdf'))
                   and p.name.split('.')[0] not in listed})
print('unlisted capture stems:', unlisted[:30])
