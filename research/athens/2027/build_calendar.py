import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
A = '2026-12-01'
CITY = 'athens-gr'
R = []

R.append({
 'event_name': 'ECAI 2027 — 28th European Conference on Artificial Intelligence',
 'city_slug': CITY, 'start_date': '2027-10-02', 'end_date': '2027-10-07',
 'kind': 'related', 'relevance': 'ai', 'conflict_severity': 'high',
 'source_url': 'https://ecai2027.org/',
 'source_title': 'ECAI 2027 — European Conference on Artificial Intelligence (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the 2027 registration tiers and the expected attendance; the organiser page prints the programme and deadlines but no delegate numbers.',
   'Confirm whether any satellite AI events or side events are planned in Athens around 2-7 October 2027.'],
 'evidence': {'observed_facts': 'The organiser page prints "ECAI 2027 — 2–7 October 2027, Athens, Greece", "Pre-conference — 2–3 October — School of Science–NKUA" and "Main conference — 4–7 October — Megaron Athens International Conference Center". It states "ECAI is Europe\'s premier AI research venue" and names the organisers: "the European Association for Artificial Intelligence (EurAI), the Hellenic Artificial Intelligence Society (EETN), the National and Kapodistrian University of Athens, the University of Pireus, and the National Centre of Scientific Research \'Demokritos\'".',
            'inference': 'The single largest AI-research gathering in Athens in 2027 and a direct audience overlap with a Decentralized AI Day in the same week.'}})

R.append({
 'event_name': 'Devoxx Greece 2027',
 'city_slug': CITY, 'start_date': '2027-04-15', 'end_date': '2027-04-17',
 'kind': 'related', 'relevance': 'ai', 'conflict_severity': 'high',
 'source_url': 'https://devoxx.gr/',
 'source_title': 'Devoxx Greece 2027 — Developer Conference in Athens, 15–17 April (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the 2027 ticket tiers and the final attendee cap; the page prints "1200+ Attendees" as a target.',
   'Confirm whether community side events run alongside the Megaron programme in April 2027.'],
 'evidence': {'observed_facts': 'The organiser page prints "Devoxx Greece 2027 — 15–17 April 2027 — Megaron, Athens — 3 days", "Devoxx Greece 2027 will take place from April 15 to 17 at the Megaron Athens International Conference Centre", "60+ Speakers, 70+ Sessions, 1200+ Attendees" and a track list including "Agentic Engineering & Tooling — Multi-agent systems, tool-use, evals, and shipping AI beyond the demo".',
            'inference': 'A 1,200-person developer conference with an agentic-AI track in the same hall family a Decentralized AI Day would use; the strongest audience-competition flag in April.'}})

R.append({
 'event_name': 'EACL 2027 — 20th Conference of the European Chapter of the Association for Computational Linguistics',
 'city_slug': CITY, 'start_date': '2027-03-09', 'end_date': '2027-03-14',
 'kind': 'related', 'relevance': 'ml', 'conflict_severity': 'medium',
 'source_url': 'https://2027.eacl.org/',
 'source_title': 'EACL 2027 — Athens, Greece, March 9-14, 2027 (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the 2027 venue; the organiser page prints "Athens, Greece" and no building name in the captured text.',
   'Confirm the expected attendance and whether workshops run on the shoulders of the main conference.'],
 'evidence': {'observed_facts': 'The organiser page prints "The 20th Conference of the European Chapter of the Association for Computational Linguistics — Athens, Greece — March 9-14, 2027", "EACL 2027 will proudly be hosted in the historic and vibrant city of Athens, Greece, from March 9–14, 2027" and "the flagship European conference in the field of computational linguistics". No venue building is printed in the captured text.',
            'inference': 'An NLP research crowd in Athens for six days in March; a relevant audience but a smaller logistics footprint than ECAI.'}})

R.append({
 'event_name': 'Athens SEO 2027',
 'city_slug': CITY, 'start_date': '2027-05-12', 'end_date': '2027-05-15',
 'kind': 'related', 'relevance': 'ai', 'conflict_severity': 'low',
 'source_url': 'https://athenseo.com/',
 'source_title': 'Athens SEO 2027 — The Search Conference (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the 2027 attendee number; the page prints workshop and talk counts but no delegate figure.',
   'Confirm whether the Ellinikon Experience Centre hosts satellite events in the same week.'],
 'evidence': {'observed_facts': 'The organiser page prints "ATHENS SEO 2027 — May 12-15, 2027 — The Ellinikon Experience Centre, Athens", "4 Days, 6 Training Workshops 12 May, 20+ Expert Talks 13–14 May, After-party 14 May, Sailing Experience 15 May" and a topic list including "AI Search", "Agentic Search" and "Agent Readiness".',
            'inference': 'A marketing-tech audience rather than an engineering one; a low-overlap flag that still occupies a distinctive Athens venue in mid-May.'}})

R.append({
 'event_name': 'HAICAI 2027 — 2nd International Conference on Human-AI Collaboration & Augmented Intelligence',
 'city_slug': CITY, 'start_date': '2027-04-15', 'end_date': '2027-04-16',
 'kind': 'related', 'relevance': 'ai', 'conflict_severity': 'low',
 'source_url': 'https://haicai2027.uniwa.gr/',
 'source_title': 'HAICAI 2027 — University of West Attica (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the in-person attendance and whether the hybrid format reduces the local audience.',
   'Confirm whether the conference runs side events in central Athens.'],
 'evidence': {'observed_facts': 'The organiser page prints "HAICAI 2027 — 15-16 April 2027", "Kindly note that HAICAI 2027 will provide a MS Teams conference meeting option", "Paper submission: February 28, 2027" and the host "University of West Attica" at the Egaleo Park campus in Athens.',
            'inference': 'An academic hybrid conference in the same week as Devoxx Greece; small, but it pulls AI researchers to the western campus.'}})

R.append({
 'event_name': 'Panathēnea 2027',
 'city_slug': CITY, 'start_date': '2027-05-26', 'end_date': '2027-05-28',
 'kind': 'major_other', 'relevance': 'other', 'conflict_severity': 'none',
 'source_url': 'https://www.panathenea.org/',
 'source_title': 'Panathēnea — Europe\'s Fastest-Growing Tech Festival (fetched 2026-12-01)',
 'accessed_on': A, 'needs_human_verify': True,
 'verification_questions': [
   'Confirm the 2027 venue footprint and expected attendance; the organiser page prints "26-28 MAY 2027" and "SEE YOU IN ATHENS" but no venue or headcount.',
   'Confirm the logistics effect on central Athens hotels and venues during the festival, since a large spring festival can compress both.'],
 'evidence': {'observed_facts': 'The organiser page prints "26-28 MAY 2027" and "SEE YOU IN ATHENS" and describes itself as "Europe\'s Fastest-Growing Tech Festival ... hosted in spring-time Athens. Bringing together the ecosystems of technology, the arts and startups." Logistics: a multi-day city festival of this kind concentrates visitors, hotel demand and venue use in central Athens over the dates, which is a crowd and venue-availability factor rather than a topic match.',
            'inference': 'A startup-and-culture festival at the end of May; recorded for logistics and audience saturation only, never as a topic match for a Decentralized AI Day.'}})

(BASE / 'calendar_conflicts.json').write_text(json.dumps(R, ensure_ascii=False, indent=1))
print('rows', len(R))
