import json
from pathlib import Path
from collections import Counter
BASE = Path(__file__).resolve().parent
G = json.loads((BASE / 'captures/geo/summary.json').read_text())
print(len(G), Counter(v.get('tier') for v in G.values()))
for k, v in G.items():
    print(k, v.get('tier'), v.get('lat'), v.get('lon'))
