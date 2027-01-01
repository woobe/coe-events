import sys
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14cap import fetch
JOBS = [
    ('alserkal-avenue', 'contact-us.html', 'https://alserkal.online/contact-us'),
    ('alserkal-avenue', 'opening-hours.html', 'https://alserkal.online/opening-hours'),
    ('alserkal-avenue', 'plan-your-visit.html', 'https://alserkal.online/plan-your-visit'),
    ('alserkal-avenue', 'venue-warehouse-46.html', 'https://alserkal.online/venue/warehouse-46'),
    ('alserkal-avenue', 'venue-a1-space.html', 'https://alserkal.online/venue/a1-space'),
    ('alserkal-avenue', 'venue-jossa-space.html', 'https://alserkal.online/venue/jossa-space'),
    ('alserkal-avenue', 'venue-the-yard.html', 'https://alserkal.online/venue/the-yard'),
    ('alserkal-avenue', 'venue-concrete.html', 'https://alserkal.online/venue/concrete'),
]
for slug, name, url in JOBS:
    code, rel = fetch(slug, name, url)
    print(f'{code:5s} {slug}/{name}')