import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
A = '2026-12-01'
CITY = 'athens-gr'

C = []

def add(**kw):
    C.append(kw)

# 1 Athens AI / ML / CV Meetup
add(group_name='Athens AI, Machine Learning and Computer Vision Meetup',
    network='AI, Machine Learning and Computer Vision Meetup Network (59 groups)',
    city_slug=CITY, focus_tags=['ai', 'machine_learning', 'data_science'],
    activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Meetup group page with organiser messaging and talk-submission route', 'url': 'https://www.meetup.com/athens-ai-machine-learning-data-science/'},
    member_size_public=1482,
    cadence='Group page prints "Every week we bring you a diverse set of speakers"; the listed upcoming sessions are network-wide online events',
    typical_venue=None,
    source_url='https://www.meetup.com/athens-ai-machine-learning-data-science/',
    source_title='Athens AI, Machine Learning and Computer Vision Meetup | Meetup (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm whether the group runs in-person Athens sessions and where; every upcoming event printed on the page on 2026-12-01 is marked "Online".',
        'Confirm whether the chapter would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 1,482 figure is the group\'s Meetup member count. The page lists a Dec 8 2026 workshop and a Dec 10 2026 meetup, both "Online" and shared across 55-57 network groups, so no dated in-person Athens activity is evidenced.',
    evidence={'observed_facts': 'The page prints "Athens, GR — 1,482 members", "Part of AI, Machine Learning and Computer Vision Meetup Network - 59 groups", "Every week we bring you a diverse set of speakers working at the cutting edge of AI, machine learning, robotics and computer vision" and "Interested in speaking at a future event? Submit a talk!". The listed events are "Dec 8 - How to Let Long-tail Guide Your 3D Annotation Workshop ... Online ... 59 attendees from 57 groups" and "Dec 10 - AI, ML and Computer Vision Meetup ... Online ... 234 attendees from 55 groups".',
              'inference': 'A large AI Meetup audience by Athens standards, but the captured activity is a network-wide online programme, so the local in-person cadence is unproven.'})

# 2 AI Community Athens
add(group_name='AI Community Athens Meetup', network='independent', city_slug=CITY,
    focus_tags=['ai'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Meetup group page with organiser messaging', 'url': 'https://www.meetup.com/ai-community-athens-meetup/'},
    member_size_public=51, cadence=None, typical_venue=None,
    source_url='https://www.meetup.com/ai-community-athens-meetup/',
    source_title='AI Community Athens Meetup | Meetup (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm whether the group is still running events; the page prints "No upcoming events" on 2026-12-01.',
        'Confirm whether it would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='A small (51-member) group with no upcoming event printed. Kept as a lead, not as an active community.',
    evidence={'observed_facts': 'The page prints "This group is for developers, engineers, researchers, and anyone curious about building with AI" and "51 members"; the events block prints "No upcoming events".',
              'inference': 'Too small and too quiet to plan around on its own, but it is an explicitly AI-focused Athens group with a public contact route.'})

# 3 AI Tinkerers Athens
add(group_name='AI Tinkerers Athens', network='AI Tinkerers', city_slug=CITY,
    focus_tags=['ai', 'machine_learning'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Chapter page with event list and organiser contact', 'url': 'https://athens.aitinkerers.org/'},
    member_size_public=None,
    cadence='Chapter page lists Athens as an active city; no next-event date is printed',
    typical_venue=None,
    source_url='https://athens.aitinkerers.org/',
    source_title='AI Events in Athens | AI Tinkerers Meetups 2026 (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the Athens chapter\'s next in-person event, venue and member count; the page prints no Athens event date and no local member figure.',
        'Confirm whether the chapter would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 281-city and 147,000+ member figures are network claims, not an Athens count. The chapter is listed among 281 cities with an organiser but no scheduled next event in the capture.',
    evidence={'observed_facts': 'The page prints "AI Events in Athens | AI Tinkerers Meetups 2026", "The Athens chapter is part of a 281-city global network with 147,000+ members" and, in the city list, "Athens — Organizers: ****" with no "Next" date (other cities show "Next: Wed", "Next: Dec 8").',
              'inference': 'A global builder network with an Athens chapter shell; without a dated local event it cannot be graded active.'})

# 4 Mindstone Athens
add(group_name='Mindstone Athens', network='Mindstone', city_slug=CITY,
    focus_tags=['ai', 'machine_learning'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Mindstone community event page with registration route', 'url': 'https://community.mindstone.com/events/mindstone-athens-october-ai-meetup-2026'},
    member_size_public=None,
    cadence='Page describes a monthly meetup ("Join us once a month")',
    typical_venue='Epignosis HQ, Likourgou 1, Athina 105 51',
    source_url='https://community.mindstone.com/events/mindstone-athens-october-ai-meetup-2026',
    source_title='Mindstone Athens October AI Meetup — Mindstone community (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the exact date of the October 2026 Mindstone Athens meetup; the captured page prints the venue and agenda but no calendar date.',
        'Confirm the 2027 cadence and whether the group would promote or co-host a free AI×Web3 day.'],
    uncertainty_notes='The page URL and title identify an October 2026 edition and the page prints the venue, but no ISO or written date appears in the capture, so no activity date is asserted.',
    evidence={'observed_facts': 'The page prints "Mindstone Athens October AI Meetup", the venue "Epignosis HQ, Likourgou 1, Athina 105 51, Greece", "Welcome to the biggest Practical AI Meetup in Athens! Join us once a month ...", "This time we are happy to be also part of Startup Greece Week", a three-talk agenda ("What I Learned Building With LLMs", "How To Be More Productive Using AI", "What Does The Future Look Like With AI?") and "After the talks we\'ll have pizza, drinks, and time to connect".',
              'inference': 'A monthly practical-AI meetup with a named central Athens venue; the missing printed date is the only reason it is not graded active.'})

# 5 Athens Python Meetup
add(group_name='Athens Python Meetup', network='independent', city_slug=CITY,
    focus_tags=['data_science', 'other'], activity_status='active', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Luma event page with host contact route', 'url': 'https://luma.com/7i0fc499'},
    member_size_public=None, cadence='Recurring evening meetup with two sessions per night; 238 registered for the captured edition',
    typical_venue='City Unity College amphitheatre, Thiseos 15-17, Athens',
    source_url='https://luma.com/7i0fc499',
    source_title='Athens Python Meetup: Weaponizing Python + Template Injection Workshop · Luma (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the 2027 schedule and venue; the captured edition is dated Wednesday 2 December 2026 at City Unity College.',
        'Confirm whether the organisers would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='No public member count is printed; "238 Going" is the registration count for one event, not a membership figure.',
    evidence={'observed_facts': 'The Luma page prints "Athens Python Meetup: Weaponizing Python + Template Injection Workshop", "Hosted by Artemis Leonardou", "238 Going", "City Unity College (amphitheatre), Thiseos 15-17, Athens", "🗓 Wednesday 2 December, 19:00" and "Two sessions, one night, free entry". Activity date (ISO): 2026-12-02.',
              'inference': 'A free, in-person, technically serious developer meetup in central Athens with a public host-contact route; the strongest local builder audience found in this run.'})

# 6 GDG Athens
add(group_name='GDG Athens', network='Google Developer Groups', city_slug=CITY,
    focus_tags=['other', 'ai'], activity_status='active', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'GDG chapter page with join and event routes', 'url': 'https://gdg.community.dev/gdg-athens/'},
    member_size_public=380, cadence='Chapter events through 2026; DevFest Athens 2026 listed for 12 December 2026',
    typical_venue='egg – enter grow, Moschato (DevFest Athens 2026)',
    source_url='https://gdg.community.dev/gdg-athens/',
    source_title='Google Developer Groups GDG Athens (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the 2027 chapter calendar and venue; the captured page lists DevFest Athens 2026 on 12 December 2026 at egg – enter grow, Moschato.',
        'Confirm whether GDG Athens would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 380 figure is the chapter\'s "Group members" count. DevFest is dated 2026 and is not a 2027 calendar row.',
    evidence={'observed_facts': 'The page prints "Google Developer Groups GDG Athens", "380 Group members", "💪 Welcome to #GDGAthens! GDGs (Google Developer Groups) are local meetups for developers", and "DevFest 2026 is happening on December 12th at egg – enter grow go in Moschato, Greece." Activity date (ISO): 2026-12-12.',
              'inference': 'The clearest dated in-person developer event in Athens and a natural promotion partner for a builder audience.'})

# 7 Startup Grind Athens
add(group_name='Startup Grind Athens', network='Startup Grind', city_slug=CITY,
    focus_tags=['mixed', 'other'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Chapter page with organiser contact and event listing', 'url': 'https://www.startupgrind.com/athens/'},
    member_size_public=4682,
    cadence='Chapter page carries upcoming and past events; the captured upcoming event is virtual',
    typical_venue=None,
    source_url='https://www.startupgrind.com/athens/',
    source_title='Startup Grind Athens | Global Community for Entrepreneurs (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm whether the Athens chapter runs in-person events and where; the captured upcoming event is marked "Virtual Event (Free)".',
        'Confirm whether the chapter would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 4,682 figure is the chapter member count. The listed upcoming session on 24 November 2026 is virtual, and the past-event list carries no Athens venue.',
    evidence={'observed_facts': 'The page prints "Startup Grind Athens", "Athens — 4682 members", "Upcoming events — 2026年11月24日 Virtual Event (Free) The Best Story About Your Business Is the One You\'re Not Telling" and a "Past events" list including "Startup Grind Conference", "From Conviction to Reality: Lessons from Building AI Infrastructure Early" and "A conversation with Guy Kawasaki".',
              'inference': 'A large startup audience, but the captured activity is a global virtual session rather than an Athens room.'})

# 8 Open Coffee Athens
add(group_name='Open Coffee Athens', network='Open Coffee Greece', city_slug=CITY,
    focus_tags=['mixed'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Meetup group page with organiser messaging', 'url': 'https://www.meetup.com/open-coffee-athens/'},
    member_size_public=2841,
    cadence='Page states the meetup has run since 2007 and meets every month; no dated event is printed in the capture',
    typical_venue=None,
    source_url='https://www.meetup.com/open-coffee-athens/',
    source_title='Open Coffee Athens | Meetup (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the next Open Coffee Athens date and venue; the captured page prints past events only and no dated upcoming session.',
        'Confirm whether Open Coffee Athens would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 2,841 figure is the Meetup member count. The page\'s Greek description dates the series from 2007 and describes a monthly meeting, but Meetup\'s event list is rendered client-side and no date is in the capture.',
    evidence={'observed_facts': 'The page prints "Open Coffee Athens", "Athens, GR — 2,841 members", "4.8 • 139 ratings" and the Greek description "Οι Ελληνικές startups είναι εδώ. Από το 2007 έως σήμερα, το Open Coffee έχει καθιερωθεί ως το σημείο συνάντησης της startup κοινότητας. Κάθε μήνα, entrepreneurs και startup lovers ανανεώνουν το ραντεβού τους". The events tab prints a heading and "Events 0" with no listed date.',
              'inference': 'The longest-running startup meetup brand in Athens by its own description; the missing event list is a capture limitation, not evidence of inactivity, so it is graded intermittent rather than dormant.'})

# 9 Web3 Greece
add(group_name='Web3 Greece', network='independent', city_slug=CITY,
    focus_tags=['web3', 'crypto'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Meetup group page with organiser messaging', 'url': 'https://www.meetup.com/web3-greece/'},
    member_size_public=225, cadence=None, typical_venue=None,
    source_url='https://www.meetup.com/web3-greece/',
    source_title='Web3 Greece | Meetup (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the next Web3 Greece event date and venue; the captured page lists past events only.',
        'Confirm whether the group would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='A 225-member group with a public Meetup page; no dated upcoming event is in the capture.',
    evidence={'observed_facts': 'The page prints "Web3 Greece", "225 members" and "In this meetup group, we will get together to experiment, explore and learn how we can turn things around and make the web ours once again. Web3 is all about decentralization." The events block prints "Past events" with no dated upcoming session.',
              'inference': 'A small but topic-exact Web3 group in Athens; useful as a promotion channel, not yet as a co-host.'})

# 10 Bitcoin & Blockchain Tech Meetup Athens
add(group_name='Bitcoin & Blockchain Tech Meetup (Athens)', network='independent', city_slug=CITY,
    focus_tags=['crypto', 'web3'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Meetup group page with organiser messaging', 'url': 'https://www.meetup.com/blockchaingreece-0/'},
    member_size_public=3346, cadence=None, typical_venue=None,
    source_url='https://www.meetup.com/blockchaingreece-0/',
    source_title='Bitcoin & Blockchain Tech Meetup (Athens) | Meetup (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the next Athens Bitcoin and Blockchain meetup date and venue; the captured page lists past events only.',
        'Confirm whether the group would promote or co-host a free AI×Web3 day in 2027.'],
    uncertainty_notes='The 3,346 figure is the Meetup member count for the group; no dated upcoming event is in the capture.',
    evidence={'observed_facts': 'The page prints "Bitcoin & Blockchain Tech Meetup (Athens)", "3,346 members" and "The Athens Bitcoin & Blockchain Meetup is dedicated to providing a harassment-free experience for everyone". The events block prints "Past events" with no dated upcoming session.',
              'inference': 'The largest crypto-native audience found in Athens by member count, but the capture does not evidence a current in-person cadence.'})

# 11 SuiHub Athens
add(group_name='SuiHub Athens', network='SuiHub (Sui Foundation)', city_slug=CITY,
    focus_tags=['web3', 'mixed'], activity_status='intermittent', cohost_open=False, cohost_evidence_phrase=None,
    contact_info={'label': 'Hub site with events calendar, contact email and LinkedIn/Telegram routes', 'url': 'https://suihubathens.io/'},
    member_size_public=None,
    cadence='Events calendar prints 22 events in December 2026; coworking lounge open Mon-Fri 10:00-19:00',
    typical_venue='SuiHub Athens, Agiou Markou 22, Athina 105 60',
    source_url='https://suihubathens.io/events',
    source_title='Events · SuiHub Athens (fetched 2026-12-01)',
    accessed_on=A, needs_human_verify=True,
    verification_questions=[
        'Confirm the 2027 event calendar and whether the hub would host or promote a free AI×Web3 day; every dated event in the capture is December 2026, after the 2026-12-01 access date.',
        'Confirm the maximum standing or seated capacity of the hub floor; the site prints event counts but no venue headcount.'],
    uncertainty_notes='No member count is published. The 288 figure on the coworking page is registered coworking users, not a community membership, so it is not recorded. The events calendar is dated but all December 2026 entries fall after the access date, so the schema\'s backward activity window cannot grade the group active.',
    evidence={'observed_facts': 'The homepage prints "SuiHub Athens", "Sui\'s flagship hub", "100+ Events Welcomed", "3,300+ Attendees", "SuiHub Athens, Greece Mon – Fri · 10:00 – 19:00" and "Request an event". The events page prints "December 2026", "22 events happening this month" and dated rows including "2 6:00 PM AI × Ecommerce: The Next Chapter of Shopping · Luma", "4 5:30 PM Commit Athens 2: a free evening hackathon", "7 6:00 PM Technotes Meetup · Luma" and "10 B 6:00 PM BrowserStack QA Meetup Group Athens". The coworking page prints "A free, open, community-driven workspace in the heart of Athens", "288 registered" and "Monday – Friday | 10:00 AM – 7:00 PM".',
              'inference': 'A working Web3 builder hub with a dense dated event calendar and a free coworking floor; it is the clearest Web3 venue-community anchor found in Athens, but the site publishes no room capacity and no room rate.'})

(BASE / 'communities.raw.json').write_text(json.dumps(C, ensure_ascii=False, indent=1))
print('communities', len(C), 'active', sum(1 for c in C if c['activity_status'] == 'active'))
