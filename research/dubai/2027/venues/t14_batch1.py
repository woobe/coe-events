#!/usr/bin/env python3
"""T14 batch-1: capture primary pages for all 24 T13 leads + FX rate."""
import sys
sys.path.insert(0, '/home/joe/repo_dev/coe-events/research/dubai/2027/venues')
from t14cap import fetch
import subprocess, os, json, datetime

ROOT = '/home/joe/repo_dev/coe-events/research/dubai/2027'

# FX capture: AED->USD dated rate (open.er-api.com, ECB-independent daily update)
fx_out = os.path.join(ROOT, 'captures/venues/fx-aed-usd-2026-12-07.json')
r = subprocess.run(['curl', '-sS', '--max-time', '30', 'https://open.er-api.com/v6/latest/AED'],
                   capture_output=True, text=True)
with open(fx_out, 'w') as f:
    f.write(r.stdout)
try:
    d = json.loads(r.stdout)
    print('FX:', d.get('result'), 'AED->USD', d.get('rates', {}).get('USD'), 'updated', d.get('time_last_update_utc'))
except Exception as e:
    print('FX PARSE FAIL', e)

JOBS = [
    ('alserkal-avenue', 'venues-page.html', 'https://alserkal.online/venues'),
    ('the-fridge-warehouse', 'home.html', 'https://www.thefridgewarehouse.com/'),
    ('the-junction-dubai', 'venue-hire.html', 'https://www.thejunctiondubai.com/venue-hire'),
    ('slate-goshi-city', 'home.html', 'https://www.slatethespace.com/'),
    ('warehouse-four', 'home.html', 'https://www.warehousefour.com/'),
    ('wh6', 'home.html', 'https://www.wh6.ae/'),
    ('soulful-industrial-warehouse', 'storefront-listing.html', 'https://www.thestorefront.com/spaces/united-arab-emirates/dubai/dubai/59501-soulful-industrial-warehouse-venue'),
    ('eventspace-warehouse', 'home.html', 'https://eventspace.ae/'),
    ('dubai-opera', 'venue-hire.html', 'https://www.dubaiopera.com/en/venue-hire'),
    ('address-downtown', 'events.html', 'https://www.addresshotels.com/en/hotels/address-downtown/events/'),
    ('address-sky-view', 'events.html', 'https://www.addresshotels.com/en/hotels/address-sky-view/events/'),
    ('palace-downtown', 'events.html', 'https://www.addresshotels.com/en/hotels/palace-downtown/events/'),
    ('conrad-dubai', 'meetingsbooker.html', 'https://www.meetingsbooker.com/ae/en/meeting-rooms-conference-facilities-in/conrad-dubai'),
    ('sofitel-dubai-downtown', 'meetings-rooms.html', 'https://www.sofitel-dubai-downtown.com/meetings/meetings-rooms/'),
    ('jw-marriott-marquis-dubai', 'events.html', 'https://www.marriott.com/en-us/hotels/dxbjw-jw-marriott-marquis-hotel-dubai/events/'),
    ('dwtc-meeting-rooms', 'meeting-rooms.html', 'https://www.dwtc.com/en/organise/meeting-rooms/'),
    ('etihad-museum', 'booking-form.html', 'https://dubaiculture.gov.ae/en/e-services-forms/venue-booking-request-form'),
    ('the-executive-centre-dubai', 'listing.html', 'https://executivecentre.com/event-space-venue/listing/?city=dubai'),
    ('difc-venues-portal', 'portal.html', 'https://venues.difc.com/'),
    ('unbox-community-bay-square', 'meeting-spaces.html', 'https://unboxinc.com/membership/meeting-spaces/'),
    ('renaissance-business-bay', 'events.html', 'https://www.marriott.com/en-us/hotels/dxbrb-renaissance-business-bay-hotel-dubai/events/'),
    ('park-regis-business-bay', 'meetings-events.html', 'https://www.parkregisbusinessbay.com/meetings-events/'),
    ('anantara-downtown-dubai', 'cvent-listing.html', 'https://www.cvent.com/meeting-event-planning/united-arab-emirates/dubai/venues'),
    ('delano-dubai', 'cvent-listing.html', 'https://www.cvent.com/meeting-event-planning/united-arab-emirates/dubai/venues'),
]
for slug, name, url in JOBS:
    code, rel = fetch(slug, name, url)
    print(f'{code:5s} {slug}/{name}')