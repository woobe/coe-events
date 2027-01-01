import json
pf = json.load(open("/home/joe/repo_dev/coe-events/research/chicago/2027/_t09f_preflight.json"))
if isinstance(pf, dict):
    print("top-level keys:", list(pf.keys()))
    if "results" in pf:
        r = pf["results"]
        print("results is", type(r).__name__, "len", len(r) if hasattr(r, "__len__") else "?")
        if isinstance(r, list) and r:
            print("first entry idx:", r[0].get("idx"), "| keys:", sorted(r[0].keys()))
else:
    print("top-level is", type(pf).__name__, "len", len(pf))