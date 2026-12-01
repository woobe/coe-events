import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'city_input.json'
d = json.loads(p.read_text())
old = ('23 rooms from 12 operators were assessed across Koukaki/Acropolis (2), Syntagma/Kolonaki (6), Ilisia (2), '
       'Psirri/Omonia/Patission (7), Gazi (2), Marousi (2) and Piraeus (1).')
new = ('23 rooms from 12 operators were assessed across Koukaki/Acropolis (2), Syntagma/Kolonaki (6), Ilisia (2), '
       'Psirri/Omonia/Patission (7), Gazi (2), Marousi (2), Piraeus (1) and the central Fidiou Street block (1).')
done = False
for i, q in enumerate(d['open_questions']):
    if old in q:
        d['open_questions'][i] = q.replace(old, new)
        done = True
p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print('patched', done)
