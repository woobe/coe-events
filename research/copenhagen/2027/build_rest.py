"""build_rest.py — emit the remaining Copenhagen 2027 bundle files."""
import json, os, glob

BASE = "/home/joe/repo_dev/coe-events/research/copenhagen/2027"
REG = "/home/joe/.hermes/skills/plan-event/references/school_holidays.json"

def w(name, obj):
    json.dump(obj, open(os.path.join(BASE, name), "w"), ensure_ascii=False, indent=1)
    print("wrote", name)

def wtxt(name, text):
    open(os.path.join(BASE, name), "w").write(text)
    print("wrote", name)

# ---------- fx_evidence ----------
w("fx_evidence_2026-12-14.json", {
 "currency_pair": "DKK->USD", "rate": 0.144567, "date": "2026-12-14",
 "source": "https://open.er-api.com/v6/latest/DKK",
 "capture": "captures/venues/fx-dkk-usd-2026-12-14.json",
 "time_last_update_utc": "Mon, 14 Dec 2026 00:02:31 +0000",
 "usage": "Every DKK printed figure in this bundle is converted with this single dated rate; the printed figure, currency, rate, rate date and converted USD are recorded per venue (cost_evidence / estimated_cost_usd)."
})

# ---------- city_input ----------
w("city_input.json", {
 "city_slug": "copenhagen-dk", "city_name": "Copenhagen", "country": "DK",
 "target_date": None, "date_window": "2027 (calendar year only; no date recommended)",
 "target_attendance": 50, "currency": "DKK",
 "currency_assumptions": ["Printed prices are DKK where captured; USD conversions use the dated city FX rate (DKK->USD 0.144567, capture captures/venues/fx-dkk-usd-2026-12-14.json, time_last_update_utc Mon, 14 Dec 2026 00:02:31 +0000)."],
 "workflow_phase": "R1 research", "budget_usd": 5000.0, "research_completed_on": "2026-12-14",
 "holiday_and_school_context_note": "Registry layer read verbatim: DK:copenhagen (Copenhagen school holidays only). A bare DK national public layer is ABSENT — declared as a gap; no public rows invented, registry not edited. See holiday_2027.json.",
 "open_questions": [
   "Venue selection pending (shortlist tiers in venues.shortlist.json; all 23 classified lead — no printed price or confirmed screen/Wi-Fi on most primary pages).",
   "No date recommended — calendar 2027 only.",
   "Bare DK national public-holiday layer absent from the registry — declared gap.",
   "aitinkerers.org/all_cities answered a 403 challenge shell — re-check on a later run.",
   "luma past-events list prints 8 past-event start timestamps but no Copenhagen names/venues — owner's own past events unknown from it.",
   "Web3/blockchain community coverage is thin (no dedicated capture this run) — follow-up needed.",
 ],
 "recommendation": {"selected_venue": None, "rationale": "No selection in this lane (R1 research; scoring via score_venues.py only)."}
})

# ---------- holiday_2027 (registry verbatim) ----------
reg = json.load(open(REG))
dk_rows = [r for r in reg["holidays"] if r.get("jurisdiction_id") == "DK:copenhagen"]
dk_rows.sort(key=lambda r: r["row_id"])
dk_cov = [r for r in reg["coverage"] if r.get("jurisdiction_id") == "DK:copenhagen"]
w("holiday_2027.json", {
 "note": "Registry rows copied verbatim from the approved layer as printed in the registry. Exact key present: \"DK:copenhagen\" (school layer). A bare \"DK\" national public layer is ABSENT — no public rows invented, registry not edited. School-break spans are verbatim from the approved registry rows, never from prose. No date is recommended.",
 "registry_path": REG,
 "edition_citing": "Latest edition that actually holds the DK:copenhagen rows: references/editions/school_holidays-a7ca434d.json (also present in school_holidays-1838bd48.json and school_holidays-e03d9ce2.json); the live references/school_holidays.json carries the same 10 school + 10 coverage rows.",
 "accessed_on": "2026-12-14",
 "layers_used": {"DK:copenhagen": "Copenhagen school holidays (Københavns Kommune vejledende ferieplan) — 10 school_holiday rows + 10 coverage rows"},
 "absent_layers": {"DK": "bare national public-holiday layer ABSENT from the registry — declared gap; no Danish national public rows were invented and the registry was not edited."},
 "provisional_dates_note": "All ten DK:copenhagen rows carry grade authority_flagged: the Københavns Kommune plan is 'Vejledende ferieplan' — each Copenhagen school finalises its own ferieplan, so the printed spans carry the authority's provisional marker and are never relabelled dated_table. Declared as a provisional-date gap.",
 "school_break_rows_verbatim": [
   {"row_id": r["row_id"], "holiday_name": r["holiday_name"], "name_en": r.get("name_en"),
    "start_date": r["start_date"], "end_date": r["end_date"], "quoted_span": r.get("quoted_span"),
    "grade": r.get("grade"), "status": r.get("status"), "observance": r.get("observance"),
    "needs_human_verify": r.get("needs_human_verify"),
    "source_edition": r.get("source_edition"), "source_url": r.get("source_url"),
    "source_locator": r.get("source_locator"), "capture_paths": r.get("capture_paths")}
   for r in dk_rows],
 "coverage_rows": [
   {"row_id": r.get("row_id"), "start_date": r["start_date"], "end_date": r["end_date"],
    "kind": r.get("kind"), "grade": r.get("grade"), "absence_kind": r.get("absence_kind"),
    "needs_human_verify": r.get("needs_human_verify")}
   for r in dk_cov],
 "counts": {"school_holiday_rows": len(dk_rows), "coverage_rows": len(dk_cov), "bare_DK_public_rows": 0},
})

# ---------- calendar_conflicts (school year on candidate weekdays) ----------
import datetime
def weekday(iso):
    return datetime.date.fromisoformat(iso).strftime("%A")
conflicts = []
for r in dk_rows:
    s, e = r["start_date"], r["end_date"]
    # enumerate weekdays in span that fall in 2027
    d = datetime.date.fromisoformat(s)
    end = datetime.date.fromisoformat(e)
    days = []
    while d <= end:
        if d.year == 2027 and d.weekday() < 5:
            days.append(d.isoformat())
        d += datetime.timedelta(days=1)
    if days:
        conflicts.append({
         "event_name": f"{r['holiday_name']} ({s}..{e})",
         "city_slug": "copenhagen-dk", "start_date": s, "end_date": e,
         "kind": "holiday_interaction",
         "relevance": f"Copenhagen school break on candidate weekdays (Mon-Fri); {len(days)} weekday(s) in 2027: {', '.join(days)}",
         "conflict_severity": "medium",
         "source_url": r.get("source_url"), "source_title": "Vejledende ferieplan for skoleåret i Københavns Kommune | Københavns Kommune",
         "accessed_on": "2026-12-14", "needs_human_verify": True,
         "verification_questions": ["The bare DK national public-holiday layer is absent — do national holidays (e.g. Grundlovsdag, 1. maj as public, not school) also fall on these weekdays? Confirm against a national source.",
                                     "Which Copenhagen schools observe the vejledende plan vs their own ferieplan?"],
         "evidence": {"observed_facts": f"Registry row verbatim: DK:copenhagen | school_holiday | {s}..{e} | {r['holiday_name']} | quoted_span '{r.get('quoted_span')}' | grade authority_flagged.",
                      "inference": "Weekdays computed from the ISO dates (calendar arithmetic, not a source claim). Grade authority_flagged copied verbatim from the registry row."},
        })
# declared gap conflict entry for absent bare DK layer
conflicts.append({
 "event_name": "Bare DK national public-holiday layer (ABSENT)",
 "city_slug": "copenhagen-dk", "start_date": None, "end_date": None,
 "kind": "holiday_interaction",
 "relevance": "The registry holds DK:copenhagen school rows only; a bare DK national public layer is absent, so national public holidays for 2027 are unknown from the registry.",
 "conflict_severity": "high",
 "source_url": None, "source_title": "references/school_holidays.json (registry)",
 "accessed_on": "2026-12-14", "needs_human_verify": True,
 "verification_questions": ["Obtain a Danish national public-holiday source for 2027 (the registry has no bare DK layer)."],
 "evidence": {"observed_facts": "Registry jurisdiction_ids include 'DK:copenhagen' but no bare 'DK'; zero DK national public rows were invented and the registry was not edited.",
              "inference": "Declared gap for a reader."},
})
w("calendar_conflicts.json", conflicts)

# ---------- events ----------
w("events.json", {
 "schema_note": "Custom research shape (validate_schema.py has no 'events' kind). Every event carries source_url + accessed_on + quoted_spans (verbatim slices of the cited capture) + venue + relevance_class. Organiser-dated 2027 events only; no date recommended.",
 "city_slug": "copenhagen-dk", "generated_on": "2026-12-14",
 "calendar_scope": "2027 only; organiser-dated events captured on 2026-12-14. No date is recommended in this lane.",
 "events": [
   {"event_id": "cph-ev-claude-code-2027-01",
    "event_name": "Copenhagen | Claude Code for Developers",
    "start_date": "2027-01-21", "end_date": "2027-01-21",
    "start_time_utc": "2027-01-21T17:00:00.000Z", "end_time_utc": "2027-01-21T20:00:00.000Z",
    "timezone_note": "Printed startDate/endDate are UTC (17:00-20:00Z); Copenhagen is UTC+1 in January, so local time 18:00-21:00.",
    "venue": "CONFLICT: printed venue field 'Somewhere in Gentofte, Denmark. RSVP to see exact location.' vs description 'We're back at Saxo Bank for the first Copenhagen meetup of 2027.' Both recorded, never combined.",
    "relevance_class": "ai", "kind": "related",
    "source_url": "https://miragather.com/ai", "source_title": "Miragather AI events page (recUeF138Nq40AGHK)",
    "accessed_on": "2026-12-14",
    "quoted_spans": [
      {"capture": "captures/discovery/miragather-ai.html",
       "quote": "We're back at Saxo Bank for the first Copenhagen meetup of 2027. Developers and engineering leads who use Claude Code in their daily work give practitioner talks."},
      {"capture": "captures/discovery/miragather-ai.html",
       "quote": "Somewhere in Gentofte, Denmark. RSVP to see exact location."},
    ],
    "verification_questions": ["Which venue is printed for the 2027-01-21 meetup — Saxo Bank or Gentofte? Confirm with the organiser."]},
 ],
 "excluded_sources": [
   {"source": "aitinkerers.org/all_cities", "capture": "captures/discovery/aitinkerers-all-cities.html",
    "reason": "HTTP 403 Cloudflare challenge shell on 2026-12-14; no Copenhagen rows visible. Recorded as a challenge shell."},
   {"source": "luma.com/decentralized_ai_events?period=past", "capture": "captures/discovery/luma-decentralized-ai-past.html",
    "reason": "Past-events list is client-rendered; the capture prints 8 past-event start timestamps (2025-03-29 … 2026-10-10) but no event names, venues or Copenhagen rows, so the owner's own past events are unknown from it."},
   {"source": "miragather.com (home) + miragather.com/?tab=side", "capture": "captures/discovery/miragather-home.html",
    "reason": "The 2027-dated events on the home/side captures are global (CES Las Vegas 2027-01-06..09, PEER Summit Sundance 2027-01-08..10, FIC Davos 2027-01-18, Singapore Fintech Festival 2027-11-10..12, FinTech R:Evolution Paris 2027-03-31, Fintech Week CEE Prague 2027-05-24..28 provisional). 'Copenhagen FinTech' appears as an organiser/series name (rec4lFei0qYgc7jwQ) with no dated 2027 Copenhagen event in the capture — excluded as not organiser-dated Copenhagen 2027."},
 ],
 "counts": {"dated_2027_copenhagen_events": 1, "excluded_sources": 3},
})

# ---------- communities ----------
COMM = [
 {"name": "AI Copenhagen (Copenhagen AI)", "category": "ai", "source_url": "https://www.meetup.com/aicopenhagen/",
  "capture": "captures/communities/meetup-aicopenhagen.html", "accessed_on": "2026-12-14",
  "contact_routes": ["meetup.com/aicopenhagen"], 
  "quoted_spans": [{"capture": "captures/communities/meetup-aicopenhagen.html", "quote": "That's why we've founded Copenhagen AI where we hope to create a space for people enthusiastic about Artificial Intelligence and its potential."}],
  "note": "Meetup group page captured; member count/cadence not parsed from the capture this run — confirm on the group page."},
 {"name": "AI Meetup Copenhagen (Innovators, Creators & Techies)", "category": "ai", "source_url": "https://www.meetup.com/ai-meetup-copenhagen-innovators-creators-techies/",
  "capture": "captures/communities/meetup-ai-meetup-copenhagen.html", "accessed_on": "2026-12-14",
  "contact_routes": ["meetup.com/ai-meetup-copenhagen-innovators-creators-techies"],
  "quoted_spans": [{"capture": "captures/communities/meetup-ai-meetup-copenhagen.html", "quote": "We are a multidisciplinary community with meetups and events for innovators, creators, and techies who are passionate about learning and talking about artificial intelligence. The focus of this community is our quarterly meetups in Copenhagen."}],
  "note": "Quarterly meetups per the capture."},
 {"name": "CPH AI Hub", "category": "ai-directory", "source_url": "https://cphaihub.com/",
  "capture": "captures/communities/cphaihub.html", "accessed_on": "2026-12-14",
  "contact_routes": ["cphaihub.com"],
  "quoted_spans": [{"capture": "captures/communities/cphaihub.html", "quote": "CPH AI Hub is the Copenhagen AI hub: every AI meetup and workshop in the city, open AI jobs in Denmark, a directory of Danish AI startups and daily AI news from Danish companies. Non-profit and community-run."}],
  "note": "Non-profit community-run AI directory/aggregator."},
 {"name": "Global AI Copenhagen", "category": "ai", "source_url": "https://globalai.community/chapters/copenhagen/",
  "capture": "captures/communities/globalai-copenhagen.html", "accessed_on": "2026-12-14",
  "contact_routes": ["globalai.community/chapters/copenhagen"],
  "quoted_spans": [{"capture": "captures/communities/globalai-copenhagen.html", "quote": "Join the Global AI Copenhagen chapter and become part of a welcoming community of AI enthusiasts, innovators, and professionals who are passionate about learning and sharing ideas that shape the future of technology."}],
  "note": "Local chapter of the Global AI Community; flagship events like AgentCon per the capture."},
 {"name": "AI Tinkerers Copenhagen", "category": "ai-builders", "source_url": "https://copenhagen.aitinkerers.org/",
  "capture": "captures/communities/aitinkerers-copenhagen.html", "accessed_on": "2026-12-14",
  "contact_routes": ["copenhagen.aitinkerers.org"],
  "quoted_spans": [{"capture": "captures/communities/aitinkerers-copenhagen.html", "quote": "AI Tinkerers Copenhagen is a meetup for engineers, founders, and researchers who are actively building software for artificial intelligence."}],
  "note": "Copenhagen city page of AI Tinkerers (the required all_cities source itself answered a 403 shell)."},
 {"name": "Copenhagen Local AI Meetup", "category": "ai-local-llm", "source_url": "https://local-ai.dk/",
  "capture": "captures/communities/local-ai.html", "accessed_on": "2026-12-14",
  "contact_routes": ["local-ai.dk"],
  "quoted_spans": [{"capture": "captures/communities/local-ai.html", "quote": "A Copenhagen meetup for people building with LLMs, running models locally, doing research, or starting AI companies. We get together to show work in progress and talk through what's actually hard."}],
  "note": "Local-LLM builder meetup."},
 {"name": "Talent Garden Rainmaking (Holmen)", "category": "coworking-startup", "source_url": "https://talentgarden.com/en/event-spaces/copenhagen",
  "capture": "captures/discovery/thehub-insight.html", "accessed_on": "2026-12-14",
  "contact_routes": ["talentgarden.com/en/event-spaces/copenhagen"],
  "quoted_spans": [{"capture": "captures/discovery/thehub-insight.html", "quote": "Talent Garden Rainmaking is an ... welcoming cafe, event space with inspiring companies & Scandinavian design at its finest!"}],
  "note": "Holmen startup campus; also a venue candidate (see venues/talent-garden-rainmaking.json)."},
 {"name": "Matrikel1 / Mesh Community", "category": "coworking-startup", "source_url": "https://matrikel1.dk/",
  "capture": "captures/discovery/matrikel1.html", "accessed_on": "2026-12-14",
  "contact_routes": ["frederik@meshcommunity.com", "+45 70 60 55 73"],
  "quoted_spans": [{"capture": "captures/discovery/matrikel1.html", "quote": "We are located in Højbro Pl. 10, 1200 Copenhagen ... The Community With more than 5.000 members and over 100.000 annual users"}],
  "note": "Indre By Mesh Community hub; General Manager Frederik Ferbing (frederik@meshcommunity.com)."},
 {"name": "Symbion ( Entrepreneurship Community )", "category": "coworking-startup", "source_url": "https://symbion.dk/",
  "capture": "captures/discovery/symbion-rooms.html", "accessed_on": "2026-12-14",
  "contact_routes": ["booking@symbion.dk", "+45 3917 9999", "info@symbion.dk"],
  "quoted_spans": [{"capture": "captures/discovery/symbion-rooms.html", "quote": "Symbion Conference and Event Space is located in two of the locations in the entrepreneurial and startup environment Symbion Community"}],
  "note": "Startup community with conference/event space (Østerbro + Vesterbro 'Univate' locations); also held as a candidate lead (symbion-k2) — no full venue record in this batch and absent from candidates.json; see captures/discovery/hirespace-symbion-k2.html for its printed price."},
 {"name": "Republikken", "category": "coworking-startup", "source_url": "https://republikken.dk/",
  "capture": "captures/discovery/thehub-insight.html", "accessed_on": "2026-12-14",
  "contact_routes": ["republikken.dk"],
  "quoted_spans": [{"capture": "captures/discovery/thehub-insight.html", "quote": "Welcome to Republikken, Copenhagen's pioneering coworking space since 2005!"}],
  "note": "Vesterbrogade 26 coworking since 2005 (The Hub directory); primary page blocked this run."},
 {"name": "V74 (Havemanns Magasin)", "category": "coworking-startup", "source_url": "https://v74.dk/",
  "capture": "captures/discovery/v74-wb.html", "accessed_on": "2026-12-14",
  "contact_routes": ["hello@v74.dk", "+45 53 70 24 33"],
  "quoted_spans": [{"capture": "captures/discovery/v74-wb.html", "quote": "Adresse: Vesterbrogade 74, 1620 København V"}],
  "note": "Historic Vesterbro coworking (Havemanns Magasin), 149 beboere / 35+ virksomheder per the capture."},
 {"name": "BloxHub", "category": "coworking-sustainability", "source_url": "https://bloxhub.dk/",
  "capture": "captures/discovery/thehub-insight.html", "accessed_on": "2026-12-14",
  "contact_routes": ["bloxhub.dk"],
  "quoted_spans": [{"capture": "captures/discovery/thehub-insight.html", "quote": "Bloxhub is the Nordic Hub for sustainable urbanization, where members connect, share knowledge"}],
  "note": "Frederiksholms Kanal 30 hub for sustainable urbanization (The Hub directory); primary page answered 000 this run."},
 {"name": "Amalie6", "category": "coworking-meeting-rooms", "source_url": "https://amalie6.dk/",
  "capture": "captures/discovery/thehub-insight.html", "accessed_on": "2026-12-14",
  "contact_routes": ["amalie6.dk"],
  "quoted_spans": [{"capture": "captures/discovery/thehub-insight.html", "quote": "Introducing Amalie6, your ultimate destination for business excellence in the heart of Co"}],
  "note": "Amaliegade 6 coworking with 'elegant master rooms' (The Hub directory); primary page unreachable this run."},
 {"name": "Ørestad Innovation City Copenhagen (ØICC)", "category": "district-network", "source_url": "https://oicc.dk/",
  "capture": "captures/discovery/oicc.html", "accessed_on": "2026-12-14",
  "contact_routes": ["oicc.dk"],
  "quoted_spans": [{"capture": "captures/discovery/oicc.html", "quote": "Ørestad Innovation City Copenhagen (ØICC) er Københavns grønne innovationsdistrikt"}],
  "note": "Ørestad green-innovation district network (Danish per the capture); unites universities, startups, public and private actors."},
 {"name": "Spaces Ny Carlsberg Vej", "category": "coworking-meeting-rooms", "source_url": "https://www.spacesworks.com/en/dk/4989",
  "capture": "captures/discovery/thehub-insight.html", "accessed_on": "2026-12-14",
  "contact_routes": ["spacesworks.com/en/dk/4989"],
  "quoted_spans": [{"capture": "captures/discovery/thehub-insight.html", "quote": "Say hi to Spaces Ny Carlsberg Vej, where creativity and entrepreneurship blend seamlessly"}],
  "note": "Vesterbro/Kødbyen business-centre (Regus/Spaces chain); primary page is an Incapsula shell this run."},
]
w("communities.json", {"schema_note": "Custom research shape. Each community carries contact_routes + a quoted_span from its own capture; city-level directories used for discovery only.",
  "city_slug": "copenhagen-dk", "generated_on": "2026-12-14",
  "communities": COMM, "counts": {"communities": len(COMM), "with_contact_routes": sum(1 for c in COMM if c["contact_routes"])}})
w("communities.raw.json", {"schema_note": "Raw mirror of communities.json for the merge lane.", "city_slug": "copenhagen-dk", "generated_on": "2026-12-14", "communities": COMM})

# ---------- local_requirements + reviewed-inputs (mirror Berlin shape, honest unknowns) ----------
local_req = {
 "language": {"claim_id": "cph-language-1", "type": "language", "check_status": "unknown_no_capture", "checked_on": "2026-12-14", "verified_at": "2026-12-14",
   "language": "da/en", "needs_human_verify": True,
   "value": {"working_language": "unknown (no capture this run)", "observed_rule": "unknown", "state": "unknown",
             "unknown": "The working language of Copenhagen community events is not evidenced by any capture in this bundle.",
             "scope_note": "City-level claim; venue pages are in Danish and English as captured."},
   "source_title": None, "source_url": None, "source_locator": None, "quote": None,
   "supplementary_source_title": None, "supplementary_source_url": None, "supplementary_source_locator": None, "supplementary_quote": None,
   "translation_review": {"decision_bearing_terms": {}, "gloss": "n/a", "review": "no quote to review", "reviewed_on": "2026-12-14"},
   "verification_questions": ["What is the working language convention for Decentralized AI Day Copenhagen (Danish, English, both)?"]},
 "alcohol": {"claim_id": "cph-alcohol-1", "type": "alcohol", "check_status": "partial_venue_level", "checked_on": "2026-12-14", "verified_at": "2026-12-14",
   "language": "da/en", "needs_human_verify": True,
   "value": {"observed_rule": "City-level licence rule: unknown (no capture this run). Venue-level evidence: Talent Garden Rainmaking (venuu listing) prints 'own alcohol allowed'; Zoku Copenhagen prints house beer/wine/spirits drinks packages; Green Island prints a 'Soft Free Bar — Beer Wine' package.",
             "licence_route": "unknown — the Copenhagen municipal alcohol-licence route is not evidenced by a capture in this run.",
             "state": "venue-level facts captured; city-level rule unknown.",
             "unknown": "The Copenhagen municipal alcohol-licence position is not stated in any capture.",
             "scope_note": "Per-venue alcohol checks are in food_drink_checks.alcohol_allowed on each venue record; a hotel/venue bar is never a yes for a private event licence."},
   "source_title": "Talent Garden venuu listing + Zoku/Green Island event pages", "source_url": "https://venuu.com/dk/en/venues/talent-garden-denmark-event-space",
   "source_locator": "captures/discovery/venuu-talentgarden.html; captures/discovery/livezoku.html; captures/discovery/greenisland-en.html",
   "quote": "own alcohol allowed",
   "supplementary_source_title": None, "supplementary_source_url": None, "supplementary_source_locator": None, "supplementary_quote": None,
   "translation_review": {"decision_bearing_terms": {}, "gloss": "n/a", "review": "no quote to review", "reviewed_on": "2026-12-14"},
   "verification_questions": ["What is the Copenhagen event-licence (midlertidig serveringsstilling) route for each address?"]},
 "food_registration": {"claim_id": "cph-food-1", "type": "food_registration", "check_status": "unknown_no_capture", "checked_on": "2026-12-14", "verified_at": "2026-12-14",
   "language": "da/en", "needs_human_verify": True,
   "value": {"observed_rule": "unknown", "state": "unknown", "unknown": "The Copenhagen food-registration/hygiejne rule is not stated in any capture.", "scope_note": "Venue-level catering checks are in food_drink_checks on each record."},
   "source_title": None, "source_url": None, "source_locator": None, "quote": None,
   "supplementary_source_title": None, "supplementary_source_url": None, "supplementary_source_locator": None, "supplementary_quote": None,
   "translation_review": {"decision_bearing_terms": {}, "gloss": "n/a", "review": "no quote to review", "reviewed_on": "2026-12-14"},
   "verification_questions": ["What is the Copenhagen food-registration requirement for in-house vs delivered catering?"]},
}
w("local_requirements.json", {"local_requirements": local_req})
w("reviewed-inputs.json", {"schema_version": "city-reviewed-inputs/1", "city_slug": "copenhagen-dk",
 "event_context": {"attendance": 50, "duration_hours": 8, "preferred_duration_hours": 12, "soft_budget_usd": 5000.0, "start_local": "09:00"},
 "local_requirements": local_req,
 "holiday_inputs": {"registry_layers": ["DK:copenhagen (school)"], "absent_layers": ["DK (bare national public) — declared gap"],
                    "school_break_rows": len(dk_rows), "coverage_rows": len(dk_cov)},
 "venue_inputs": {"candidates": 23, "open": 20, "closed": 3, "shortlist_generator": "score_venues.py",
                  "shortlist_md5": "224c939561782c478c6ffe0f02b87e40", "validate_schema_venue_exit": 0,
                  "tiers": {"eligible": 0, "shortlist_ready": 0, "lead": 23}},
 "event_inputs": {"dated_2027_copenhagen_events": 1, "excluded_sources": 3},
 "community_inputs": {"communities": len(COMM), "with_contact_routes": sum(1 for c in COMM if c["contact_routes"])},
 "fx": {"pair": "DKK->USD", "rate": 0.144567, "date": "2026-12-14", "capture": "captures/venues/fx-dkk-usd-2026-12-14.json"},
})

print("build_rest DONE")
