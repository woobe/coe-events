import json
p = 'calendar_conflicts.json'
d = json.load(open(p))
add = {
    1: " Logistics: the show occupies the Miami Beach Convention Center and competes for Miami Beach hotel rooms and the crypto audience.",
    2: " Logistics: a two-day downtown AI conference competing for the same AI engineering audience.",
    3: " Logistics: the Convention Center show absorbs the corporate AI audience in mid-May.",
    7: " Logistics: a five-day investor and founder programme competing for the startup audience.",
}
for i, s in add.items():
    d[i]['evidence']['observed_facts'] = d[i]['evidence']['observed_facts'].rstrip() + s
with open(p, 'w') as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
    f.write('\n')
print('ok')
