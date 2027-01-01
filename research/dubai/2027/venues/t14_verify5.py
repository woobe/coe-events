"""T14: full schema_note of a Dubai record + locate validate_schema.py repo-wide."""
import json, subprocess

ROOT = '/home/joe/repo_dev/coe-events'
d = json.load(open(f'{ROOT}/research/dubai/2027/venues/alserkal-avenue.json'))
print("Dubai schema_note FULL:")
print(d['schema_note'])
print()

r = subprocess.run(['bash', '-c',
                    "find /home/joe/repo_dev -maxdepth 5 -name 'validate_schema.py' -not -path '*/.git/*' 2>/dev/null; "
                    "find /home/joe/.hermes -maxdepth 6 -name 'validate_schema.py' 2>/dev/null | head -5"],
                   capture_output=True, text=True, timeout=120)
print("validate_schema.py found at:")
print(r.stdout or "(none)")