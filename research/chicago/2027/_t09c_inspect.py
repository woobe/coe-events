#!/usr/bin/env python3
"""Inspect schema of photo-verdicts.part1.json (batch 1 precedent)."""
import json, os

base = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(os.path.join(base, 'photo-verdicts.part1.json')))
print('TOP TYPE:', type(p).__name__)
if isinstance(p, dict):
    print('TOP KEYS:', list(p.keys()))
    for k, v in p.items():
        print('=== venue key:', k, '| type:', type(v).__name__)
        if isinstance(v, dict):
            print('   subkeys:', list(v.keys()))
            for sk, sv in v.items():
                print('   --', sk, ':', json.dumps(sv)[:400])
        elif isinstance(v, list):
            print('   list len:', len(v))
            if v:
                print('   first item keys:', list(v[0].keys()) if isinstance(v[0], dict) else v[0])
                print('   first item:', json.dumps(v[0])[:800])
        break  # just first venue to keep output small
elif isinstance(p, list):
    print('list len:', len(p))
    print('first item:', json.dumps(p[0])[:800])
