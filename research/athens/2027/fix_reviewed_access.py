import json
from pathlib import Path
p = Path(__file__).resolve().parent / 'reviewed-inputs.json'
d = json.loads(p.read_text())
d['local_requirements']['access'] = (
 'Seven records print an accessibility statement (Cycladic Museum: "All Museum areas are friendly and accessible to people with '
 'mobility disabilities" across its four rooms; Impact Hub Athens Hub Deck and Workshop Room: "accessible and friendly for people '
 'with mobility disabilities"; Technopolis catalogue: "accessibility for the disabled persons"). The other 16 records print none; '
 'that is an unprinted field, not an assumed no, and it stays a verification question at booking.')
p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print('patched access note')
