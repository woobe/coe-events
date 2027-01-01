import json, glob, collections
d = json.load(open('/home/joe/repo_dev/coe-events/research/dubai/2027/candidates.json'))
print('EVENT_CONTEXT:')
print(json.dumps(d['event_context'], indent=1))
kinds = collections.Counter()
for f in glob.glob('/home/joe/repo_dev/coe-events/research/chicago/2027/venues/*.json'):
    r = json.load(open(f))
    for k in r.get('verification_question_kinds', []):
        kinds[k] += 1
print('KINDS:', dict(kinds))
raw = open('/home/joe/repo_dev/coe-events/research/chicago/2027/venues/1871.json').read()
print('FORMAT sample:', repr(raw[:80]))
print('candidate_source sample:', json.dumps(json.load(open('/home/joe/repo_dev/coe-events/research/chicago/2027/venues/1871.json'))['candidate_source'], indent=1)[:600])