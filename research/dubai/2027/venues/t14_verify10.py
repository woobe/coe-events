"""T14: precedent semantics check — capacity fields + question kinds + candidate_source shape."""
import json, glob

ROOT = '/home/joe/repo_dev/coe-events'
chi = json.load(open(f'{ROOT}/research/chicago/2027/venues/1871.json'))
print("CHICAGO capacity_comfortable:", chi.get('capacity_comfortable'))
print("CHICAGO capacity_basis:", str(chi.get('capacity_basis'))[:200])
print("CHICAGO capacity_public_stated[0]:", json.dumps(chi['capacity_public_stated'][0] if chi['capacity_public_stated'] else None)[:250])
print("CHICAGO question kinds:", chi.get('verification_question_kinds'))
print("CHICAGO candidate_source:", json.dumps(chi.get('candidate_source'), indent=1)[:400])
print("CHICAGO transit:", json.dumps(chi.get('transit'), indent=1)[:400])

dub = json.load(open(f'{ROOT}/research/dubai/2027/venues/alserkal-avenue.json'))
print("\nDUBAI alserkal question kinds:", dub.get('verification_question_kinds'))
print("DUBAI alserkal transit:", json.dumps(dub.get('transit'), indent=1)[:400])