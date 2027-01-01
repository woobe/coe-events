#!/usr/bin/env python3
"""validate_schema.py — Validate JSON research entries for Decentralized AI Days.

Pure Python (stdlib only). No network. Deterministic output.

This module is the single source for the plan-event schema enums and
anti-fabrication rules. Other deterministic scripts (score_venues.py,
bundle_assembler.py) import the constants and validators from here
rather than redefining them.

Usage:
    python3 validate_schema.py <kind> <input.json>

Kinds (JSON array inputs):
    venue             venue research entries
    speaker           speaker research entries
    community         legacy Run B community research entries
    local_community   v2.6 local-community research entries (Run A)
    calendar_conflict calendar conflict entries
    city_bundle       a complete city event-plan bundle (JSON object)
    speaker_research  Run B speaker/cohost research (JSON object; requires
                      --communities PATH, the Run A communities array; the
                      run_a_sources.communities string is never dereferenced)
    holiday_coverage_ledger  the v2.45 coverage sidecar (JSON object; see
                      references/holiday-coverage-ledger.md; add
                      --partition-report for one line per claimed scope)

Pass --legacy to validate historical v1 bundles (schema 1.0) for readers
that only display old artifacts. The legacy path never mutates, backfills,
or republishes v1 bundles.

Exit codes:
    0  input is valid (the schema-2.4 city_bundle path may also emit
       informational `WARNING: <path>: <rule>: <message>` records to
       stderr; warnings never change success)
    1  validation failure (one stable `path: rule: message` line per failure)
    2  usage/parse/I/O failure (unknown kind, missing file, malformed JSON,
       wrong root type)

Warnings (v2.11): the schema-2.4 `city_bundle` CLI path invokes the pure
R2 coverage-window warning collector after structural validation and
prints every returned warning to stderr in stable sorted order as
`WARNING: <path>: <rule>: <message>`, while keeping the successful
`PASS:` stdout line and exit 0 when there are warnings but no errors.
Warnings are deterministic and informational; they are emitted even when
validation errors exist (the process then still exits 1), they never
change the errors-only return contract of `validate_city_bundle`, and
there is no warning-only exit code. Legacy/compat read-only paths and
`generate_summary.py` never invoke the collector and emit no warnings.
"""

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

import city_resolver

# ---------------------------------------------------------------------------
# Shared constants — imported by other plan-event scripts. Keep enums closed.
# ---------------------------------------------------------------------------

SCHEMA_VERSION = "2.4"
LEGACY_SCHEMA_VERSIONS = ["1.0"]
# Historical versions accepted ONLY by dedicated read-only compatibility
# validators (summary rendering). They are never current-write sets.
# Schema 2.3 joined the read-only set in v2.7: current writes are 2.4 and
# 2.3 bundles keep their old calendar shape (no kind) forever.
READ_ONLY_SCHEMA_VERSIONS = ["1.0", "2.0", "2.2", "2.3"]

# Two-phase workflow: Run A researches and scores venues/dates and (schema
# 2.3+) local communities; Run B adds speakers/trusted-network contacts
# after Joe selects a Run A venue and carries the Run A communities
# unchanged.
WORKFLOW_PHASES = ["venue", "speaker"]

# v2.2 event duration contract: the default event is 8 hours
# (09:00-17:00 local); the only optional duration is 9 hours
# (09:00-18:00), usable only where evidence supports it. One shared
# helper maps a duration to its requested local end time and display
# text; validate_schema, score_venues, bundle_assembler, and
# generate_summary consume it rather than duplicating literals.
EVENT_DURATION_HOURS = [8, 9]
DURATION_END_TIMES = {8: "17:00", 9: "18:00"}
DURATION_DISPLAYS = {8: "09:00-17:00", 9: "09:00-18:00"}


def duration_end_time(hours):
    """Return the requested local end time (HH:MM) for an event duration.

    Raises ValueError for anything other than the closed 8|9 contract.
    """
    if hours not in DURATION_END_TIMES:
        raise ValueError("event_duration_hours must be 8 or 9, got {!r}".format(hours))
    return DURATION_END_TIMES[hours]


def duration_display(hours):
    """Return the requested local window text (09:00-17:00 / 09:00-18:00).

    Raises ValueError for anything other than the closed 8|9 contract.
    """
    if hours not in DURATION_DISPLAYS:
        raise ValueError("event_duration_hours must be 8 or 9, got {!r}".format(hours))
    return DURATION_DISPLAYS[hours]


def check_event_duration(value):
    """Return an error message unless value is the closed 8 or 9 duration."""
    if value not in EVENT_DURATION_HOURS:
        return "event_duration_hours must be 8 or 9, got {!r}".format(value)
    return None

# Script-owned venue tiers (closed enum). Only `eligible` and
# `shortlist_ready` venues are selectable; `lead` venues never are.
VENUE_TIERS = ["eligible", "shortlist_ready", "lead"]

# Script-owned venue flags (closed enum). `tier_reasons` explain the tier;
# `venue_flags` surface decision context for Joe. v2.2 additions append at
# the end so existing orders remain stable.
VENUE_FLAGS = [
    "over_soft_budget",
    "capacity_40_49",
    "oversized_capacity",
    "screen_unknown",
    "screen_unavailable",
    "wifi_unknown",
    "wifi_unavailable",
    "availability_unconfirmed",
    "final_quote_required",
    "stale_evidence",
    "cost_unknown",
    "duration_unconfirmed",
    "duration_9h_not_supported",
    "duration_window_not_supported",
    "map_location_unknown",
]

# v2.2 sourced venue access-window status. `allows_to_5` supports an event
# ending at 17:00; `allows_to_6` supports 18:00; `cannot_to_5` cannot
# support an event ending at 17:00 (let alone 18:00); `unknown` has no
# claim-bearing window evidence yet.
EVENT_WINDOW_STATUS = ["allows_to_5", "allows_to_6", "cannot_to_5", "unknown"]

# v2.2 closed cost-rate-unit taxonomy. `estimated_from_rate` is always an
# hourly rate; published day/event/package prices and written quotes/free/
# unknown records never become multiplied estimates.
COST_RATE_UNITS = ["hour", "day", "event", "package", "unknown"]

# Verification question kinds: a required closed enum array parallel to
# `verification_questions`. Soft kinds are human booking/operational checks
# that keep a venue in `shortlist_ready`; material kinds are gaps that make
# a venue a `lead`. `cost_unknown` is soft (Joe's amendment 1: no price is
# OK, the venue stays in consideration with a confirm-cost question).
# v2.2 adds the soft `event_window` kind for venues whose access window is
# not yet evidenced.
SOFT_VERIFICATION_KINDS = [
    "availability",
    "screen",
    "wifi",
    "room_assignment",
    "booking_terms",
    "final_quote",
    "cost_unknown",
    "event_window",
]
MATERIAL_VERIFICATION_KINDS = [
    "cost",
    "capacity",
    "location",
    "source_support",
    "accessibility",
    "other_material",
]
VERIFICATION_QUESTION_KINDS = SOFT_VERIFICATION_KINDS + MATERIAL_VERIFICATION_KINDS

# Common evidence fields required on every research entry.
COMMON_EVIDENCE_FIELDS = [
    "source_url",
    "source_title",
    "accessed_on",
    "needs_human_verify",
    "verification_questions",
]

# Additive preserved source evidence is allowed under this key on research
# entries; the validator otherwise rejects unknown keys on deterministic
# script inputs.
EVIDENCE_EXTRA_KEY = "evidence"

# Documented floating-point tolerance for the estimated_from_rate product
# rule: |estimated_cost_usd - hourly_rate_usd * estimated_hours| <= 0.01.
RATE_PRODUCT_TOLERANCE = 0.01

VENUE_CAPACITY_BASIS = ["seated", "standing", "venue_claim", "unknown"]
VENUE_SCREEN_STATUS = ["confirmed", "unknown", "no"]
VENUE_WIFI_STATUS = ["confirmed", "unknown", "no"]
VENUE_CATERING_POLICY = [
    "outside_allowed",
    "delivery_allowed",
    "in_house_only",
    "in_house_available",
    "not_allowed",
    "unknown",
]
VENUE_RECORDING_SUITABILITY = ["confirmed_good", "likely_good", "unknown", "poor"]
VENUE_COST_BASIS = ["published_rate", "written_quote", "free", "estimated_from_rate", "unknown"]
# Historical v1 enum used only by the explicit legacy read path.
VENUE_COST_BASIS_V1 = ["published_rate", "written_quote", "free", "unknown"]

SPEAKER_LOCALITY_STATUS = ["verified_local", "metro_local", "needs_human_verify", "not_local"]
SPEAKER_RECOMMENDED_OUTREACH = ["invite", "watchlist", "do_not_contact"]

COMMUNITY_TYPE = ["meetup", "luma", "discord", "telegram", "university_lab", "coworking", "other"]
COMMUNITY_COLLABORATION_FIT = ["high", "medium", "low", "unknown"]

# v2.6 local-community focus taxonomy (closed enum). `mixed` covers groups
# spanning several of the listed areas; `other` is a last resort for a
# clearly relevant group outside the enumerated focuses.
LOCAL_COMMUNITY_FOCUS_TAGS = [
    "machine_learning",
    "data_science",
    "ai",
    "web3",
    "quant",
    "mixed",
    "other",
]

# v2.6 local-community activity status (closed enum). `active` requires a
# recent observed in-person activity fact; `intermittent` covers irregular
# or digital-first groups; `dormant` covers groups silent for 12+ months
# (historical/contextual leads only, never presented as fresh).
ACTIVITY_STATUS = ["active", "intermittent", "dormant"]

# A group described as digital-first/online-only in its observed facts is
# never silently presented as an active in-person local meetup.
DIGITAL_ONLY_MARKERS = (
    "digital-only",
    "digital first",
    "digital-first",
    "online-only",
    "online only",
    "virtual-only",
    "virtual only",
    "remote-only",
    "remote only",
)

# Directory/aggregator/search listings are never sufficient as a group's
# official claim-bearing source_url (community_sources.md boundary). A
# group's own page on a platform (e.g. a chapter page) is fine; the
# directory, Pro listing, search result, or aggregator page is not.
DISCOVERY_SOURCE_MARKERS = (
    "google.com/search",
    "google.com/maps",
    "duckduckgo.com",
    "bing.com/search",
    "meetup.com/pro/",
    "meetup.com/find",
    "lu.ma/explore",
    "lu.ma/search",
    "eventbrite.com",
    "web3events.guide",
    "cryptoevents.global",
    "miragather.com",
    "aitinkerers.org/all_cities",
)

# `active` requires an observed in-person activity fact dated within the
# preceding 12 months (365 days) of the reference date (accessed_on).
ACTIVE_ACTIVITY_WINDOW_DAYS = 365

# Verification questions that would leave the activity question unresolved
# on an `active` record (anti-fabrication: active must be evidenced).
_ACTIVE_UNRESOLVED_QUESTION_RE = re.compile(
    r"whether (it|the group|this group|the community|the chapter) is active"
    r"|is (the group|it|this group|the community|the chapter) (still )?active",
    re.IGNORECASE,
)

# v2.7 calendar-kind split (schema 2.4 current write). `related` means a
# same-topic/same-crowd event (relevance/opportunity prominence only);
# `major_other` means a major city event retained ONLY for logistics
# (road access, transport, hotel/venue demand, crowding) and never a topic
# or audience recommendation. Networking-only and job-fair events are
# rejected from the collection entirely (research-policy rule; the
# validator documents it because no structured field can distinguish a
# networking summit from a related conference, and the women-in-tech
# exception makes name heuristics unsafe).
CALENDAR_KIND = ["related", "major_other"]

# Final v2.7 calendar relevance vocabulary (closed enum). `other` is
# reserved exclusively for `kind: major_other` logistics records; a
# `related` record must never use it.
CALENDAR_RELEVANCE = [
    "ai", "ml", "data_science", "web3", "crypto", "fintech", "quant",
    "deai", "agent", "other",
]

# Former v2.6 relevance vocabulary retained ONLY for the read-only 2.3/2.2/2.0
# calendar validator (old records carry no `kind` and the old enum). It is
# never selected for new writes.
CALENDAR_RELEVANCE_23 = ["ai", "ml", "web3", "crypto", "deai", "agent", "other"]

# `conflict_severity` stays a required closed enum for schema compatibility.
# For `related` records its ONLY meaning is topic/audience relevance or
# side-event opportunity prominence — never logistics impact. `major_other`
# records must always carry `none` so the retired logistics meaning never
# leaks into the related-event UI.
CALENDAR_CONFLICT_SEVERITY = ["high", "medium", "low", "none"]

# The literal side-event-marker predicate (shared with the assembler's
# `_is_side_event_opportunity`) may appear only on `related` records. A
# `major_other` record carrying it would render a marker downstream that
# the kind contract forbids, so the validator refuses that evidence shape.
SIDE_EVENT_MARKER_PHRASES = ("side-event opportunity", "side event opportunity")

# v2.7 `major_other` logistics-framing vocabulary (word-boundary,
# case-insensitive). A `major_other` record is retained only because the
# event can materially affect city logistics (transport, road access,
# hotel/venue demand, crowding) or is a named major-city event class that
# produces such an effect (marathon, race weekend, cyclothon, parade,
# festival, construction). The evidence-or-verification boundary accepts
# the record when EITHER `evidence.observed_facts` frames the logistics
# reason in these terms OR a verification question does; any other text
# (e.g. an unrelated speaker-availability question) never satisfies it.
LOGISTICS_FRAME_RE = re.compile(
    r"\b(?:logistics|transport|road|route|hotel|crowd|traffic|marathon|"
    r"parade|cyclothon|festival|construction|closure|disruption|race)\b",
    re.IGNORECASE,
)

TRUSTED_RELATIONSHIP_TYPE = [
    "past_venue",
    "venue_contact",
    "catering_contact",
    "co_host",
    "community_team",
    "event_team",
    "other",
]
TRUSTED_PERMITTED_PURPOSE = [
    "booking_inquiry",
    "coordination",
    "co_hosting",
    "cross_promotion",
    "speaker_referral",
    "other",
]

CO_HOST_STATUS = ["candidate", "confirmed", "unknown"]

CITY_STORE_BRIEF_SCHEMA = "city-brief/1"
CITY_STORE_BRIEF_FIELDS = (
    "schema_version", "city_slug", "city_name", "country", "timezone", "currency",
    "event_duration_hours", "fallback_event_duration_hours", "start_local",
    "target_attendance", "soft_budget_usd", "budget_currency")


def validate_city_store_brief(entry):
    """Validate the permanent-city paired brief (plan §5, M2A).

    Distinct from the period `city_input`/`city_bundle` duration contract: the
    preferred and fallback programmes are both stated here, the preferred one is
    the longer, and neither is inferred from the other. The period enums (8 or 9)
    are not touched by this validator.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]
    errors.extend(_reject_unknown_keys(entry, set(CITY_STORE_BRIEF_FIELDS), ""))

    def check(field, rule, fn):
        if field in entry:
            message = fn(entry[field])
            if message:
                errors.append((field, rule, message))

    check("schema_version", "schema_version",
          lambda v: None if v == CITY_STORE_BRIEF_SCHEMA else
          "must be {!r}".format(CITY_STORE_BRIEF_SCHEMA))
    for field, label in (("city_slug", "city slug"), ("city_name", "city name"),
                         ("country", "country"), ("timezone", "IANA timezone"),
                         ("currency", "currency code")):
        check(field, field, lambda v, label=label: _check_nonempty_str(v, label))
    check("timezone", "timezone",
          lambda v: v if not isinstance(v, str) or "/" not in v
          else None)
    check("event_duration_hours", "event_duration_hours",
          lambda v: None if isinstance(v, int) and not isinstance(v, bool) and v > 0
          else "must be a positive integer")
    check("fallback_event_duration_hours", "fallback_event_duration_hours",
          lambda v: None if isinstance(v, int) and not isinstance(v, bool) and v > 0
          else "must be a positive integer")
    check("start_local", "start_local",
          lambda v: None if isinstance(v, str) and _LOCAL_CLOCK.match(v)
          else "must be HH:MM")
    check("target_attendance", "target_attendance",
          lambda v: None if isinstance(v, int) and not isinstance(v, bool) and v >= 1
          else "must be an integer >= 1")
    check("soft_budget_usd", "soft_budget_usd",
          lambda v: check_positive_number(v, "soft_budget_usd"))
    check("budget_currency", "budget_currency",
          lambda v: None if v == "USD" else "the comparison budget must be USD")
    preferred = entry.get("event_duration_hours")
    fallback = entry.get("fallback_event_duration_hours")
    if (isinstance(preferred, int) and not isinstance(preferred, bool)
            and isinstance(fallback, int) and not isinstance(fallback, bool)
            and preferred <= fallback):
        errors.append(("event_duration_hours", "paired_window",
                       "the preferred programme must be longer than the fallback"))
    for field in CITY_STORE_BRIEF_FIELDS:
        if field not in entry:
            errors.append((field, "required", "missing required key"))
    return sorted(errors, key=lambda item: (item[0], item[1], item[2]))


VALIDATION_KINDS = ["venue", "speaker", "community", "local_community",
                    "calendar_conflict", "city_bundle", "speaker_research",
                    "city_store_brief", "holiday_coverage_ledger"]
OBJECT_KINDS = ("city_bundle", "speaker_research", "city_store_brief",
                "holiday_coverage_ledger")
_LOCAL_CLOCK = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Non-anchored variant for extracting ISO dates from prose text (e.g.
# evidence.observed_facts activity windows).
ISO_DATE_ANYWHERE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
# P2 R2 (v2.11): strict first-range coverage-window pattern, the same
# first-range contract P1's `_title_quarter` uses in bundle_assembler.py.
# A non-null date_window must BEGIN at byte 0 with
# `YYYY-MM-DD to YYYY-MM-DD` or `YYYY-MM-DD through YYYY-MM-DD`; trailing
# prose is permitted and only the first range is used.
DATE_WINDOW_FIRST_RANGE_RE = re.compile(
    r"^(\d{4}-\d{2}-\d{2})\s+(?:to|through)\s+(\d{4}-\d{2}-\d{2})")
# Sourced venue closing time: HH:MM in the 24-hour clock, zero-padded.
CLOSING_TIME_RE = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
URL_PREFIXES = ("http://", "https://")

# ---------------------------------------------------------------------------
# Small validation helpers. Each returns (rule, message) pairs.
# ---------------------------------------------------------------------------


def _is_bool(value):
    return isinstance(value, bool)


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _check_iso_date(value):
    if not isinstance(value, str) or not ISO_DATE_RE.match(value):
        return "expected ISO 8601 date YYYY-MM-DD, got {!r}".format(value)
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        return "not a real calendar date: {!r}".format(value)
    return None


def _is_future_date(value):
    """Return True when an ISO date string is after the current date.

    Used by the v2.15 platform-provenance checks (platform_evidence
    verified_at must be a real ISO date not in the future). Malformed or
    non-string values are never future (the type check reports them).
    """
    try:
        return (datetime.strptime(value, "%Y-%m-%d").date()
                > datetime.now().date())
    except (TypeError, ValueError):
        return False


def _active_platform_coverage(platform_registry):
    """Return {slug: tuple(city_slugs)} for ACTIVE registry records.

    Accepts an in-memory venue-platforms registry array (the
    references/venue_platforms.json shape). Only records with
    status == 'active' contribute coverage; stale/removed records never do.
    This is a pure helper — validate_venue never performs registry file I/O
    and the ordinary CLI stays registry-free.
    """
    out = {}
    for rec in platform_registry or []:
        if not isinstance(rec, dict) or rec.get("status") != "active":
            continue
        includes = (rec.get("coverage") or {}).get("includes")
        if isinstance(includes, list):
            out[rec.get("slug")] = tuple(includes)
    return out


def _check_closing_time(value):
    """HH:MM (24-hour, zero-padded) or an error message."""
    if not isinstance(value, str) or not CLOSING_TIME_RE.match(value):
        return "expected HH:MM (24-hour) closing time, got {!r}".format(value)
    return None


def _compare_times(a, b):
    """Return -1/0/1 comparing two HH:MM strings (both validated)."""
    if a == b:
        return 0
    return -1 if a < b else 1


def _check_window_evidence(value):
    """Validate event_window_evidence: null or exactly
    {url, title, accessed_on, claim} with a claim-bearing HTTP(S) source.

    Returns a list of (path, rule, message) tuples (empty when valid).
    """
    errors = []
    if value is None:
        return errors
    if not isinstance(value, dict):
        return [("event_window_evidence", "type",
                 "expected object or null")]
    for key in value:
        if key not in ("url", "title", "accessed_on", "claim"):
            errors.append(("event_window_evidence." + key, "unknown_key",
                           "rejected unknown key"))
    for key, checker, label in (
        ("url", _check_url, "HTTP(S) URL"),
        ("title", lambda v: _check_nonempty_str(v, "source title"),
         "source title"),
        ("accessed_on", _check_iso_date, "ISO date"),
        ("claim", lambda v: _check_nonempty_str(v, "window claim"),
         "window claim"),
    ):
        if key not in value:
            errors.append(("event_window_evidence." + key, "required",
                           "missing required field"))
            continue
        msg = checker(value[key])
        if msg:
            errors.append(("event_window_evidence." + key, "type", msg))
    return errors


def _check_url(value):
    if not isinstance(value, str) or not value:
        return "expected non-empty HTTP(S) URL"
    if not value.startswith(URL_PREFIXES):
        return "expected http:// or https:// URL, got {!r}".format(value[:80])
    return None


def _check_nonempty_str(value, label="string"):
    if not isinstance(value, str) or not value.strip():
        return "expected non-empty {}".format(label)
    return None


def _check_str_list(value, allow_empty=True, label="string list"):
    if not isinstance(value, list):
        return "expected {}".format(label)
    if not allow_empty and not value:
        return "expected non-empty {}".format(label)
    for item in value:
        if not isinstance(item, str) or not item.strip():
            return "expected {} of non-empty strings".format(label)
    return None


def _check_enum(value, allowed, label):
    if value not in allowed:
        return "value {!r} not in allowed set {}".format(value, sorted(allowed))
    return None


def _check_enum_list(value, allowed, label):
    if not isinstance(value, list):
        return "expected {} of enum values".format(label)
    for item in value:
        if not isinstance(item, str) or item not in allowed:
            return "{} value {!r} not in allowed set {}".format(
                label, item, sorted(allowed))
    return None


def _check_official_source_url(value):
    """HTTP(S) group/organizer claim-bearing URL; a directory, search
    result, or aggregator listing is invalid as final evidence."""
    msg = _check_url(value)
    if msg:
        return msg
    lowered = value.lower()
    for marker in DISCOVERY_SOURCE_MARKERS:
        if marker in lowered:
            return ("source_url {!r} is a directory/aggregator/search "
                    "listing; an official group/organizer page is "
                    "required".format(value[:80]))
    return None


def _check_local_community_focus_tags(value):
    """Non-empty, deduplicated closed-enum focus-tag array."""
    if not isinstance(value, list):
        return "expected focus_tags array"
    if not value:
        return "expected non-empty focus_tags array"
    for item in value:
        if not isinstance(item, str) or item not in LOCAL_COMMUNITY_FOCUS_TAGS:
            return "focus_tags value {!r} not in allowed set {}".format(
                item, sorted(LOCAL_COMMUNITY_FOCUS_TAGS))
    if len(set(value)) != len(value):
        return "focus_tags must be deduplicated"
    return None


def _recent_activity_date(text, reference_iso):
    """Return True when text carries an ISO date within the 12 months
    (365 days) preceding reference_iso (YYYY-MM-DD)."""
    try:
        reference = datetime.strptime(reference_iso, "%Y-%m-%d")
    except (TypeError, ValueError):
        return False
    for match in ISO_DATE_ANYWHERE_RE.finditer(text):
        try:
            candidate = datetime.strptime(match.group(0), "%Y-%m-%d")
        except ValueError:
            continue
        days = (reference - candidate).days
        if 0 <= days <= ACTIVE_ACTIVITY_WINDOW_DAYS:
            return True
    return False


def _contact_label_has_private_data(label):
    """Return True when a public contact label embeds an email address or
    phone number (private data is never stored for local communities)."""
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", label):
        return True
    if re.search(r"\+?\d[\d\s().-]{7,}\d", label):
        return True
    return False


def _check_bool(value):
    if not isinstance(value, bool):
        return "expected boolean, got {}".format(type(value).__name__)
    return None


def _check_int(value, minimum=None):
    if _is_bool(value) or not isinstance(value, int):
        return "expected integer, got {}".format(type(value).__name__)
    if minimum is not None and value < minimum:
        return "value {} below minimum {}".format(value, minimum)
    return None


def _check_number(value, minimum=None, maximum=None):
    if not _is_number(value):
        return "expected number, got {}".format(type(value).__name__)
    if not math.isfinite(value):
        return "expected a finite number, got {}".format(value)
    if minimum is not None and value < minimum:
        return "value {} below minimum {}".format(value, minimum)
    if maximum is not None and value > maximum:
        return "value {} above maximum {}".format(value, maximum)
    return None


def check_positive_number(value, label="number"):
    """Return an error message unless value is a positive finite number.

    The single positive-finite budget validator shared by the scorer CLI,
    city input, city bundle, shortlist metadata, and Run A/Run B
    continuity checks. Rejects booleans, non-numbers, NaN/Infinity, zero,
    and negative values.
    """
    if not _is_number(value):
        return "expected {} as a positive finite number, got {}".format(
            label, type(value).__name__)
    if not math.isfinite(value):
        return "expected {} as a finite number, got {}".format(label, value)
    if value <= 0:
        return "expected {} greater than 0, got {}".format(label, value)
    return None


def _reject_non_finite(constant):
    """JSON parse_constant callback that rejects NaN/Infinity/-Infinity."""
    raise ValueError("non-finite JSON constant {!r} is not allowed".format(constant))


def load_json_strict(path):
    """Load JSON from path with strict parsing that rejects the non-finite
    constants NaN, Infinity, and -Infinity.

    Python's default JSON parser accepts these non-standard tokens; a
    plan-event file must never contain them (they are not portable JSON and
    can smuggle an unknown/non-numeric price past the numeric-cost gate).
    Every plan-event JSON entry point (validate_schema CLI, score_venues,
    bundle_assembler) uses this loader.
    """
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh, parse_constant=_reject_non_finite)


# ---------------------------------------------------------------------------
# Field-level checks: (field, checker) tuples in canonical order.
# ---------------------------------------------------------------------------


def _common_evidence_checks(entry, path):
    def _p(field):
        return field if not path else path + "." + field

    errors = []
    if "source_url" not in entry:
        errors.append((_p("source_url"), "required", "missing required field"))
    else:
        msg = _check_url(entry["source_url"])
        if msg:
            errors.append((_p("source_url"), "url", msg))
    if "source_title" not in entry:
        errors.append((_p("source_title"), "required", "missing required field"))
    else:
        msg = _check_nonempty_str(entry["source_title"], "source title")
        if msg:
            errors.append((_p("source_title"), "type", msg))
    if "accessed_on" not in entry:
        errors.append((_p("accessed_on"), "required", "missing required field"))
    else:
        msg = _check_iso_date(entry["accessed_on"])
        if msg:
            errors.append((_p("accessed_on"), "date", msg))
    if "needs_human_verify" not in entry:
        errors.append((_p("needs_human_verify"), "required", "missing required field"))
    else:
        msg = _check_bool(entry["needs_human_verify"])
        if msg:
            errors.append((_p("needs_human_verify"), "type", msg))
    if "verification_questions" not in entry:
        errors.append(
            (_p("verification_questions"), "required", "missing required field")
        )
    else:
        msg = _check_str_list(entry["verification_questions"], allow_empty=True)
        if msg:
            errors.append((_p("verification_questions"), "type", msg))
    return errors


def _reject_unknown_keys(entry, allowed, path, extra_keys=()):
    def _p(field):
        return field if not path else path + "." + field

    errors = []
    allowed_with_extra = set(allowed) | set(extra_keys)
    for key in entry:
        if key not in allowed_with_extra:
            errors.append((_p(key), "unknown_key", "rejected unknown key"))
    return errors


# ---------------------------------------------------------------------------
# Entry validators. Each returns a list of (path, rule, message) tuples.
# ---------------------------------------------------------------------------


def validate_venue(entry, allow_script_fields=False, v20=False,
                   platform_registry=None):
    """Validate one venue entry.

    allow_script_fields=True permits the script-owned output fields
    (score, score_breakdown, disqualification_reasons, venue_tier,
    tier_reasons, venue_flags) that score_venues.py and bundle_assembler.py
    emit. Raw research input must leave them unset (absent, null, or empty
    list).

    v20=True validates a historical schema 2.0 venue for the dedicated
    read-only compatibility path (summary rendering only). The v2.2
    sourced-window, coordinate, and cost-rate-unit fields are NOT required
    and their cross-field rules are not applied; a 2.0 bundle cannot be
    backfilled or recomputed.

    platform_registry is an OPTIONAL in-memory list of venue-platform
    registry records (references/venue_platforms.json shape). It is passed
    only by the v2.15 helper/integration path that needs active/coverage
    facts; the ordinary venue CLI and all existing callers pass nothing and
    the anti-fabrication registry checks are skipped (no registry file I/O
    ever happens inside this validator).
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "address", "capacity_comfortable", "capacity_basis",
        "screen_status", "wifi_status", "catering_policy", "recording_suitability",
        "estimated_cost_usd", "cost_basis", "booking_url",
        "cost_local_amount", "cost_local_currency",
        "hourly_rate_usd", "estimated_hours", "rate_estimate_note",
        "hourly_rate_local", "rate_currency",
        "verification_question_kinds",
        "score", "score_breakdown", "disqualification_reasons",
        "venue_tier", "tier_reasons", "venue_flags",
    } | set(COMMON_EVIDENCE_FIELDS)
    if not v20:
        allowed |= {
            "cost_rate_unit",
            "opening_hours", "closing_time", "max_booking_hours",
            "event_window_status", "event_window_evidence",
            "latitude", "longitude",
            # v2.15 additive platform provenance (schema 2.4 unchanged).
            "source_type", "venue_id", "platform_slug", "listing_url",
            "platform_evidence",
        }
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "venue name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("address", lambda v: None if v is None else _check_nonempty_str(v, "address")),
        ("capacity_comfortable", lambda v: _check_int(v, minimum=0)),
        ("capacity_basis", lambda v: _check_enum(v, VENUE_CAPACITY_BASIS, "capacity_basis")),
        ("screen_status", lambda v: _check_enum(v, VENUE_SCREEN_STATUS, "screen_status")),
        ("wifi_status", lambda v: _check_enum(v, VENUE_WIFI_STATUS, "wifi_status")),
        ("catering_policy", lambda v: _check_enum(v, VENUE_CATERING_POLICY, "catering_policy")),
        ("recording_suitability", lambda v: _check_enum(v, VENUE_RECORDING_SUITABILITY, "recording_suitability")),
        ("estimated_cost_usd", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("cost_basis", lambda v: _check_enum(v, VENUE_COST_BASIS, "cost_basis")),
        ("booking_url", lambda v: None if v is None else _check_url(v)),
        ("cost_local_amount", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("cost_local_currency", lambda v: None if v is None else _check_nonempty_str(v, "currency code")),
        ("hourly_rate_usd", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("estimated_hours", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("rate_estimate_note", lambda v: None if v is None else _check_nonempty_str(v, "rate estimate note")),
        ("hourly_rate_local", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("rate_currency", lambda v: None if v is None else _check_nonempty_str(v, "currency code")),
        ("verification_question_kinds",
         lambda v: _check_enum_list(v, VERIFICATION_QUESTION_KINDS, "verification_question_kinds")),
    ]
    if not v20:
        checks += [
            ("cost_rate_unit", lambda v: _check_enum(v, COST_RATE_UNITS, "cost_rate_unit")),
            ("opening_hours", lambda v: None if v is None else _check_nonempty_str(v, "opening hours")),
            ("closing_time", lambda v: None if v is None else _check_closing_time(v)),
            ("max_booking_hours", lambda v: None if v is None else check_positive_number(v, "max_booking_hours")),
            ("event_window_status", lambda v: _check_enum(v, EVENT_WINDOW_STATUS, "event_window_status")),
            ("latitude", lambda v: None if v is None else _check_number(v, minimum=-90, maximum=90)),
            ("longitude", lambda v: None if v is None else _check_number(v, minimum=-180, maximum=180)),
        ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))
    if not v20:
        errors.extend(_check_window_evidence(entry.get("event_window_evidence")))

    # Script-owned output fields.
    if "score" in entry and entry["score"] is not None:
        if allow_script_fields:
            msg = _check_number(entry["score"], minimum=0, maximum=1)
            if msg:
                errors.append(("score", "type", msg))
        else:
            errors.append(("score", "script_owned", "raw venue input must not set score"))
    if "score_breakdown" in entry and entry["score_breakdown"] is not None:
        if allow_script_fields:
            if not isinstance(entry["score_breakdown"], dict):
                errors.append(("score_breakdown", "type", "expected object or null"))
        else:
            errors.append(
                ("score_breakdown", "script_owned",
                 "raw venue input must not set score_breakdown")
            )
    if "disqualification_reasons" in entry:
        msg = _check_str_list(entry["disqualification_reasons"], allow_empty=True,
                              label="reason list")
        if msg:
            errors.append(("disqualification_reasons", "type", msg))
        elif not allow_script_fields and entry["disqualification_reasons"]:
            errors.append(
                ("disqualification_reasons", "script_owned",
                 "raw venue input must not set disqualification_reasons")
            )
    for script_field in ("venue_tier", "tier_reasons", "venue_flags"):
        if script_field in entry:
            if not allow_script_fields and entry[script_field] is not None:
                errors.append((script_field, "script_owned",
                               "raw venue input must not set {}".format(script_field)))
    if "venue_tier" in entry and entry["venue_tier"] is not None and allow_script_fields:
        msg = _check_enum(entry["venue_tier"], VENUE_TIERS, "venue_tier")
        if msg:
            errors.append(("venue_tier", "type", msg))
    if "tier_reasons" in entry and entry["tier_reasons"] is not None:
        if not allow_script_fields:
            errors.append(("tier_reasons", "script_owned",
                           "raw venue input must not set tier_reasons"))
        else:
            msg = _check_str_list(entry["tier_reasons"], allow_empty=True,
                                  label="tier reason list")
            if msg:
                errors.append(("tier_reasons", "type", msg))
    if "venue_flags" in entry and entry["venue_flags"] is not None:
        if not allow_script_fields:
            errors.append(("venue_flags", "script_owned",
                           "raw venue input must not set venue_flags"))
        else:
            msg = _check_enum_list(entry["venue_flags"], VENUE_FLAGS, "venue_flags")
            if msg:
                errors.append(("venue_flags", "type", msg))

    # Cross-field: null cost is only allowed with unknown cost basis.
    cost = entry.get("estimated_cost_usd")
    basis = entry.get("cost_basis")
    if cost is None and basis != "unknown":
        errors.append(
            ("estimated_cost_usd", "anti_fabrication",
             "null cost is only allowed when cost_basis is unknown; null is not free")
        )
    if basis == "free" and cost not in (0, 0.0):
        errors.append(
            ("estimated_cost_usd", "anti_fabrication",
             "cost_basis free requires estimated_cost_usd 0")
        )

    # Amendment 3: USD drives scoring, but the original local-currency
    # amount and currency code must be preserved as source evidence for
    # per-city USD conversion verification.
    if cost is None:
        if entry.get("cost_local_amount") is not None or entry.get("cost_local_currency") is not None:
            errors.append(
                ("cost_local_amount", "anti_fabrication",
                 "null cost requires cost_local_amount and cost_local_currency null")
            )
    else:
        if entry.get("cost_local_amount") is None:
            errors.append(
                ("cost_local_amount", "required",
                 "known cost requires the original local-currency amount")
            )
        if not entry.get("cost_local_currency"):
            errors.append(
                ("cost_local_currency", "required",
                 "known cost requires the original local-currency code")
            )

    # Rate-derived estimates: explicit USD hourly rate times estimated
    # hours, with the product rule and a final-quote/booking-terms
    # verification question when the estimate is not a written quote.
    rate_fields = ("hourly_rate_usd", "estimated_hours", "rate_estimate_note")
    if basis == "estimated_from_rate":
        if entry.get("hourly_rate_usd") is None:
            errors.append(("hourly_rate_usd", "required",
                           "estimated_from_rate requires hourly_rate_usd"))
        if entry.get("estimated_hours") is None:
            errors.append(("estimated_hours", "required",
                           "estimated_from_rate requires estimated_hours"))
        if entry.get("estimated_hours") is not None and entry["estimated_hours"] <= 0:
            errors.append(("estimated_hours", "type",
                           "estimated_hours must be a positive number of hours"))
        if not entry.get("rate_estimate_note"):
            errors.append(("rate_estimate_note", "required",
                           "estimated_from_rate requires rate_estimate_note"))
        if entry.get("estimated_hours") is not None and entry.get("hourly_rate_usd") is not None \
                and cost is not None:
            product = entry["hourly_rate_usd"] * entry["estimated_hours"]
            if abs(cost - product) > RATE_PRODUCT_TOLERANCE:
                errors.append(
                    ("estimated_cost_usd", "rate_product",
                     "estimated_cost_usd {} must equal hourly_rate_usd * estimated_hours "
                     "({} * {} = {}) within tolerance {}".format(
                         cost, entry["hourly_rate_usd"], entry["estimated_hours"],
                         product, RATE_PRODUCT_TOLERANCE))
                )
        kinds = entry.get("verification_question_kinds") or []
        if not any(k in ("final_quote", "booking_terms") for k in kinds):
            errors.append(
                ("verification_question_kinds", "rate_estimate",
                 "estimated_from_rate requires a final_quote or booking_terms "
                 "verification question unless a written quote is supplied")
            )
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "estimated_from_rate requires needs_human_verify true (rate estimate "
                 "is not a written quote)")
            )
        # Local-rate operands are optional but must be paired.
        if (entry.get("hourly_rate_local") is None) != (entry.get("rate_currency") is None):
            errors.append(
                ("hourly_rate_local", "anti_fabrication",
                 "hourly_rate_local and rate_currency must both be set or both be null")
            )
    else:
        for field in rate_fields + ("hourly_rate_local", "rate_currency"):
            if entry.get(field) is not None:
                errors.append(
                    (field, "rate_derived",
                     "{} must be null unless cost_basis is estimated_from_rate".format(field))
                )

    # v2.2 complete cost-rate-unit cross-field contract. `cost_rate_unit`
    # is non-null for every cost basis. `estimated_from_rate` is always an
    # hourly rate; published day/event/package prices, written quotes, free
    # records, and unknown costs never become multiplied estimates.
    if not v20:
        unit = entry.get("cost_rate_unit")
        if basis == "estimated_from_rate":
            if unit != "hour":
                errors.append(
                    ("cost_rate_unit", "rate_unit",
                     "estimated_from_rate requires cost_rate_unit hour, got {!r}".format(unit))
                )
        elif basis == "published_rate":
            if unit not in ("hour", "day", "event", "package"):
                errors.append(
                    ("cost_rate_unit", "rate_unit",
                     "published_rate requires cost_rate_unit hour, day, event, or package, "
                     "got {!r}".format(unit))
                )
        else:  # written_quote, free, unknown
            if unit != "unknown":
                errors.append(
                    ("cost_rate_unit", "rate_unit",
                     "cost_basis {!r} requires cost_rate_unit unknown, got {!r}".format(
                         basis, unit))
                )

    # v2.2 sourced venue access window. A non-unknown status must carry
    # claim-bearing HTTP(S) evidence; `unknown` requires null evidence, a
    # soft event_window verification question, and needs_human_verify true.
    if not v20:
        window_status = entry.get("event_window_status")
        window_evidence = entry.get("event_window_evidence")
        if window_status in ("allows_to_5", "allows_to_6", "cannot_to_5"):
            if not window_evidence:
                errors.append(
                    ("event_window_evidence", "required",
                     "event_window_status {!r} requires claim-bearing "
                     "event_window_evidence".format(window_status))
                )
        elif window_status == "unknown":
            if window_evidence is not None:
                errors.append(
                    ("event_window_evidence", "anti_fabrication",
                     "event_window_status unknown requires null event_window_evidence")
                )
            if "event_window" not in (entry.get("verification_question_kinds") or []):
                errors.append(
                    ("verification_question_kinds", "event_window",
                     "unknown event_window_status requires a soft event_window "
                     "verification question")
                )
            if entry.get("needs_human_verify") is not True:
                errors.append(
                    ("needs_human_verify", "anti_fabrication",
                     "unknown event_window_status requires needs_human_verify true")
                )

        # A support claim that contradicts a recorded closing time is
        # fabricated: `allows_to_5` supports an event ending at 17:00, so a
        # closing time before 17:00 cannot support it; `allows_to_6` likewise
        # requires closing at/after 18:00. A before-end closing time is valid
        # only with evidenced non-support (`cannot_to_5`); absent evidence the
        # status must remain unknown.
        closing = entry.get("closing_time")
        if closing is not None:
            if window_status == "allows_to_5" and _compare_times(closing, "17:00") < 0:
                errors.append(
                    ("closing_time", "window_contradiction",
                     "closing_time {} contradicts event_window_status allows_to_5 "
                     "(an event ending at 17:00 cannot close earlier)".format(closing))
                )
            if window_status == "allows_to_6" and _compare_times(closing, "18:00") < 0:
                errors.append(
                    ("closing_time", "window_contradiction",
                     "closing_time {} contradicts event_window_status allows_to_6 "
                     "(an event ending at 18:00 cannot close earlier)".format(closing))
                )

        # v2.2 optional sourced WGS84 coordinates: both finite numbers in range
        # or both null. A non-null pair requires claim-bearing HTTP(S)
        # `evidence.geo` verified against the sourced venue address/city.
        lat = entry.get("latitude")
        lon = entry.get("longitude")
        if (lat is None) != (lon is None):
            errors.append(
                ("latitude", "coordinate_pair",
                 "latitude and longitude must both be set or both be null")
            )
        # A point is a pair of numbers, never a numeric string: the page plots
        # numbers and silently drops a string pair, so the brief must refuse it
        # here rather than let a store carry a pin the renderer cannot draw.
        for label, number, low, high in (("latitude", lat, -90, 90),
                                         ("longitude", lon, -180, 180)):
            if number is None:
                continue
            if not _is_number(number):
                errors.append(
                    (label, "type",
                     "{} must be a finite number, not {!r}".format(label, number))
                )
            elif not low <= number <= high:
                errors.append(
                    (label, "range",
                     "{} must be a finite number in [{}, {}]".format(label, low, high))
                )
        if lat is not None and lon is not None:
            geo = (entry.get(EVIDENCE_EXTRA_KEY) or {}).get("geo") \
                if isinstance(entry.get(EVIDENCE_EXTRA_KEY), dict) else None
            if not isinstance(geo, str) or not geo.startswith(URL_PREFIXES):
                errors.append(
                    (EVIDENCE_EXTRA_KEY + ".geo", "required",
                     "non-null coordinates require claim-bearing HTTP(S) "
                     "evidence.geo")
                )
            # The `map_location_unknown` flag is emitted by the scorer; a
            # null pair is accepted (flag), never rejected.

    # Verification question kinds: closed enum, 1:1 with questions, and a
    # false needs_human_verify can never carry a question of either kind.
    questions = entry.get("verification_questions") or []
    kinds = entry.get("verification_question_kinds") or []
    if len(kinds) != len(questions):
        errors.append(
            ("verification_question_kinds", "pairing",
             "verification_question_kinds length {} does not match "
             "verification_questions length {}".format(len(kinds), len(questions)))
        )
    if entry.get("needs_human_verify") is False and (questions or kinds):
        errors.append(
            ("needs_human_verify", "anti_fabrication",
             "needs_human_verify false cannot carry verification questions")
        )

    # Screen/Wi-Fi are soft operational fields in v2: `no` or `unknown`
    # keeps the venue in consideration with a manual verification question
    # (Joe may supply equipment or accept a workaround), never an automatic
    # exclusion.
    if entry.get("screen_status") != "confirmed" and entry.get("screen_status") is not None:
        if "screen" not in kinds:
            errors.append(
                ("verification_question_kinds", "screen",
                 "screen_status {} requires a soft screen verification question".format(
                     entry.get("screen_status")))
            )
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "non-confirmed screen_status requires needs_human_verify true")
            )
    if entry.get("wifi_status") != "confirmed" and entry.get("wifi_status") is not None:
        if "wifi" not in kinds:
            errors.append(
                ("verification_question_kinds", "wifi",
                 "wifi_status {} requires a soft wifi verification question".format(
                     entry.get("wifi_status")))
            )
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "non-confirmed wifi_status requires needs_human_verify true")
            )

    # Amendment 1: a venue with no published price stays in consideration.
    # Null cost with an unknown basis must carry a soft cost_unknown
    # question so Joe is explicitly asked to confirm cost with the venue.
    if cost is None and basis == "unknown":
        if "cost_unknown" not in kinds:
            errors.append(
                ("verification_question_kinds", "cost_unknown",
                 "null cost requires a soft cost_unknown verification question")
            )
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "null cost requires needs_human_verify true (confirm cost with venue)")
            )

    # v2.15 platform provenance (additive, schema 2.4 unchanged). A raw
    # venue entry may declare `source_type: platform` or `source_type: web`.
    # Platform sources require `venue_id` + `platform_slug` + `listing_url`
    # + `platform_evidence` together; `venue_id` must start with the
    # platform slug plus ':'; `platform_evidence.source_url` must equal the
    # listing URL; `verified_at` must be a real ISO date not in the future.
    # The registry-aware anti-fabrication checks (active registered
    # platform, city coverage) run ONLY when an explicit in-memory
    # platform_registry is passed — the ordinary CLI never performs registry
    # file I/O. Legacy v1 and frozen schema-2.0 compat paths never see these
    # fields.
    if not v20:
        source_type = entry.get("source_type")
        if source_type is not None and source_type not in ("platform", "web"):
            errors.append(("source_type", "type",
                           "source_type must be one of platform, web"))
        if source_type == "platform":
            if not entry.get("venue_id"):
                errors.append(("venue_id", "required",
                               "platform source requires venue_id"))
            else:
                platform_slug = entry.get("platform_slug")
                if (platform_slug and isinstance(entry["venue_id"], str)
                        and not entry["venue_id"].startswith(platform_slug + ":")):
                    errors.append(("venue_id", "type",
                                   "platform venue_id must start with "
                                   "platform_slug plus ':'"))
            if not entry.get("platform_slug"):
                errors.append(("platform_slug", "required",
                               "platform source requires platform_slug"))
            if not entry.get("listing_url"):
                errors.append(("listing_url", "required",
                               "platform source requires listing_url"))
            else:
                if not (isinstance(entry["listing_url"], str)
                        and entry["listing_url"].startswith("https://")):
                    errors.append(("listing_url", "type",
                                   "listing_url must be a non-empty HTTPS "
                                   "direct listing URL"))
            pe = entry.get("platform_evidence")
            if not pe:
                errors.append(("platform_evidence", "required",
                               "platform source requires platform_evidence"))
            elif not isinstance(pe, dict):
                errors.append(("platform_evidence", "type",
                               "expected object"))
            else:
                for key in pe:
                    if key not in ("source_url", "verified_at"):
                        errors.append(("platform_evidence." + key,
                                       "unknown_key", "rejected unknown key"))
                if "source_url" not in pe:
                    errors.append(("platform_evidence.source_url", "required",
                                   "missing required field"))
                elif pe["source_url"] != entry.get("listing_url"):
                    errors.append(("platform_evidence.source_url",
                                   "reference_mismatch",
                                   "platform_evidence.source_url must equal "
                                   "listing_url"))
                if "verified_at" not in pe:
                    errors.append(("platform_evidence.verified_at", "required",
                                   "missing required field"))
                else:
                    msg = _check_iso_date(pe["verified_at"])
                    if msg:
                        errors.append(("platform_evidence.verified_at",
                                       "type", msg))
                    elif _is_future_date(pe["verified_at"]):
                        errors.append(("platform_evidence.verified_at",
                                       "future",
                                       "platform_evidence.verified_at must "
                                       "be a real ISO date not in the future"))
            if platform_registry is not None:
                active = _active_platform_coverage(platform_registry)
                slug = entry.get("platform_slug")
                if slug and slug not in active:
                    errors.append(("platform_slug", "anti_fabrication",
                                   "platform source must reference an "
                                   "active registered platform"))
                elif slug and entry.get("city_slug"):
                    if entry["city_slug"] not in active.get(slug, ()):
                        errors.append(("platform_slug", "anti_fabrication",
                                       "platform source platform is not "
                                       "registered for {}".format(
                                           entry["city_slug"])))
    return errors


def validate_venue_v1(entry):
    """Validate one venue entry under the historical v1 contract.

    Used ONLY by the explicit legacy read path (validate_city_bundle with
    legacy=True) for readers that display old artifacts. v1 venues carry no
    verification_question_kinds, no local/rate cost fields, and no
    venue_tier/tier_reasons/venue_flags. This path never mutates,
    backfills, or republishes v1 bundles.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "address", "capacity_comfortable", "capacity_basis",
        "screen_status", "wifi_status", "catering_policy", "recording_suitability",
        "estimated_cost_usd", "cost_basis", "booking_url",
        "score", "score_breakdown", "disqualification_reasons",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "venue name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("address", lambda v: None if v is None else _check_nonempty_str(v, "address")),
        ("capacity_comfortable", lambda v: _check_int(v, minimum=0)),
        ("capacity_basis", lambda v: _check_enum(v, VENUE_CAPACITY_BASIS, "capacity_basis")),
        ("screen_status", lambda v: _check_enum(v, VENUE_SCREEN_STATUS, "screen_status")),
        ("wifi_status", lambda v: _check_enum(v, VENUE_WIFI_STATUS, "wifi_status")),
        ("catering_policy", lambda v: _check_enum(v, VENUE_CATERING_POLICY, "catering_policy")),
        ("recording_suitability", lambda v: _check_enum(v, VENUE_RECORDING_SUITABILITY, "recording_suitability")),
        ("estimated_cost_usd", lambda v: None if v is None else _check_number(v, minimum=0)),
        ("cost_basis", lambda v: _check_enum(v, VENUE_COST_BASIS_V1, "cost_basis")),
        ("booking_url", lambda v: None if v is None else _check_url(v)),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    # v1 script-owned output fields are permitted in scored contexts.
    if "score" in entry and entry["score"] is not None:
        msg = _check_number(entry["score"], minimum=0, maximum=1)
        if msg:
            errors.append(("score", "type", msg))
    if "score_breakdown" in entry and entry["score_breakdown"] is not None:
        if not isinstance(entry["score_breakdown"], dict):
            errors.append(("score_breakdown", "type", "expected object or null"))
    if "disqualification_reasons" in entry:
        msg = _check_str_list(entry["disqualification_reasons"], allow_empty=True,
                              label="reason list")
        if msg:
            errors.append(("disqualification_reasons", "type", msg))

    # v1 cross-field cost rules.
    if entry.get("estimated_cost_usd") is None and entry.get("cost_basis") != "unknown":
        errors.append(
            ("estimated_cost_usd", "anti_fabrication",
             "null cost is only allowed when cost_basis is unknown; null is not free")
        )
    if entry.get("cost_basis") == "free" and entry.get("estimated_cost_usd") not in (0, 0.0):
        errors.append(
            ("estimated_cost_usd", "anti_fabrication",
             "cost_basis free requires estimated_cost_usd 0")
        )
    return errors


def validate_speaker(entry):
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "locality_evidence", "locality_status", "topics",
        "talk_evidence_url", "linkedin_url", "x_url", "contact_url",
        "relevance_score", "recommended_outreach",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "speaker name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("locality_evidence", lambda v: _check_nonempty_str(v, "locality evidence")),
        ("locality_status", lambda v: _check_enum(v, SPEAKER_LOCALITY_STATUS, "locality_status")),
        ("topics", lambda v: _check_str_list(v, allow_empty=False, label="topic list")),
        ("talk_evidence_url", _check_url),
        ("linkedin_url", lambda v: None if v is None else _check_url(v)),
        ("x_url", lambda v: None if v is None else _check_url(v)),
        ("contact_url", lambda v: None if v is None else _check_url(v)),
        ("relevance_score", lambda v: _check_number(v, minimum=0, maximum=1)),
        ("recommended_outreach", lambda v: _check_enum(v, SPEAKER_RECOMMENDED_OUTREACH, "recommended_outreach")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    # Cross-field anti-fabrication rules.
    if entry.get("recommended_outreach") == "invite":
        if not any(entry.get(k) for k in ("linkedin_url", "x_url", "contact_url")):
            errors.append(
                ("recommended_outreach", "anti_fabrication",
                 "invite requires at least one non-null linkedin_url, x_url, or contact_url")
            )
    if entry.get("locality_status") == "not_local" and entry.get("recommended_outreach") == "invite":
        errors.append(
            ("recommended_outreach", "anti_fabrication",
             "not_local speaker must not be recommended as invite")
        )
    if entry.get("needs_human_verify") is True and entry.get("recommended_outreach") == "invite":
        errors.append(
            ("recommended_outreach", "anti_fabrication",
             "unverified speaker must not be recommended as invite")
        )
    return errors


def validate_community(entry):
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "community_type", "topics", "estimated_members",
        "contact_url", "collaboration_fit",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "community name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("community_type", lambda v: _check_enum(v, COMMUNITY_TYPE, "community_type")),
        ("topics", lambda v: _check_str_list(v, allow_empty=False, label="topic list")),
        ("estimated_members", lambda v: None if v is None else _check_int(v, minimum=0)),
        ("contact_url", lambda v: None if v is None else _check_url(v)),
        ("collaboration_fit", lambda v: _check_enum(v, COMMUNITY_COLLABORATION_FIT, "collaboration_fit")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    # Missing public contact becomes a verification question, never a
    # fabricated organizer identity.
    if entry.get("contact_url") is None:
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "missing contact_url requires needs_human_verify true")
            )
        if not entry.get("verification_questions"):
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "missing contact_url requires a non-empty verification question")
            )
    return errors


def validate_local_community(entry):
    """Validate one v2.6 local-community research record.

    The v2.3 current-write contract replaces the legacy Run B
    `community` shape for the validated `communities` collection. Every
    record is an evidence-bound local audience/collaboration map entry
    for Joe — never a ranking, outreach authorization, or confirmed
    co-host commitment.

    Anti-fabrication rules enforced here:
    - `cohost_open: true` requires an own-page evidence phrase, human
      verification, and at least one verification question; `false`
      requires a null phrase (absence of evidence is not a negative
      claim).
    - `activity_status: active` requires an observed in-person activity
      fact dated within the preceding 12 months of `accessed_on` carried
      in `evidence.observed_facts`, and no unresolved activity question.
    - `intermittent` covers irregular/digital-first evidence and requires
      a precise verification question about current in-person activity.
    - `dormant` is for groups silent 12+ months; a recent activity date
      contradicts it.
    - Digital-only evidence (observed-facts markers) forces
      intermittent/dormant and an in-person verification question; it is
      never presented as an active local meetup.
    - `contact_info` is an obvious public route only: HTTP(S) URL plus a
      public-facing label; emails, phone numbers, and guessed/deep-search
      routes are refused.
    - `member_size_public`, `cadence`, `typical_venue`, and
      `contact_info` are null unless directly observed.
    - `source_url` must be the group/organizer's own claim-bearing page;
      directory/aggregator/search listings are invalid final evidence.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "group_name", "network", "city_slug", "focus_tags", "activity_status",
        "cohost_open", "cohost_evidence_phrase", "contact_info",
        "member_size_public", "cadence", "typical_venue", "source_url",
        "source_title", "accessed_on", "needs_human_verify",
        "verification_questions", "uncertainty_notes",
    }
    errors.extend(_reject_unknown_keys(entry, allowed, "",
                                       extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("group_name", lambda v: _check_nonempty_str(v, "group name")),
        ("network", lambda v: _check_nonempty_str(v, "network name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("focus_tags", _check_local_community_focus_tags),
        ("activity_status",
         lambda v: _check_enum(v, ACTIVITY_STATUS, "activity_status")),
        ("cohost_open", _check_bool),
        ("cohost_evidence_phrase",
         lambda v: None if v is None else _check_nonempty_str(v, "co-host evidence phrase")),
        ("contact_info",
         lambda v: None if v is None
         else (None if isinstance(v, dict) else "expected object or null")),
        ("member_size_public",
         lambda v: None if v is None else _check_int(v, minimum=0)),
        ("cadence", lambda v: None if v is None else _check_nonempty_str(v, "cadence")),
        ("typical_venue",
         lambda v: None if v is None else _check_nonempty_str(v, "typical venue")),
        ("source_url", _check_official_source_url),
        ("source_title", lambda v: _check_nonempty_str(v, "source title")),
        ("accessed_on", _check_iso_date),
        ("needs_human_verify", _check_bool),
        ("verification_questions",
         lambda v: _check_str_list(v, allow_empty=True,
                                   label="verification questions")),
        ("uncertainty_notes",
         lambda v: None if v is None else _check_nonempty_str(v, "uncertainty notes")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        if field == "contact_info" and entry[field] is None:
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    # Additive evidence object: observed_facts and inference are strings
    # when present; unknown keys inside evidence are rejected.
    ev = entry.get(EVIDENCE_EXTRA_KEY)
    if ev is not None:
        if not isinstance(ev, dict):
            errors.append((EVIDENCE_EXTRA_KEY, "type", "expected object or null"))
        else:
            for key in ev:
                if key not in ("observed_facts", "inference"):
                    errors.append((EVIDENCE_EXTRA_KEY + "." + key,
                                   "unknown_key", "rejected unknown key"))
            for key in ("observed_facts", "inference"):
                if key in ev:
                    msg = _check_nonempty_str(ev[key], key.replace("_", " "))
                    if msg:
                        errors.append((EVIDENCE_EXTRA_KEY + "." + key,
                                       "type", msg))

    questions = entry.get("verification_questions") or []
    observed_facts = ""
    if isinstance(ev, dict) and isinstance(ev.get("observed_facts"), str):
        observed_facts = ev["observed_facts"]

    # Cross-field anti-fabrication: co-host openness.
    cohost_open = entry.get("cohost_open")
    if cohost_open is True:
        if not entry.get("cohost_evidence_phrase"):
            errors.append(
                ("cohost_evidence_phrase", "required",
                 "cohost_open true requires a non-empty cohost_evidence_phrase "
                 "quoting the group's own-page language"))
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "cohost_open true requires needs_human_verify true (public-page "
                 "language is an invitation to assess, not confirmation)"))
        if not questions:
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "cohost_open true requires at least one verification question"))
    elif cohost_open is False:
        if entry.get("cohost_evidence_phrase") is not None:
            errors.append(
                ("cohost_evidence_phrase", "anti_fabrication",
                 "cohost_open false requires null cohost_evidence_phrase "
                 "(absence of evidence must not become a negative claim)"))

    # Public contact: an obvious public route from the claim-bearing page.
    # No email address, phone number, private handle, guessed route, or
    # deep-search result is stored.
    ci = entry.get("contact_info")
    if ci is not None:
        if not isinstance(ci, dict):
            errors.append(("contact_info", "type", "expected object or null"))
        else:
            for key in ci:
                if key not in ("label", "url"):
                    errors.append(("contact_info." + key, "unknown_key",
                                   "rejected unknown key"))
            if "label" not in ci:
                errors.append(("contact_info.label", "required",
                               "missing required field"))
            else:
                msg = _check_nonempty_str(ci["label"], "contact label")
                if msg:
                    errors.append(("contact_info.label", "type", msg))
                elif _contact_label_has_private_data(ci["label"]):
                    errors.append(
                        ("contact_info.label", "anti_fabrication",
                         "contact label must not contain an email address or "
                         "phone number"))
            if "url" not in ci:
                errors.append(("contact_info.url", "required",
                               "missing required field"))
            else:
                msg = _check_url(ci["url"])
                if msg:
                    errors.append(("contact_info.url", "url", msg))
                else:
                    url_lower = ci["url"].lower()
                    if ("mailto:" in url_lower or "tel:" in url_lower
                            or "search" in url_lower):
                        errors.append(
                            ("contact_info.url", "anti_fabrication",
                             "contact url must be an obvious public route from "
                             "the claim-bearing page, never a guessed or "
                             "deep-search route"))

    # Activity-status anti-fabrication.
    status = entry.get("activity_status")
    ref_date = entry.get("accessed_on")
    if status == "active":
        if not observed_facts:
            errors.append(
                (EVIDENCE_EXTRA_KEY + ".observed_facts", "required",
                 "active status requires an observed in-person activity fact "
                 "in evidence.observed_facts"))
        for q in questions:
            if _ACTIVE_UNRESOLVED_QUESTION_RE.search(q):
                errors.append(
                    ("verification_questions", "anti_fabrication",
                     "active status must not carry an unresolved question "
                     "asking whether the group is active"))
        if observed_facts and ref_date is not None:
            if not _recent_activity_date(observed_facts, ref_date):
                errors.append(
                    (EVIDENCE_EXTRA_KEY + ".observed_facts", "activity",
                     "active status requires an in-person activity date within "
                     "the 12 months preceding accessed_on in "
                     "evidence.observed_facts"))
    elif status == "intermittent":
        if not questions:
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "intermittent status requires a precise verification question "
                 "about current in-person activity"))
    elif status == "dormant":
        if observed_facts and ref_date is not None:
            if _recent_activity_date(observed_facts, ref_date):
                errors.append(
                    (EVIDENCE_EXTRA_KEY + ".observed_facts", "activity",
                     "dormant status contradicts an in-person activity date "
                     "within the 12 months preceding accessed_on"))

    # Digital-only groups are exceptional: intermittent/dormant only, with
    # an observed-facts statement and an in-person verification question.
    lowered_facts = observed_facts.lower()
    if any(marker in lowered_facts for marker in DIGITAL_ONLY_MARKERS):
        if status not in ("intermittent", "dormant"):
            errors.append(
                ("activity_status", "anti_fabrication",
                 "a digital-only group must be intermittent or dormant, never "
                 "presented as an active local meetup"))
        if not any("in-person" in q.lower() or "in person" in q.lower()
                   for q in questions):
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "a digital-only group requires a verification question about "
                 "any in-person presence"))
    return errors


def validate_calendar_conflict(entry):
    """Validate one schema-2.4 calendar record (current write).

    Required fields: event_name, city_slug, start_date (ISO), end_date
    (ISO or null, never before start_date), kind (closed enum), relevance
    (final closed enum), conflict_severity (closed enum). Unknown keys are
    rejected except the additive `evidence` object.

    Cross-field contract (v2.7 design memo):
    - kind=related: same topic AND same plausible attendee crowd as a
      Decentralized AI Day; relevance must NOT be other; severity means
      relevance/opportunity prominence ONLY, never logistics impact. The
      side-event marker predicate is allowed here (evidence-bounded).
    - kind=major_other: retained ONLY for material city logistics
      (transport, road access, hotel/venue demand, crowding); relevance
      MUST be other; conflict_severity MUST be none; the logistics reason
      must be EITHER evidenced in evidence.observed_facts OR explicitly
      framed as an unresolved logistics verification question (never
      manufactured — a record with neither, or with only an unrelated
      question, is refused); the side-event marker predicate is refused
      so no marker can render downstream.
    - Networking-only and job-fair events are rejected from this
      collection as a documented research-policy rule. The validator
      cannot structurally distinguish them (no structured field captures
      purpose, and the women-in-tech exception makes name heuristics
      unsafe), so the rule lives in the schema docs, SKILL.md research
      policy, and the category boundary; see the module docstring.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "event_name", "city_slug", "start_date", "end_date",
        "kind", "relevance", "conflict_severity",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("event_name", lambda v: _check_nonempty_str(v, "event name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("start_date", _check_iso_date),
        ("end_date", lambda v: None if v is None else _check_iso_date(v)),
        ("kind", lambda v: _check_enum(v, CALENDAR_KIND, "kind")),
        ("relevance", lambda v: _check_enum(v, CALENDAR_RELEVANCE, "relevance")),
        ("conflict_severity", lambda v: _check_enum(v, CALENDAR_CONFLICT_SEVERITY, "conflict_severity")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    if entry.get("start_date") and entry.get("end_date"):
        try:
            if datetime.strptime(entry["end_date"], "%Y-%m-%d") < datetime.strptime(
                entry["start_date"], "%Y-%m-%d"
            ):
                errors.append(
                    ("end_date", "date",
                     "end_date must not be before start_date")
                )
        except ValueError:
            pass  # already reported by the date checks above

    # Cross-field kind rules (only when the individual enums already passed).
    kind = entry.get("kind")
    relevance = entry.get("relevance")
    severity = entry.get("conflict_severity")
    if kind == "related":
        if relevance == "other":
            errors.append(
                ("relevance", "kind_relevance",
                 "kind 'related' requires a topic/audience relevance other "
                 "than 'other'; 'other' is reserved for major city logistics "
                 "records (major_other)"))
        # severity semantic (prominence only, never logistics) is a
        # documented interpretation of the closed enum; no extra value
        # check applies.
    elif kind == "major_other":
        if relevance != "other":
            errors.append(
                ("relevance", "kind_relevance",
                 "kind 'major_other' requires relevance 'other' (the record "
                 "is a logistics-only city event, not a topic recommendation)"))
        if severity != "none":
            errors.append(
                ("conflict_severity", "kind_severity",
                 "kind 'major_other' requires conflict_severity 'none'; the "
                 "retired logistics severity meaning must not leak into the "
                 "related-event UI"))
        # Evidence-or-verification boundary: the logistics reason must be
        # EITHER evidenced in evidence.observed_facts OR explicitly framed
        # as an unresolved logistics verification question. A record with
        # neither (including a question about something unrelated, e.g.
        # speaker availability) is refused — never manufacture a route,
        # closure, venue effect, or attendance effect.
        evidence = entry.get(EVIDENCE_EXTRA_KEY)
        observed_facts = ""
        if isinstance(evidence, dict) and isinstance(evidence.get("observed_facts"), str):
            observed_facts = evidence["observed_facts"]
        questions = entry.get("verification_questions")
        logistics_evidenced = bool(observed_facts.strip()) and bool(
            LOGISTICS_FRAME_RE.search(observed_facts))
        # The logistics-framing predicate runs only over verified string
        # question items. A malformed array (non-string item, or not a list
        # at all) already produced a deterministic "type" error via
        # _common_evidence_checks above; it must never crash the regex.
        logistics_questioned = False
        if isinstance(questions, list):
            logistics_questioned = any(
                isinstance(q, str) and LOGISTICS_FRAME_RE.search(q)
                for q in questions)
        if not logistics_evidenced and not logistics_questioned:
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "kind 'major_other' requires either non-empty logistics "
                 "evidence in evidence.observed_facts or an explicitly "
                 "logistics-framed verification question (the logistics "
                 "reason must be evidenced or framed as an unresolved "
                 "question, never manufactured)"))
        # No side-event marker downstream: refuse the literal marker
        # predicate inside evidence.inference for major_other records.
        inference = evidence.get("inference") if isinstance(evidence, dict) else None
        if isinstance(inference, str):
            folded = inference.casefold()
            if any(phrase in folded for phrase in SIDE_EVENT_MARKER_PHRASES):
                errors.append(
                    (EVIDENCE_EXTRA_KEY + ".inference", "anti_fabrication",
                     "kind 'major_other' must not carry the side-event "
                     "opportunity marker predicate in evidence.inference"))
    return errors


# v2.21 adjacent-event extensions: this mode only, never `calendar_conflicts`.
ADJACENT_OPPORTUNITY_KINDS = ["ai", "web3", "tech_hackathon"]
ADJACENT_STATUS = ["confirmed", "tentative", "cancelled", "postponed"]
ADJACENT_EXTENSION_KEYS = ("opportunity_kind", "status", "rail")
ADJACENT_RAIL_KEYS = [
    "origin_station", "destination_station", "minutes", "service_dates",
    "source_url", "source_title", "accessed_on", "observed_facts",
]
ADJACENT_TIER_SAME_CITY, ADJACENT_TIER_SHORT_HOP = "same_city", "short_hop"


def _iso_day(value):
    """Return a `date` for a valid ISO date string, else None."""
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def adjacent_tier(city_slug, host_city_slug):
    """Derive `same_city`/`short_hop`; never accepted from the caller."""
    city = city_resolver.normalize(city_slug)
    host = city_resolver.normalize(host_city_slug)
    if not city or not host:
        return None
    return ADJACENT_TIER_SAME_CITY if city == host else ADJACENT_TIER_SHORT_HOP


def _validate_adjacent_rail(rail, start_day, end_day, rail_path):
    """Validate the rail citation; its direct-train provenance is documented."""
    if not isinstance(rail, dict):
        return [(rail_path, "type", "expected object")]
    errors = _reject_unknown_keys(rail, ADJACENT_RAIL_KEYS, rail_path)
    checks = [
        ("origin_station", lambda v: _check_nonempty_str(v, "origin station")),
        ("destination_station", lambda v: _check_nonempty_str(v, "destination station")),
        ("minutes", lambda v: _check_int(v, minimum=1)),
        ("source_url", _check_url),
        ("source_title", lambda v: _check_nonempty_str(v, "source title")),
        ("accessed_on", _check_iso_date),
        ("observed_facts", lambda v: _check_nonempty_str(v, "observed facts")),
    ]
    for field, checker in checks:
        if field not in rail:
            errors.append((rail_path + "." + field, "required", "missing required field"))
        elif (msg := checker(rail[field])):
            errors.append((rail_path + "." + field, "type", msg))
    minutes = rail.get("minutes")
    if isinstance(minutes, int) and not isinstance(minutes, bool) and minutes > 120:
        errors.append((rail_path + ".minutes", "range", "minutes must be 1-120"))
    dates = rail.get("service_dates")
    if not isinstance(dates, list) or not dates:
        errors.append((rail_path + ".service_dates", "required",
                       "expected non-empty service_dates array"))
    else:
        for i, value in enumerate(dates):
            date_path = "{}.service_dates[{}]".format(rail_path, i)
            msg = _check_iso_date(value)
            if msg:
                errors.append((date_path, "date", msg))
            elif start_day is not None and not (
                    start_day <= _iso_day(value) <= (end_day or start_day)):
                errors.append((date_path, "date", "service date outside the event dates"))
    return errors


def validate_adjacent_events(rows, host_city_slug, candidates, path=""):
    """Validate adjacent-event rows in closed mode; returns (path, rule, msg)."""
    if not isinstance(host_city_slug, str) or not host_city_slug.strip():
        return [(path, "host", "host_city_slug must be a non-empty string")]
    if not isinstance(rows, list):
        return [(path, "type", "expected array of adjacent-event rows")]
    windows = []
    for item in candidates or []:
        if isinstance(item, (list, tuple)) and len(item) == 2:
            first, last = _iso_day(item[0]), _iso_day(item[1])
            if first and last and first <= last:
                windows.append((first, last))
    errors, seen = [], {}
    for i, row in enumerate(rows):
        row_path = "{}[{}]".format(path, i)
        if not isinstance(row, dict):
            errors.append((row_path, "type", "expected object"))
            continue
        # Reuse the base contract for shared fields; `tech` is extension-only,
        # so the base validator sees a base topic and pairing is checked below.
        base = {k: v for k, v in row.items() if k not in ADJACENT_EXTENSION_KEYS}
        if base.get("relevance") == "tech":
            base["relevance"] = "ai"
        errors.extend([(row_path + ("." + p if p else ""), rule, msg)
                       for p, rule, msg in validate_calendar_conflict(base)])
        if "kind" in row and row["kind"] != "related":
            errors.append((row_path + ".kind", "kind", "kind must be 'related'"))
        if row.get("relevance") == "tech" and row.get("opportunity_kind") != "tech_hackathon":
            errors.append((row_path + ".relevance", "opportunity_kind",
                           "'tech' requires opportunity_kind 'tech_hackathon'"))
        for field, allowed in (("opportunity_kind", ADJACENT_OPPORTUNITY_KINDS),
                               ("status", ADJACENT_STATUS)):
            if field not in row:
                errors.append((row_path + "." + field, "required", "missing required field"))
                continue
            msg = _check_enum(row[field], allowed, field)
            if msg:
                errors.append((row_path + "." + field, "type", msg))
        evidence = row.get(EVIDENCE_EXTRA_KEY)
        if not isinstance(evidence, dict):
            errors.append((row_path + ".evidence", "type", "expected object"))
        else:
            errors.extend((row_path + ".evidence." + key, "unknown_key",
                           "rejected unknown key")
                          for key in evidence if key not in ("observed_facts", "inference"))
            if _check_nonempty_str(evidence.get("observed_facts"), "observed facts"):
                errors.append((row_path + ".evidence.observed_facts", "required",
                               "expected non-empty observed facts"))
            if "inference" in evidence and _check_nonempty_str(
                    evidence["inference"], "inference"):
                errors.append((row_path + ".evidence.inference", "type",
                               "expected non-empty inference"))
        start_day, end_day = _iso_day(row.get("start_date")), _iso_day(row.get("end_date"))
        tier = adjacent_tier(row.get("city_slug"), host_city_slug)
        if tier == ADJACENT_TIER_SHORT_HOP:
            if "rail" not in row:
                errors.append((row_path + ".rail", "required", "rail citation required"))
            else:
                errors.extend(_validate_adjacent_rail(
                    row["rail"], start_day, end_day, row_path + ".rail"))
        elif tier == ADJACENT_TIER_SAME_CITY and "rail" in row:
            errors.append((row_path + ".rail", "forbidden", "rail forbidden for same city"))
        last = start_day if row.get("end_date") is None else end_day
        if start_day is not None and last is not None and last >= start_day:
            if not any(start_day <= window_end and last >= window_start
                       for window_start, window_end in windows):
                errors.append((row_path + ".start_date", "outside_window",
                               "outside every candidate window"))
        city = city_resolver.normalize(row.get("city_slug"))
        title = city_resolver.normalize(row.get("event_name"))
        key = (city, title, row.get("start_date"))
        if city and title and _iso_day(key[2]) is not None:
            if key in seen:
                errors.append((row_path, "duplicate",
                               "duplicate occurrence {} {}".format(title, key[2])))
            else:
                seen[key] = i
    return errors


# v2.21 school-calendar rows: fixed registry, raw host rows, bundle arrays.
SCHOOL_CALENDAR_KINDS = ["school_holiday", "school_holiday_coverage"]
PUBLIC_CALENDAR_KINDS = ["public_holiday", "public_holiday_coverage"]
# A compensatory workday (China's 调休上班, Vietnam's and Taiwan's equivalent)
# is a weekend day the authority turns into a working day to lengthen a block.
# It is stored as its own kind so it can never be painted as a day off: it is
# deliberately absent from RENDERED_HOLIDAY_KINDS.
WORKDAY_KINDS = ["substitute_workday"]
CALENDAR_ROW_KINDS = SCHOOL_CALENDAR_KINDS + PUBLIC_CALENDAR_KINDS + WORKDAY_KINDS
PUBLIC_OBSERVANCES = ["actual", "substitute"]
# v2.43 English glosses. The calendar view prints a recorded name as
# `original · English` and, for a non-English name with no `name_en`, prints the
# original alone and marks the block `data-gloss="missing"`
# (`scripts/city_calendar.py::_spans_label`). A missing gloss is a data defect
# and must be a validation error, not a silent rendering fallback: the glossary
# belongs on the row, so the store carries its own translation with provenance.
GLOSS_KEYS = ["name_en"]
# Kinds the calendar view actually draws through `city_calendar._spans_label`:
# public, office (`municipal_holiday`) and school rows. The two `*_coverage`
# kinds are registry bookkeeping and are never rendered, so they are exempt.
RENDERED_HOLIDAY_KINDS = ("school_holiday", "public_holiday", "municipal_holiday")


def non_latin_label(value):
    """True when a recorded label carries a letter outside the Latin script.

    The test is the Unicode script, not the codepoint: accented Latin
    (`Mariä Himmelfahrt`, `Frühjahrsferien`) is readable Latin text and needs no
    gloss, while CJK, Hangul, Thai and Greek are recorded in a script the page's
    readers cannot parse. A letter with no Unicode name fails closed.
    """
    for char in str(value or ""):
        if ord(char) < 128:
            continue
        if not unicodedata.category(char).startswith("L"):
            continue
        name = unicodedata.name(char, "")
        if not name or not name.startswith("LATIN"):
            return True
    return False


# The languages whose holiday names the live pages render without a translation
# today. `require_english` makes a missing `name_en` an error for every rendered
# kind in these jurisdictions, not only for non-Latin scripts: a German
# "Neujahr" and a French "Jour de l'An" are as unreadable to an English reader
# as a Japanese 元日. The map is deliberately explicit so a new jurisdiction
# must make a decision instead of inheriting a silent exemption.
NON_ENGLISH_JURISDICTIONS = {
    "CA-QC": "fr", "CA-QC:montreal": "fr",
    "CA-QC:cssdm": "fr", "CA-QC:emsb": "fr", "CA-QC:cssmb": "fr",
    "CA-QC:csspi": "fr", "CA-QC:lbpsb": "fr",
    "DE": "de", "DE-BE": "de", "DE-BY": "de", "DE-HE": "de",
    "AT": "de", "CH": "de", "CH:geneva": "fr",
    "PT": "pt", "PT:lisbon": "pt", "NO": "no",
    "ES": "es", "ES:madrid": "es", "ES:barcelona": "es",
    "IT": "it", "IT:milano": "it", "FR": "fr", "FR:paris": "fr",
    "PL": "pl", "PL:mazowieckie": "pl", "PL:malopolska": "pl",
    "CZ": "cs", "CZ:prague": "cs",
    "RO": "ro", "RO:bucuresti": "ro", "SE": "sv", "SE:stockholm": "sv",
    "GR": "el", "GR:attica": "el", "JP": "ja", "KR": "ko", "TH": "th",
    "HK": "zh-Hant", "MY": "ms", "MY-14": "ms",
    "HU": "hu",
    # The Mexico card: Spanish-language holiday names carry English glosses.
    "MX": "es", "MX:mexico-city": "es",
    # The WAVE0-MERGE card applies the six approved holiday fragments: the
    # eight wave-0 country public layers and ten school scopes carry
    # non-English names; every row already carries its English gloss.
    "TR": "tr", "TR:istanbul": "tr",
    "NL": "nl", "NL:amsterdam": "nl",
    "QA": "ar", "QA:doha": "ar",
    "ID": "id", "ID:jakarta": "id",
    "BR": "pt", "BR:rio-de-janeiro": "pt", "BR:sao-paulo": "pt",
    "AR": "es", "AR:buenos-aires": "es",
    "CL": "es", "CL:santiago": "es",
}


def _jurisdiction_needs_english(jurisdiction_id):
    jid = str(jurisdiction_id or "")
    if jid in NON_ENGLISH_JURISDICTIONS:
        return True
    return any(jid.startswith(prefix + ":") for prefix in
               ("CA-QC", "DE", "PT", "NO", "JP", "KR", "TH", "HK", "MY", "HU"))


def _label_is_english(recorded):
    """A conservative English test for a recorded holiday name.

    The live store mixes English board names ("March Break", "Good Friday")
    with French and German names. A name is English only when no token is a
    known French/German/Portuguese/Norwegian function or holiday word; the
    fallback is to require a gloss, which is the safe direction.
    """
    tokens = re.findall(r"[A-Za-zÀ-ÿ']+", recorded.casefold())
    non_english = {
        "jour", "jours", "de", "des", "du", "la", "le", "les", "un", "une",
        "fete", "fête", "noel", "noël", "an", "l'an", "vendredi", "saint",
        "lundi", "paques", "pâques", "journee", "journée", "nationale",
        "patriotes", "action", "grace", "grâce", "travail", "temps", "fêtes",
        "fermeture", "municipale", "semaine", "relache", "relâche", "vacances",
        "scolaire", "hiver", "printemps", "automne", "neujahr", "neujahrstag",
        "karfreitag", "ostern", "ostermontag", "pfingsten", "pfingstmontag",
        "weihnacht", "weihnachtsfeiertag", "weihnachtstag", "mai", "tag", "der",
        "deutschen", "einheit", "allerheiligen", "christi", "himmelfahrt",
        "himmelfahrtstag", "fronleichnam", "frauentag", "heilige", "drei",
        "koenige", "könige", "epiphanias", "ferien", "fruehjahrsferien",
        "frühjahrsferien", "herbstferien", "osterferien", "pfingstferien",
        "sommerferien", "winterferien", "weihnachtsferien",
        "unterrichtsfreie", "unterrichtsfreier", "nach", "um", "arbeit",
        "dia", "ano", "nuevo", "feriado", "feriados", "pascoa", "páscoa",
        "nyttar", "nyttår", "jul", "påske", "paaske",
    }
    return not any(token in non_english for token in tokens)


def _label_carries_its_english(recorded):
    """True when the recorded label already prints an English half.

    The Montréal boards publish "Winter Break / Vacances d'hiver"; the left
    half is the English name, so a second `name_en` would print it twice.
    """
    if " / " not in recorded:
        return False
    left = recorded.split(" / ", 1)[0].strip()
    return bool(left) and not non_latin_label(left) and any(
        word.isascii() and word.isalpha() for word in left.split())


def holiday_gloss_errors(entry, kind, path="", require_english=False):
    """A non-English holiday name needs a plain English gloss on the row.

    One home for the rule: the registry validator, the city-store lint
    (`scripts/holiday_gloss_lint.py`) and the bundle's host rows all call it.
    The historical non-Latin rule stays the default so frozen editions keep
    validating; `require_english` adds the owner's wider rule for a live store.
    """
    if kind not in RENDERED_HOLIDAY_KINDS:
        return []
    _p = (lambda f: f) if not path else (lambda f: path + "." + f)
    gloss = entry.get("name_en")
    recorded = " ".join(str(entry.get("holiday_name") or "").split())
    needs_english = non_latin_label(recorded)
    if require_english and not needs_english:
        needs_english = (_jurisdiction_needs_english(entry.get("jurisdiction_id"))
                         and not _label_is_english(recorded)
                         and not _label_carries_its_english(recorded))
    if gloss is None:
        if non_latin_label(recorded):
            return [(_p("name_en"), "gloss",
                     "missing English gloss for a non-Latin holiday name")]
        if needs_english:
            return [(_p("name_en"), "gloss",
                     "missing English gloss for a non-English holiday name")]
        return []
    if not isinstance(gloss, str) or not gloss.strip():
        return [(_p("name_en"), "gloss", "expected a non-empty English gloss")]
    if non_latin_label(gloss):
        return [(_p("name_en"), "gloss",
                 "expected plain English, not another script")]
    if needs_english and gloss.casefold() == recorded.casefold():
        return [(_p("name_en"), "gloss",
                 "expected an English translation, not the recorded name again")]
    return []

# Fixed registry scope (plan v2.21 decision 1). Registry rows are closed to
# these IDs; a raw host row is closed to the host ID alone, so callers pass
# their own allowlist to validate_school_calendar_row.
FIXED_SCHOOL_JURISDICTIONS = [
    "US-NY:nycps", "US-CA:lausd", "CA-ON:tdsb", "CA-BC:vsb", "DE-BE", "DE-BY",
    "GB-ENG:camden", "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB-NIR", "IE"]
# The plan's scope-to-authority mapping, shared with the ranker and writer.
SCOPE_PUBLIC_AUTHORITIES = {
    "US-NY:nycps": ("US",), "US-CA:lausd": ("US",), "US-WA:sps": ("US", "US-WA"),
    "US-CA:sfusd": ("US", "US-CA"), "CA-ON:tdsb": ("CA", "CA-ON"),
    # The San Diego card gives the San Diego Unified School District its own
    # school authority (`US-CA:sdusd`). California's public layer `US-CA` and the
    # SFUSD board scope already exist; SDUSD is a second, separate district
    # calendar and is never a statewide or SFUSD school claim.
    "US-CA:sdusd": ("US", "US-CA"),
    "CA-BC:vsb": ("CA", "CA-BC"), "GB-ENG:camden": ("GB:eng-wls",),
    "GB-WLS:cardiff": ("GB:eng-wls",), "GB-SCT:edinburgh": ("GB-SCT",),
    "GB-NIR": ("GB-NIR",), "DE-BE": ("DE-BE",), "DE-BY": ("DE-BY",),
    "DE-HE": ("DE-HE",), "IE": ("IE",), "AT:vienna": ("AT",),
    "PL:mazowieckie": ("PL",), "PL:malopolska": ("PL",),
    "CZ:prague": ("CZ",), "JP:tokyo": ("JP",),
    "JP:osaka": ("JP",), "JP:kyoto": ("JP",), "KR:seoul": ("KR",),
    # The HOL-KR / Busan fragment (t_7922f63e) gives Busan schools their own
    # named authority beside the untouched KR national public scope, following
    # the KR:seoul school-only pattern.
    "KR:busan": ("KR",),
    # HOL-LV / Riga fragment (t_8e9fbd42): Riga schools follow the national
    # Latvian school-year calendar republished by Rīgas domes IKSD; the LV
    # public parent is a separate national public authority.
    "LV:riga": ("LV",),
    # The HOL-JP Nagoya fragment (t_a31c3bff) gives Nagoya City schools their
    # own named authority beside the untouched JP national public scope.
    "JP:nagoya": ("JP",),
    "TH:bangkok": ("TH",),
    "HK": ("HK",), "ES:madrid": ("ES",), "ES:barcelona": ("ES",),
    "IT:milano": ("IT",), "IT:roma": ("IT",), "GR:attica": ("GR",),
    "RO:bucuresti": ("RO",),
    "SE:stockholm": ("SE",), "CH:geneva": ("CH", "CH:geneva"),
    # The Singapore card claims the host authority: SG is both the school
    # authority (MOE's national school calendar) and the public authority
    # (MOM's gazetted holiday list), so it joins both unions at once.
    "SG": ("SG",),
    # The Hungary card claims the same dual role for HU: the statute
    # (2012. évi I. törvény 102. §) is the national public-holiday list and the
    # 2026/27 OGYM tanév rendje is the national school calendar.
    "HU": ("HU",),
    # The Massachusetts card gives the planned Boston page its state public
    # layer (MGL c.4 §7) and its school authority (Boston Public Schools). The
    # federal US layer stays the national public authority; BPS draws both.
    "US-MA:bps": ("US", "US-MA"),
    # The Florida card gives the planned Miami page its state public layer
    # (F.S. 683.01 legal holidays) and its school authority (Miami-Dade County
    # Public Schools). The federal US layer stays the national public authority.
    "US-FL:mdcps": ("US", "US-FL"),
    # The Texas card gives the planned Austin page its state public layer
    # (Texas Government Code ch. 662: the s.662.003 national and state holiday
    # lists, the s.662.003(c) optional holidays and s.662.013 Cesar Chavez Day)
    # and its school authority (Austin ISD). The federal US layer stays the
    # national public authority; AISD draws both.
    "US-TX:austinisd": ("US", "US-TX"),
    # The Colorado card gives the planned Denver page its state public layer
    # (C.R.S. 24-11-101: the legal-holiday list the Department of Personnel &
    # Administration and the Office of the State Court Administrator observe)
    # and its school authority (Denver Public Schools). The federal US layer
    # stays the national public authority; DPS draws both.
    "US-CO:dps": ("US", "US-CO"),
    # The Illinois card gives the planned Chicago page its state public layer
    # (the State Holiday Calendar memorandum of 18 November 2025 and the
    # 'State Holidays' table on cms.illinois.gov) and its school authority
    # (Chicago Public Schools' family calendars for 2026-27 and 2027-28). The
    # federal US layer stays the national public authority; CPS draws both.
    "US-IL:cps": ("US", "US-IL"),
    # The Australia card gives the planned Sydney and Melbourne pages their
    # national public layer (the eight-state common core the Fair Work
    # Ombudsman prints) plus their state layers: NSW's Public Holidays Act 2010
    # table and Victoria's Business Victoria 2027 table. The two school
    # authorities are separate because Australia has no national school
    # calendar: each state department publishes its own term dates.
    "AU-NSW:doe": ("AU", "AU-NSW"),
    "AU-VIC:dte": ("AU", "AU-VIC"),
    # The Brisbane/Queensland holiday layer card gives the planned Brisbane
    # page its state public layer (`AU-QLD`: the Queensland Government public
    # holidays table under the Holidays Act 1983, with the Brisbane-area RNA
    # Show Day and the weekend substitute rules) and its school authority
    # (`AU-QLD:brisbane`: the Queensland Department of Education's published
    # statewide 2027-2029 term dates; Queensland has one state school calendar
    # and no separate Brisbane board). The national `AU` layer stays the
    # common-date national public authority; Brisbane draws the state lanes.
    "AU-QLD:brisbane": ("AU", "AU-QLD"),
    # The Vietnam card gives the planned Ho Chi Minh City and Hanoi layers their
    # national public authority (the Labour Code list with the 2027 notice) and
    # two separate school authorities: each municipal People's Committee frames
    # its own school year and each Department of Education and Training dates the
    # Tết break, so neither is a national school calendar.
    "VN:hcmc": ("VN",),
    "VN:hanoi": ("VN",),
    # The Taiwan card gives the planned Taipei page its national public
    # authority (`TW`: the 行政院/DGPA 116年 calendar) and one municipal school
    # authority (`TW:taipei`: the Taipei City Government Education Department's
    # 行事簡曆, since Taiwan sets the school year per city/county).
    "TW:taipei": ("TW",),
    # The China card gives the planned Shanghai page its national public
    # authority (`CN`: the State Council's annual arrangement 国办发明电) and one
    # municipal school authority (`CN:shanghai`: the Shanghai Municipal
    # Education Commission's 校历, issued per school year by 沪教委基).
    "CN:shanghai": ("CN",),
    # The Shenzhen school-layer card (t_e44bbe33) gives the planned Shenzhen
    # page its own municipal school authority: 深圳市教育局 prints the
    # 《深圳市2026-2027学年普通中小学校校历》 per school year, a city calendar
    # beside the Shanghai one. China still publishes no single national school
    # calendar in this registry, so CN keeps the public layer and the five
    # 调休 working days; CN:shenzhen is a school scope only.
    "CN:shenzhen": ("CN",),
    # The CN:beijing merge card (t_75c482bd) gives the planned Beijing page
    # its own municipal school authority: 北京市教育委员会 prints the 校历
    # per school year (京教办〔2026〕4号, signed 2026-04-02, published
    # 2026-04-17), a city calendar beside the Shanghai and Shenzhen ones.
    # China still publishes no single national school calendar in this
    # registry, so CN keeps the public layer and the five 调休 working days;
    # CN:beijing is a school scope only.
    "CN:beijing": ("CN",),
    # The BE/BE:brussels merge card (t_58762a71) gives planned Brussels
    # schools their French-speaking Community school authority (BE:brussels);
    # BE is the Royal Observatory national public layer. The Flemish Brussels
    # calendar is a declared gap, not merged.
    "BE:brussels": ("BE",),
    # The France card gives the planned Paris page its national public
    # authority (`FR`: the service-public.fr "Jours fériés" list, the national
    # public-holiday calendar) and one school authority (`FR:paris`: the
    # Académie de Paris / Rectorat de Paris 2026-2027 Zone C school calendar,
    # issued per school year).
    "FR:paris": ("FR",),
    # The UAE holiday layer card gives the planned Dubai page its national
    # public layer (`AE`: the u.ae public-holidays list under Cabinet
    # Resolution No. 27 of 2024, moon-sighting footnotes included) and one
    # school authority (`AE:dubai`: the KHDA academic calendar for Dubai's
    # private schools, the September-start English Language grid). The MoE
    # federal calendar for public and Ministry-curriculum schools is a
    # separate system and is not merged into this scope.
    "AE:dubai": ("AE",),
    # The NZ holiday layer card gives the planned Auckland page its national
    # public layer (`NZ`: the Employment New Zealand public-holidays and
    # anniversary dates list with the Mondayisation/weekend observed-day
    # rules and the Auckland regional anniversary day) and one school
    # authority (`NZ:auckland`: the Ministry of Education's national
    # school-term framework, which Auckland state, state-integrated and kura
    # schools follow with per-school flexibility inside the printed Term 1
    # start range; there is no separate Auckland regional school-calendar
    # authority).
    "NZ:auckland": ("NZ",),
    # The Mexico holiday layer card gives the planned Mexico City page its
    # national public layer (`MX`: the Ley Federal del Trabajo art. 74 closed
    # list of mandatory rest days, with the INE electoral jornada determining
    # fracción IX) and one school authority (`MX:mexico-city`: the SEP national
    # basic-education calendar — ACUERDO número 07/07/26, DOF 15 July 2026 —
    # which the Ley General de Educación makes an exclusive SEP competence
    # applicable in all of the Republic; Mexico City public preescolar, primaria
    # and secundaria schools follow it and there is no separate city calendar).
    "MX:mexico-city": ("MX",),
    # The Abu Dhabi holiday layer card gives the planned Abu Dhabi page its
    # school authority (`AE:abu-dhabi`: the ADEK-approved school calendar frame
    # for Abu Dhabi private and charter schools - ADEK publishes no single
    # emirate calendar, so the dated spans are the MoE approved national
    # academic calendar 2026-2028 (announced 23 February 2026) that ADEK
    # approves each school calendar against. The national public layer `AE`
    # is already in the union; only the school ID is new.
    "AE:abu-dhabi": ("AE",),
    # The Atlanta/Georgia holiday layer card gives the planned Atlanta page its
    # state public layer (`US-GA`: the State of Georgia Holiday Schedule with
    # the Governor's annual memo - the Georgia Capitol and state office
    # buildings close) and its school authority (`US-GA:atlanta`: Atlanta
    # Public Schools' board-approved student calendars; Georgia has no
    # statewide school calendar - under SBOE Rule 160-5-1 each local board of
    # education establishes and approves its own school day and school year).
    # The federal US layer stays the national public authority; APS draws both.
    "US-GA:atlanta": ("US", "US-GA"),
    # The BLRH1 India/Bengaluru holiday layer card gives the planned Bengaluru
    # page the national public layer (`IN`: the DoPT O.M. No. 12/2/2023-JCA
    # dated 16 July 2026, Annexure-I - the seventeen gazetted 2027 holidays for
    # Central Government administrative offices, with the para 2
    # fourteen-compulsory-plus-three-chosen rule outside Delhi, the para 3.2
    # no-substitute rule and the para 5.1/5.2 moon-sighting exceptions) and one
    # school authority (`IN-KA:bengaluru`: the Karnataka Department of School
    # Education & Literacy's state academic calendar 2026-27 - Karnataka has one
    # state school calendar for government, aided and unaided state-curriculum
    # primary and high schools and no separate Bengaluru school board, so the
    # scope names the state calendar as it applies in Bengaluru, the
    # `AU-QLD:brisbane` pattern). The host tab draws IN public beside the school
    # lane; this card claims no Karnataka state public layer.
    "IN-KA:bengaluru": ("IN",),
    # The WAVE0-MERGE card applies the six approved holiday fragments. Each
    # city school scope names its country public layer as its tuple value (the
    # LATAM/EU-card pattern): the country id enters PUBLIC_JURISDICTIONS via
    # the value, the school scope enters SCHOOL_JURISDICTIONS via the key.
    # US is already a public authority, so US:DC:dcps grows only the school
    # union; CH and CH:geneva already exist and are not repeated here.
    "TR:istanbul": ("TR",),
    "NL:amsterdam": ("NL",),
    "US:DC:dcps": ("US",),
    "QA:doha": ("QA",),
    "ID:jakarta": ("ID",),
    "BR:rio-de-janeiro": ("BR",),
    "BR:sao-paulo": ("BR",),
    "AR:buenos-aires": ("AR",),
    "CL:santiago": ("CL",),
    "PH:ncr": ("PH",),
    # The WAVE1-MERGE card applies the eight approved holiday fragments
    # (HOL-US-OR t_a2ebce38, HOL-LT t_b4beea8c, HOL-US-TX-DFW t_4229fd12,
    # HOL-EE t_b1ee2234, HOL-CH-ZURICH t_1a848324, HOL-US-NC t_41d07635,
    # HOL-CA-AB t_18707813, HOL-DK t_6b4e38df). Each school scope enters
    # SCHOOL_JURISDICTIONS via the key. US-OR:portland, US-NC:raleigh-durham,
    # US-TX:dfw and CH:zurich name their already-public parent(s) as the tuple
    # value (the austinisd pattern - US, US-TX and CH exist and are not added);
    # the registry carries no US-OR or US-NC state layer and none is added here.
    # LT:vilnius, EE:tallinn and DK:copenhagen are school-only countries with no
    # public layer at the access date: the empty tuple adds no public parent and
    # no sibling is re-graded. CA-AB:edmonton follows the CA-ON:tdsb /
    # CA-BC:vsb pattern; CA-AB enters PUBLIC_JURISDICTIONS through that tuple
    # value and carries the public_regional role beside CA-BC / CA-ON / CA-QC.
    # There is no ONTARIO_JURISDICTIONS-style dual role for CA-AB: the province
    # prints a holiday table, not a province-wide school calendar, and this card
    # adds no province school layer. CA is already in the union.
    "US-OR:portland": ("US",),
    "US-TX:dfw": ("US", "US-TX"),
    "CH:zurich": ("CH",),
    "US-NC:raleigh-durham": ("US",),
    "CA-AB:edmonton": ("CA", "CA-AB"),
    "LT:vilnius": (),
    "EE:tallinn": (),
    "DK:copenhagen": (),
    # HOL-HR / Zagreb merge card (t_56a6cbd3): Zagreb's school breaks are set
    # nationally by MZOM Odluka NN 58/2026-724 for the državna pedagogijska
    # godina, not by a Zagreb City Ordinance; HR is the national public layer.
    "HR:zagreb": ("HR",),
    # The HOL-SA / Riyadh merge card adds SA (public_national, SPA Civil Service
    # Leave Regulation Art. 4 / Art. 7 + HRSD Labor Law Implementing Regulations
    # Art. 24 / Art. 39) beside SA:riyadh (school, MOE 1448/1449 academic
    # calendar and ICS as applied in Riyadh). SA:riyadh joins
    # SCHOOL_JURISDICTIONS through this key and SA joins PUBLIC_JURISDICTIONS
    # through its tuple value; no sibling scope is re-graded.
    "SA:riyadh": ("SA",),
}
# Only these canonical bundle slugs may select a curated host authority.
CITY_SCHOOL_HOSTS = {
    "seattle-wa-us": "US-WA:sps", "san-francisco-ca-us": "US-CA:sfusd",
    "san-francisco": "US-CA:sfusd", "los-angeles-ca-us": "US-CA:lausd",
    "boston-ma-us": "US-MA:bps", "miami-fl-us": "US-FL:mdcps",
    "toronto-ca": "CA-ON:tdsb", "london-gb": "GB-ENG:camden",
    "montreal": "CA-QC:cssdm",
    "frankfurt-de": "DE-HE", "vienna-at": "AT:vienna",
    "warsaw-pl": "PL:mazowieckie", "prague-cz": "CZ:prague",
    "tokyo-jp": "JP:tokyo", "bangkok-th": "TH:bangkok",
    "seoul-kr": "KR:seoul", "hong-kong-hk": "HK", "osaka-jp": "JP:osaka",
    "madrid-es": "ES:madrid", "barcelona-es": "ES:barcelona",
    "milan-it": "IT:milano", "rome-it": "IT:roma", "athens-gr": "GR:attica",
    "bucharest-ro": "RO:bucuresti", "stockholm-se": "SE:stockholm",
    "geneva-ch": "CH:geneva", "berlin-de": "DE-BE",
    "budapest-hu": "HU",
    "sydney-au": "AU-NSW:doe", "melbourne-au": "AU-VIC:dte",
    "ho-chi-minh-city-vn": "VN:hcmc", "hanoi-vn": "VN:hanoi",
    "taipei-tw": "TW:taipei",
    "shanghai-cn": "CN:shanghai",
    # The Shenzhen school-layer card (t_e44bbe33) gives the planned Shenzhen
    # page its school authority: 深圳市教育局's 普通中小学校校历. Not a
    # China-wide school claim; the CN national public layer is drawn beside it.
    "shenzhen-cn": "CN:shenzhen",
    # The CN:beijing merge card (t_75c482bd) gives the planned Beijing page
    # its school authority: 北京市教育委员会's compulsory-education stage
    # 校历. Not a China-wide school claim; the CN national public layer is
    # drawn beside it.
    "beijing-cn": "CN:beijing",
    "denver-co-us": "US-CO:dps",
    # The San Diego card gives the San Diego Unified School District its own
    # school authority. California's public layer US-CA and SFUSD's board scope
    # stay comparison lanes; SDUSD is a separate district calendar.
    "san-diego-ca-us": "US-CA:sdusd",
    # The France card gives the planned Paris page its school authority: the
    # Académie de Paris / Rectorat de Paris 2026-2027 Zone C calendar, the
    # Paris school year's own dated table. Not a France-wide school claim.
    "paris-fr": "FR:paris",
    # The BLRH1 India/Bengaluru card gives the planned Bengaluru page its school
    # authority: the Karnataka DOSCEL state academic calendar 2026-27 as it
    # applies in Bengaluru state-curriculum schools. Karnataka has one state
    # school calendar and no separate Bengaluru board (the AU-QLD:brisbane
    # pattern). The national public layer `IN` is claimed beside it.
    "bengaluru-in": "IN-KA:bengaluru",
}
# The Canada card claims the five Montreal boards. They are school authorities
# the Montreal store draws but the 51-ID registry union did not carry, so they
# join the school union the same way the US card added its public authorities.
EXTRA_SCHOOL_JURISDICTIONS = ("CA-QC:cssdm", "CA-QC:emsb", "CA-QC:cssmb",
                              "CA-QC:csspi", "CA-QC:lbpsb")
# The Hamburg school-year card adds the Behörde für Schule und Berufsbildung's
# Land school authority as its own scope: Hamburg is a Land, publishes its own
# Ferienordnung and prints a break set (Halbjahrespause, Frühjahrsferien,
# Himmelfahrt/Pfingsten) that no other German scope shares, so it cannot borrow
# DE-BE/DE-BY/DE-HE and is not a Germany-wide school claim.
HAMBURG_JURISDICTIONS = ("DE:hamburg",)
# The Berlin school-layer card (t_12e62e7a) gives the berlin-de host city its
# own named school authority: the Senatsverwaltung für Bildung, Jugend und
# Familie (SenBJF) publishes the Ferienordnung für das Land Berlin 2024/25-2030,
# a dated table beside the DE-BE Land lane. DE:berlin is a school scope only;
# the DE layer owns the public holidays, so no public row is duplicated here.
BERLIN_JURISDICTIONS = ("DE:berlin",)
# The Shenzhen school-layer card (t_e44bbe33) gives the planned Shenzhen page
# its own named school authority: 深圳市教育局's 普通中小学校校历, issued per
# school year (the 2026-2027学年 edition, 2026年5月15日). CN:shenzhen is a
# school scope only; the CN national public layer keeps the statutory holidays
# and the five 调休 working days, so no public row is duplicated here. The
# scope joins SCHOOL_JURISDICTIONS through SCOPE_PUBLIC_AUTHORITIES like
# CN:shanghai.
SHENZHEN_JURISDICTIONS = ("CN:shenzhen",)
# The CN:beijing merge card (t_75c482bd) gives the planned Beijing page its
# own named school authority: 北京市教育委员会's compulsory-education stage
# 校历 (京教办〔2026〕4号, 2026-04-02, published 2026-04-17). CN:beijing is a
# school scope only; the CN national public layer keeps the statutory holidays
# and the five 调休 working days, so no public row is duplicated here. The
# scope joins SCHOOL_JURISDICTIONS through SCOPE_PUBLIC_AUTHORITIES like
# CN:shanghai.
BEIJING_JURISDICTIONS = ("CN:beijing",)
# The BE/BE:brussels merge card (t_58762a71) adds BE and BE:brussels.
BELGIUM_JURISDICTIONS = ("BE", "BE:brussels")
# The HOL-HR / Zagreb merge card (t_56a6cbd3) adds HR (public_national, Zakon
# o blagdanima NN 110/2019-2212 + NN 72/2025-936 and MVEP 2027 dated table)
# beside HR:zagreb (school, MZOM Odluka NN 58/2026-724 for 2026./2027., with
# documented Zagreb school-level boundary variation). HR:zagreb joins
# SCHOOL_JURISDICTIONS through SCOPE_PUBLIC_AUTHORITIES and HR joins
# PUBLIC_JURISDICTIONS through its tuple value; no sibling scope is re-graded.
CROATIA_JURISDICTIONS = ("HR", "HR:zagreb")
# The HOL-SA / Riyadh merge card adds SA (public_national) and SA:riyadh
# (school, MOE 1448/1449 calendar as applied in Riyadh). The grown union grows
# from 144 to 146 IDs, frozen as V287_CALENDAR_SCOPE_IDS.
SAUDI_ARABIA_JURISDICTIONS = ("SA", "SA:riyadh")
# The HOL-KR / Busan fragment adds the KR:busan school scope beside the
# untouched KR and KR:seoul scopes (139-ID union).
BUSAN_JURISDICTIONS = ("KR:busan",)
# The Ontario school-year card gives the province its own school layer: the
# Ministry of Education's school-year calendars are a province-wide claim and
# not the TDSB board's calendar (CA-ON:tdsb), so CA-ON joins the school union
# while keeping its public_regional role (the ESA 2000 public-holiday list).
# Because CA-ON was already in the union as a public authority, the expanded
# ID set does not grow and no new frozen snapshot is needed.
ONTARIO_JURISDICTIONS = ("CA-ON",)
SCHOOL_JURISDICTIONS = FIXED_SCHOOL_JURISDICTIONS + [
    s for s in SCOPE_PUBLIC_AUTHORITIES if s not in FIXED_SCHOOL_JURISDICTIONS] \
    + list(EXTRA_SCHOOL_JURISDICTIONS) + list(HAMBURG_JURISDICTIONS) \
    + list(ONTARIO_JURISDICTIONS) + list(BERLIN_JURISDICTIONS)
# Store-only US authorities the US rebuild claims: New York State employees and
# New York City employees. They are public authorities, not school hosts, so the
# US card adds them to the public union directly instead of inventing a host
# mapping in SCOPE_PUBLIC_AUTHORITIES.
EXTRA_PUBLIC_JURISDICTIONS = ("US-NY", "US-NY:nyc")
# The Canada card claims the Quebec public layer and the Montreal municipal
# closure lane as separate public authorities; neither is a school host.
CANADA_PUBLIC_JURISDICTIONS = ("CA-QC", "CA-QC:montreal")
# The Germany card claims the national common-core layer as its own authority.
# It is not a school host: the three Laender school scopes stay DE-BE/DE-BY/DE-HE.
GERMANY_PUBLIC_JURISDICTIONS = ("DE",)
# The HOL-EE national public layer card (t_7b85b541) claims Estonia's national
# public authority: the Pühade ja tähtpäevade seadus (PTS) fixes the twelve rest
# days (one rahvuspüha + eleven riigipühad and puhkepäevad). EE is a two-letter
# country ID, so it carries the public_national role beside the EE:tallinn school
# scope (the DE public-national pattern); no EE:tallinn row is re-graded and no
# city scope is invented.
ESTONIA_PUBLIC_JURISDICTIONS = ("EE",)
# The HOL-LT national public layer card (t_ee590343) claims Lithuania's national
# public authority: the Darbo kodeksas 123 straipsnis 'Švenčių dienos' fixes the
# sixteen rest days (fourteen printed items; Velykų and Kalėdos are two-day
# items). LT is a two-letter country ID, so it carries the public_national role
# beside the LT:vilnius school scope (the EE and DE public-national patterns);
# no LT:vilnius row is re-graded and no city scope is invented.
LITHUANIA_PUBLIC_JURISDICTIONS = ("LT",)
# The HOL-DK national public layer card (t_7f77b836) claims Denmark's national
# public authority: lukkeloven (lov om detailsalg fra butikker m.v.) § 2 a, as
# added by lov nr. 1754 af 29. december 2025 (in force 1 January 2027), is the
# only law that names the ten Danish helligdage; borger.dk's 'Lønmodtager og
# ferie' page prints the same list for employees and fixes Nytårsdag at
# 'den 1. januar'. DK is a two-letter country ID, so it carries the
# public_national role beside the DK:copenhagen school scope (the EE and LT
# public-national patterns); no DK:copenhagen row is re-graded and no city
# scope is invented.
DENMARK_PUBLIC_JURISDICTIONS = ("DK",)
# The HOL-LV / Riga merge card (t_f6514f34) adds the LV national public
# authority (likumi.lv id 72608 § 1) beside the LV:riga school scope, which
# enters SCHOOL_JURISDICTIONS through SCOPE_PUBLIC_AUTHORITIES above.
LATVIA_PUBLIC_JURISDICTIONS = ("LV",)
LATVIA_JURISDICTIONS = ("LV", "LV:riga")
PUBLIC_JURISDICTIONS = sorted(
    {p for v in SCOPE_PUBLIC_AUTHORITIES.values() for p in v}
    | set(EXTRA_PUBLIC_JURISDICTIONS) | set(CANADA_PUBLIC_JURISDICTIONS)
    | set(GERMANY_PUBLIC_JURISDICTIONS) | set(ESTONIA_PUBLIC_JURISDICTIONS)
    | set(LITHUANIA_PUBLIC_JURISDICTIONS) | set(DENMARK_PUBLIC_JURISDICTIONS)
    | set(LATVIA_PUBLIC_JURISDICTIONS))
CALENDAR_SCOPE_IDS = sorted(set(SCHOOL_JURISDICTIONS) | set(PUBLIC_JURISDICTIONS))
# Frozen expanded unions of earlier releases. Adding an authority extends
# CALENDAR_SCOPE_IDS only; every published pin keeps validating against the
# snapshot it declared, so append a new frozen set here (never edit or drop
# an existing one) whenever the union grows.
V222_CALENDAR_SCOPE_IDS = frozenset([
    "AT", "AT:vienna", "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb",
    "CZ", "CZ:prague", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR",
    "GB-SCT", "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "JP",
    "JP:tokyo", "PL", "PL:mazowieckie", "TH", "TH:bangkok", "US", "US-CA",
    "US-CA:lausd", "US-CA:sfusd", "US-NY:nycps", "US-WA", "US-WA:sps"])
# v2.33 froze the 34-ID union of v2.26-v2.32 before HK and JP:osaka joined, so
# the pin Seoul published against that union keeps reading.
V233_CALENDAR_SCOPE_IDS = frozenset([
    "AT", "AT:vienna", "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb",
    "CZ", "CZ:prague", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR",
    "GB-SCT", "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "IE", "JP",
    "JP:tokyo", "KR", "KR:seoul", "PL", "PL:mazowieckie", "TH", "TH:bangkok",
    "US", "US-CA", "US-CA:lausd", "US-CA:sfusd", "US-NY:nycps", "US-WA",
    "US-WA:sps"])
# v2.36 froze the 36-ID union of v2.33-v2.35 (the edition the Asia stores pin)
# before the thirteen Europe authorities joined, so pins published against that
# union keep reading.
V236_CALENDAR_SCOPE_IDS = frozenset([
    "AT", "AT:vienna", "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb",
    "CZ", "CZ:prague", "DE-BE", "DE-BY", "DE-HE", "GB-ENG:camden", "GB-NIR",
    "GB-SCT", "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "HK", "IE",
    "JP", "JP:osaka", "JP:tokyo", "KR", "KR:seoul", "PL", "PL:mazowieckie",
    "TH", "TH:bangkok", "US", "US-CA", "US-CA:lausd", "US-CA:sfusd",
    "US-NY:nycps", "US-WA", "US-WA:sps"])
# v2.45 freezes the 49-ID union of v2.36-v2.44 *before* the holiday rebuild adds
# any authority, so every pin published against today's union keeps reading.
V244_CALENDAR_SCOPE_IDS = frozenset([
    "AT", "AT:vienna", "CA", "CA-BC", "CA-BC:vsb", "CA-ON", "CA-ON:tdsb",
    "CH", "CH:geneva", "CZ", "CZ:prague", "DE-BE", "DE-BY", "DE-HE",
    "ES", "ES:barcelona", "ES:madrid", "GB-ENG:camden", "GB-NIR", "GB-SCT",
    "GB-SCT:edinburgh", "GB-WLS:cardiff", "GB:eng-wls", "GR", "GR:attica",
    "HK", "IE", "IT", "IT:milano", "JP", "JP:osaka", "JP:tokyo", "KR",
    "KR:seoul", "PL", "PL:mazowieckie", "RO", "RO:bucuresti", "SE",
    "SE:stockholm", "TH", "TH:bangkok", "US", "US-CA", "US-CA:lausd",
    "US-CA:sfusd", "US-NY:nycps", "US-WA", "US-WA:sps"])
# The US card claims the two New York employee authorities that the 49-ID pin did
# not carry (US-NY, US-NY:nyc). The grown 51-ID union is frozen here so later
# releases can pin against it and every older pin keeps reading its own set.
V247_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V244_CALENDAR_SCOPE_IDS) | set(EXTRA_PUBLIC_JURISDICTIONS)))
# The Canada card adds CA-QC, its Montreal municipal lane and the five Montreal
# boards. The grown 58-ID union is frozen here so later releases can pin against
# it and every older pin keeps reading its own set.
V248_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V247_CALENDAR_SCOPE_IDS) | set(CANADA_PUBLIC_JURISDICTIONS)
           | set(EXTRA_SCHOOL_JURISDICTIONS)))
# The Germany card adds the national common-core public authority `DE`. The grown
# 59-ID union is frozen here so later releases can pin against it and every older
# pin keeps reading its own set.
V249_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V248_CALENDAR_SCOPE_IDS) | set(GERMANY_PUBLIC_JURISDICTIONS)))
# The Japan card claims the Kyoto school authority `JP:kyoto`, which the Kyoto
# store already draws for both the city and the prefecture boards. The grown
# 60-ID union is frozen here so later releases can pin against it and every older
# pin keeps reading its own set.
JAPAN_SCHOOL_JURISDICTIONS = ("JP:kyoto",)
V250_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V249_CALENDAR_SCOPE_IDS) | set(JAPAN_SCHOOL_JURISDICTIONS)))
# The Singapore card promotes the host authority `SG` into both the school and
# public unions. The grown 61-ID union is frozen here so later releases can pin
# against it and every older pin keeps reading its own set.
SINGAPORE_JURISDICTIONS = ("SG",)
V251_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V250_CALENDAR_SCOPE_IDS) | set(SINGAPORE_JURISDICTIONS)))
# The Hungary card promotes the host authority `HU` into both the school and
# public unions (the statute's closed holiday list and the OGYM tanév rendje).
# The grown 62-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
HUNGARY_JURISDICTIONS = ("HU",)
V252_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V251_CALENDAR_SCOPE_IDS) | set(HUNGARY_JURISDICTIONS)))
# The Rome school-layer card adds the Lazio school authority `IT:roma` (Rome has
# its own regional calendar, so it cannot borrow Lombardy's ID). The grown
# 63-ID union is frozen here so later releases can pin against it and every
# older pin keeps reading its own set.
ITALY_SCHOOL_JURISDICTIONS = ("IT:roma",)
V253_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V252_CALENDAR_SCOPE_IDS) | set(ITALY_SCHOOL_JURISDICTIONS)))
# The Massachusetts card adds the state public authority `US-MA` and the Boston
# school authority `US-MA:bps`. The grown 65-ID union is frozen here so later
# releases can pin against it and every older pin keeps reading its own set.
MASSACHUSETTS_JURISDICTIONS = ("US-MA", "US-MA:bps")
V254_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V253_CALENDAR_SCOPE_IDS) | set(MASSACHUSETTS_JURISDICTIONS)))
# The Florida card adds the state public authority `US-FL` and the Miami-Dade
# school authority `US-FL:mdcps`. The grown 67-ID union is frozen here so later
# releases can pin against it and every older pin keeps reading its own set.
FLORIDA_JURISDICTIONS = ("US-FL", "US-FL:mdcps")
V255_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V254_CALENDAR_SCOPE_IDS) | set(FLORIDA_JURISDICTIONS)))
# The Australia card adds the national common core `AU`, the two state public
# authorities `AU-NSW`/`AU-VIC` and the two state school authorities
# `AU-NSW:doe`/`AU-VIC:dte` (Australia publishes no national school calendar).
# The grown 72-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
AUSTRALIA_JURISDICTIONS = ("AU", "AU-NSW", "AU-VIC", "AU-NSW:doe", "AU-VIC:dte")
V256_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V255_CALENDAR_SCOPE_IDS) | set(AUSTRALIA_JURISDICTIONS)))
# The Vietnam card adds the national public authority `VN` and the two municipal
# school authorities `VN:hcmc` and `VN:hanoi` (each city frames its own school
# year and dates its own Tết break, so neither is a national school calendar).
# The grown 75-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
VIETNAM_JURISDICTIONS = ("VN", "VN:hcmc", "VN:hanoi")
V257_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V256_CALENDAR_SCOPE_IDS) | set(VIETNAM_JURISDICTIONS)))
# The Taiwan card adds the national public authority `TW` and the Taipei City
# school authority `TW:taipei` (Taiwan's school year is set by each municipal
# education department, so Taipei is a school scope, not a national calendar).
# The grown 77-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
TAIWAN_JURISDICTIONS = ("TW", "TW:taipei")
V258_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V257_CALENDAR_SCOPE_IDS) | set(TAIWAN_JURISDICTIONS)))
# The China card adds the national public authority `CN` (the State Council's
# annual 节假日安排) and the Shanghai municipal school authority `CN:shanghai`
# (the Shanghai Municipal Education Commission's 校历; China has no single
# national school calendar in this registry, so Shanghai is its own scope).
# The grown 79-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
CHINA_JURISDICTIONS = ("CN", "CN:shanghai")
V259_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V258_CALENDAR_SCOPE_IDS) | set(CHINA_JURISDICTIONS)))
# The Poland card adds the national public authority `PL` (already in the union
# for Mazowieckie) and the Małopolskie school authority `PL:malopolska`. The
# grown 80-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set.
POLAND_JURISDICTIONS = ("PL:malopolska",)
V260_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V259_CALENDAR_SCOPE_IDS) | set(POLAND_JURISDICTIONS)))
# The Hamburg school-year card adds the Land school authority `DE:hamburg` (the
# Behörde für Schule und Berufsbildung's own Ferienordnung). The grown 81-ID
# union is frozen here so later releases can pin against it and every older pin
# keeps reading its own set.
V261_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V260_CALENDAR_SCOPE_IDS) | set(HAMBURG_JURISDICTIONS)))
# The Texas card adds the state public authority `US-TX` (Texas Government Code
# ch. 662) and the Austin ISD school authority `US-TX:austinisd`. The grown
# 83-ID union is frozen here so later releases can pin against it and every
# older pin keeps reading its own set.
TEXAS_JURISDICTIONS = ("US-TX", "US-TX:austinisd")
V262_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V261_CALENDAR_SCOPE_IDS) | set(TEXAS_JURISDICTIONS)))
# The Colorado card adds the state public authority `US-CO` (C.R.S. 24-11-101,
# read with the DHR and OSCA holiday schedules) and the Denver Public Schools
# school authority `US-CO:dps`. The grown 85-ID union is frozen here so later
# releases can pin against it and every older pin keeps reading its own set.
COLORADO_JURISDICTIONS = ("US-CO", "US-CO:dps")
V263_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V262_CALENDAR_SCOPE_IDS) | set(COLORADO_JURISDICTIONS)))
# The San Diego card adds the San Diego Unified School District school authority
# `US-CA:sdusd`. California's public layer `US-CA` and SFUSD's board scope were
# already in the union, so only the district ID is new; the grown 86-ID union is
# frozen here so later releases can pin against it and every older pin keeps
# reading its own set.
SAN_DIEGO_JURISDICTIONS = ("US-CA:sdusd",)
V264_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V263_CALENDAR_SCOPE_IDS) | set(SAN_DIEGO_JURISDICTIONS)))
# The France card adds `FR` (service-public.gouv.fr national public authority)
# and `FR:paris` (Académie de Paris school authority). The grown 88-ID union is
# frozen here so later releases can pin against it and every older pin keeps
# reading its own set; V264 above remains the pre-France 86-ID snapshot.
FRANCE_JURISDICTIONS = ("FR", "FR:paris")
V265_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V264_CALENDAR_SCOPE_IDS) | set(FRANCE_JURISDICTIONS)))
# The Illinois card adds the state public authority `US-IL` (the State Holiday
# Calendar memorandum of 18 November 2025 and the 'State Holidays' table,
# cms.illinois.gov) and the Chicago Public Schools school authority
# `US-IL:cps` (the district's 2026-27 and 2027-28 family calendars). The grown
# 90-ID union is frozen here so later releases can pin against it and every
# older pin keeps reading its own set; V265 above remains the pre-Illinois
# 88-ID snapshot.
ILLINOIS_JURISDICTIONS = ("US-IL", "US-IL:cps")
V266_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V265_CALENDAR_SCOPE_IDS) | set(ILLINOIS_JURISDICTIONS)))
# The UAE holiday layer card adds the national public authority `AE` (the u.ae
# public-holidays list under Cabinet Resolution No. 27 of 2024) and the KHDA
# school authority `AE:dubai` (the Dubai private-school academic calendar; the
# MoE federal calendar is a separate system and is not merged). The grown
# 92-ID union is frozen here so later releases can pin against it and every
# older pin keeps reading its own set; V266 above remains the pre-UAE 90-ID
# snapshot.
UAE_JURISDICTIONS = ("AE", "AE:dubai")
V267_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V266_CALENDAR_SCOPE_IDS) | set(UAE_JURISDICTIONS)))
# The NZ holiday layer card adds the national public authority `NZ` (the
# Employment New Zealand public-holidays and anniversary dates list with the
# Mondayisation/weekend observed-day rules and the Auckland regional
# anniversary day) and the school authority `NZ:auckland` (the Ministry of
# Education's national school-term framework for Auckland state,
# state-integrated and kura schools). The grown 94-ID union is frozen here
# so later releases can pin against it and every older pin keeps reading its
# own set; V267 above remains the pre-NZ 92-ID snapshot.
NZ_JURISDICTIONS = ("NZ", "NZ:auckland")
V268_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V267_CALENDAR_SCOPE_IDS) | set(NZ_JURISDICTIONS)))
# The Mexico holiday layer card adds the national public authority `MX` (the LFT
# art. 74 closed rest-day list with the INE electoral jornada) and the school
# authority `MX:mexico-city` (the SEP national basic-education calendar as it
# applies in Mexico City public schools; there is no separate city calendar).
# The grown 96-ID union is frozen here so later releases can pin against it and
# every older pin keeps reading its own set; V268 above remains the pre-Mexico
# 94-ID snapshot.
MEXICO_JURISDICTIONS = ("MX", "MX:mexico-city")
V269_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V268_CALENDAR_SCOPE_IDS) | set(MEXICO_JURISDICTIONS)))
# The Abu Dhabi holiday layer card adds the emirate school authority
# `AE:abu-dhabi` (the ADEK School Calendar and Public Holidays Policy v1.1
# frame for Abu Dhabi private and charter schools, dated by the MoE approved
# national academic calendar 2026-2028 announced 23 February 2026; the
# national public layer `AE` is already in the union, so only the school ID
# is new). The grown 97-ID union is frozen here so later releases can pin
# against it and every older pin keeps reading its own set; V269 above remains
# the pre-Abu-Dhabi 96-ID snapshot.
ABU_DHABI_JURISDICTIONS = ("AE:abu-dhabi",)
V270_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V269_CALENDAR_SCOPE_IDS) | set(ABU_DHABI_JURISDICTIONS)))
# The Atlanta/Georgia holiday layer card adds the state public authority
# `US-GA` (the State of Georgia Holiday Schedule with the Governor's annual
# memo) and the Atlanta Public Schools school authority `US-GA:atlanta` (the
# district's board-approved student calendars; Georgia has no statewide school
# calendar - each local board of education sets its own under SBOE Rule
# 160-5-1). The grown 99-ID union is frozen here so later releases can pin
# against it and every older pin keeps reading its own set; V270 above remains
# the pre-Georgia 97-ID snapshot.
GEORGIA_JURISDICTIONS = ("US-GA", "US-GA:atlanta")
V271_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V270_CALENDAR_SCOPE_IDS) | set(GEORGIA_JURISDICTIONS)))
# The Brisbane/Queensland holiday layer card adds the state public authority
# `AU-QLD` (the Queensland Government public-holidays table under the Holidays
# Act 1983, with the Brisbane-area RNA Show Day and the weekend substitute
# rules) and the Queensland Department of Education school authority
# `AU-QLD:brisbane` (the department's published statewide 2027-2029 term
# dates; Queensland has one state school calendar and no separate Brisbane
# board). The grown 101-ID union is frozen here so later releases can pin
# against it and every older pin keeps reading its own set; V271 above remains
# the pre-Queensland 99-ID snapshot.
QUEENSLAND_JURISDICTIONS = ("AU-QLD", "AU-QLD:brisbane")
V272_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V271_CALENDAR_SCOPE_IDS) | set(QUEENSLAND_JURISDICTIONS)))
# The BLRH1 India/Bengaluru holiday layer card adds the national public
# authority `IN` (the DoPT O.M. No. 12/2/2023-JCA dated 16 July 2026,
# Annexure-I - the seventeen gazetted 2027 holidays for Central Government
# administrative offices, with the para 2 fourteen-compulsory-plus-three-chosen
# rule outside Delhi, the para 3.2 no-substitute rule and the para 5.1/5.2
# moon-sighting exceptions) and the school authority `IN-KA:bengaluru` (the
# Karnataka Department of School Education & Literacy's state academic calendar
# 2026-27 as it applies in Bengaluru state-curriculum schools; Karnataka has one
# state school calendar and no separate Bengaluru board - the
# AU-QLD:brisbane pattern). The grown 103-ID union is frozen here so later
# releases can pin against it and every older pin keeps reading its own set;
# V272 above remains the pre-India 101-ID snapshot.
INDIA_JURISDICTIONS = ("IN", "IN-KA:bengaluru")
V273_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V272_CALENDAR_SCOPE_IDS) | set(INDIA_JURISDICTIONS)))
# The WAVE0-MERGE card applies the six approved holiday fragments (HOL-TR
# t_fc689928, HOL-EU t_87db3e1d, HOL-QA t_6c6f9e45, HOL-JAKARTA t_3a107a3a,
# HOL-LATAM t_73f99ab2, HOL-MANILA t_9dbb61b9): eight wave-0 country public
# layers (TR, NL, QA, ID, BR, AR, CL, PH) and ten city school scopes
# (TR:istanbul, NL:amsterdam, US:DC:dcps, QA:doha, ID:jakarta,
# BR:rio-de-janeiro, BR:sao-paulo, AR:buenos-aires, CL:santiago, PH:ncr).
# CH and CH:geneva already exist and are not repeated. The grown 121-ID
# union is frozen here so later releases can pin against it and every older
# pin keeps reading its own set; V273 above remains the pre-merge 103-ID
# snapshot. The BR:rio-de-janeiro and BR:sao-paulo city scope ids carry state
# school authorities (SEEDUC-RJ Res. 6518/2026, SEDUC-SP Res. 80/2026) under
# city ids - reviewer N3 (verdict 1351), recorded not resolved by rename.
TURKEY_JURISDICTIONS = ("TR", "TR:istanbul")
NETHERLANDS_JURISDICTIONS = ("NL", "NL:amsterdam")
WASHINGTON_DC_JURISDICTIONS = ("US:DC:dcps",)
QATAR_JURISDICTIONS = ("QA", "QA:doha")
INDONESIA_JURISDICTIONS = ("ID", "ID:jakarta")
BRAZIL_JURISDICTIONS = ("BR", "BR:rio-de-janeiro", "BR:sao-paulo")
ARGENTINA_JURISDICTIONS = ("AR", "AR:buenos-aires")
CHILE_JURISDICTIONS = ("CL", "CL:santiago")
PHILIPPINES_JURISDICTIONS = ("PH", "PH:ncr")
WAVE0_JURISDICTIONS = (TURKEY_JURISDICTIONS + NETHERLANDS_JURISDICTIONS
                       + WASHINGTON_DC_JURISDICTIONS + QATAR_JURISDICTIONS
                       + INDONESIA_JURISDICTIONS + BRAZIL_JURISDICTIONS
                       + ARGENTINA_JURISDICTIONS + CHILE_JURISDICTIONS
                       + PHILIPPINES_JURISDICTIONS)
V274_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V273_CALENDAR_SCOPE_IDS) | set(WAVE0_JURISDICTIONS)))
# The Berlin school-layer card (t_12e62e7a) adds the Berlin Senate's school
# authority `DE:berlin`. The grown 122-ID union is frozen here so later releases
# can pin against it and every older pin keeps reading its own set; V274 above
# remains the pre-Berlin 121-ID snapshot.
V275_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V274_CALENDAR_SCOPE_IDS) | set(BERLIN_JURISDICTIONS)))
# The Shenzhen school-layer card (t_e44bbe33) adds the Shenzhen municipal
# school authority `CN:shenzhen`. The grown 123-ID union is frozen here so
# later releases can pin against it and every older pin keeps reading its own
# set; V275 above remains the pre-Shenzhen 122-ID snapshot.
V276_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V275_CALENDAR_SCOPE_IDS) | set(SHENZHEN_JURISDICTIONS)))
# The WAVE1-MERGE card applies the eight approved holiday fragments: eight new
# school scopes (US-OR:portland, LT:vilnius, US-TX:dfw, EE:tallinn, CH:zurich,
# US-NC:raleigh-durham, CA-AB:edmonton, DK:copenhagen) and the CA-AB public
# provincial layer. The grown 132-ID union is frozen here so later releases can
# pin against it and every older pin keeps reading its own set; V276 above
# remains the pre-merge 123-ID snapshot. CH and CH:geneva already exist and are
# not repeated; US and US-TX already exist and are not repeated.
OREGON_JURISDICTIONS = ("US-OR:portland",)
LITHUANIA_JURISDICTIONS = ("LT:vilnius",)
DALLAS_JURISDICTIONS = ("US-TX:dfw",)
ESTONIA_JURISDICTIONS = ("EE:tallinn",)
ZURICH_JURISDICTIONS = ("CH:zurich",)
NORTH_CAROLINA_JURISDICTIONS = ("US-NC:raleigh-durham",)
ALBERTA_JURISDICTIONS = ("CA-AB", "CA-AB:edmonton")
DENMARK_JURISDICTIONS = ("DK:copenhagen",)
WAVE1_JURISDICTIONS = (OREGON_JURISDICTIONS + LITHUANIA_JURISDICTIONS
                       + DALLAS_JURISDICTIONS + ESTONIA_JURISDICTIONS
                       + ZURICH_JURISDICTIONS + NORTH_CAROLINA_JURISDICTIONS
                       + ALBERTA_JURISDICTIONS + DENMARK_JURISDICTIONS)
V277_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V276_CALENDAR_SCOPE_IDS) | set(WAVE1_JURISDICTIONS)))
# The HOL-EE national public layer card (t_7b85b541) adds the EE national public
# scope beside the EE:tallinn school scope. The grown 133-ID union is frozen here
# so later releases can pin against it and every older pin keeps reading its own
# set; V277 above remains the pre-EE 132-ID snapshot.
V278_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V277_CALENDAR_SCOPE_IDS) | set(ESTONIA_PUBLIC_JURISDICTIONS)))
# The HOL-LT national public layer card (t_ee590343) adds the LT national public
# scope beside the LT:vilnius school scope. The grown 134-ID union is frozen here
# so later releases can pin against it and every older pin keeps reading its own
# set; V278 above remains the pre-LT 133-ID snapshot.
V279_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V278_CALENDAR_SCOPE_IDS) | set(LITHUANIA_PUBLIC_JURISDICTIONS)))
# The HOL-DK national public layer card (t_7f77b836) adds the DK national public
# scope beside the DK:copenhagen school scope. The grown 135-ID union is frozen
# here so later releases can pin against it and every older pin keeps reading
# its own set; V279 above remains the pre-DK 134-ID snapshot.
V280_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V279_CALENDAR_SCOPE_IDS) | set(DENMARK_PUBLIC_JURISDICTIONS)))
# The CN:beijing merge card (t_75c482bd) adds the Beijing municipal school
# authority `CN:beijing` beside the CN, CN:shanghai and CN:shenzhen school
# scopes. The grown 136-ID union is frozen here so later releases can pin
# against it and every older pin keeps reading its own set; V280 above
# remains the pre-Beijing 135-ID snapshot.
V281_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V280_CALENDAR_SCOPE_IDS) | set(BEIJING_JURISDICTIONS)))
# The BE/BE:brussels merge card (t_58762a71) adds BE and BE:brussels.
# The grown 138-ID union is frozen here; V281 above remains the pre-merge
# 136-ID snapshot.
V282_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V281_CALENDAR_SCOPE_IDS) | set(BELGIUM_JURISDICTIONS)))
# The KR:busan merge card (t_7229b6f1) adds KR:busan through
# SCOPE_PUBLIC_AUTHORITIES. The grown 139-ID union is frozen here; V282
# above remains the pre-Busan 138-ID snapshot.
V283_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V282_CALENDAR_SCOPE_IDS) | set(BUSAN_JURISDICTIONS)))
# The HOL-LV / Riga merge card (t_f6514f34) adds LV and LV:riga. The grown
# 141-ID union is frozen here; V283 above remains the pre-LV 139-ID snapshot.
V284_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V283_CALENDAR_SCOPE_IDS) | set(LATVIA_JURISDICTIONS)))
# The HOL-JP Nagoya merge card (t_927c682e) adds JP:nagoya through
# SCOPE_PUBLIC_AUTHORITIES. The grown 142-ID union is frozen here; V284 above
# remains the pre-Nagoya 141-ID snapshot.
V285_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V284_CALENDAR_SCOPE_IDS) | {"JP:nagoya"}))
# The HOL-HR / Zagreb merge card (t_56a6cbd3) adds HR and HR:zagreb. The grown
# 144-ID union is frozen here; V285 above remains the pre-HR 142-ID snapshot.
V286_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V285_CALENDAR_SCOPE_IDS) | set(CROATIA_JURISDICTIONS)))
# The HOL-SA / Riyadh merge card adds SA and SA:riyadh. The grown 146-ID union
# is frozen here; V286 above remains the pre-SA 144-ID snapshot.
V287_CALENDAR_SCOPE_IDS = frozenset(
    sorted(set(V286_CALENDAR_SCOPE_IDS) | set(SAUDI_ARABIA_JURISDICTIONS)))
LEGACY_CALENDAR_SCOPE_SETS = (V222_CALENDAR_SCOPE_IDS, V233_CALENDAR_SCOPE_IDS,
                              V236_CALENDAR_SCOPE_IDS, V244_CALENDAR_SCOPE_IDS,
                              V247_CALENDAR_SCOPE_IDS, V248_CALENDAR_SCOPE_IDS,
                              V249_CALENDAR_SCOPE_IDS, V250_CALENDAR_SCOPE_IDS,
                              V251_CALENDAR_SCOPE_IDS, V252_CALENDAR_SCOPE_IDS,
                              V253_CALENDAR_SCOPE_IDS, V254_CALENDAR_SCOPE_IDS,
                              V255_CALENDAR_SCOPE_IDS, V256_CALENDAR_SCOPE_IDS,
                              V257_CALENDAR_SCOPE_IDS, V258_CALENDAR_SCOPE_IDS,
                              V259_CALENDAR_SCOPE_IDS, V260_CALENDAR_SCOPE_IDS,
                              V261_CALENDAR_SCOPE_IDS, V262_CALENDAR_SCOPE_IDS,
                              V263_CALENDAR_SCOPE_IDS, V264_CALENDAR_SCOPE_IDS,
                              V265_CALENDAR_SCOPE_IDS, V266_CALENDAR_SCOPE_IDS,
                              V267_CALENDAR_SCOPE_IDS, V268_CALENDAR_SCOPE_IDS,
                              V269_CALENDAR_SCOPE_IDS, V270_CALENDAR_SCOPE_IDS,
                              V271_CALENDAR_SCOPE_IDS, V272_CALENDAR_SCOPE_IDS,
                              V273_CALENDAR_SCOPE_IDS, V274_CALENDAR_SCOPE_IDS,
                              V275_CALENDAR_SCOPE_IDS, V276_CALENDAR_SCOPE_IDS,
                              V277_CALENDAR_SCOPE_IDS, V278_CALENDAR_SCOPE_IDS,
                              V279_CALENDAR_SCOPE_IDS, V280_CALENDAR_SCOPE_IDS,
                              V281_CALENDAR_SCOPE_IDS, V282_CALENDAR_SCOPE_IDS,
                              V283_CALENDAR_SCOPE_IDS, V284_CALENDAR_SCOPE_IDS,
                              V285_CALENDAR_SCOPE_IDS,
                              V286_CALENDAR_SCOPE_IDS,
                              V287_CALENDAR_SCOPE_IDS)


def calendar_scope_ids(city_slug, host_id):
    """Row-selection IDs for a pin: school list, then sorted public list.

    Pins declare the full ``CALENDAR_SCOPE_IDS`` union (or a frozen snapshot in
    ``LEGACY_CALENDAR_SCOPE_SETS``); this helper only picks rows. A known slug
    requires its curated host and gets its public layers; any other slug keeps
    the raw host and selects no public authority.
    """
    curated = CITY_SCHOOL_HOSTS.get(city_slug)
    if curated is not None and host_id != curated:
        raise ValueError("{} requires host {!r}".format(city_slug, curated))
    school = list(FIXED_SCHOOL_JURISDICTIONS)
    if host_id not in school:
        school.append(host_id)
    return school, sorted(SCOPE_PUBLIC_AUTHORITIES.get(host_id, ())) if curated else []


def public_weekend_dates(day):
    """Friday/Saturday/following-Monday ISO labels for a Saturday, else ()."""
    if not isinstance(day, date) or isinstance(day, datetime) or day.weekday() != 5:
        return ()
    return tuple((day + timedelta(days=offset)).isoformat() for offset in (-1, 0, 2))


SHARED_KEYS = ["kind", "jurisdiction_id", "start_date", "end_date", "source_edition",
               "source_locator"] + list(COMMON_EVIDENCE_FIELDS) + [EVIDENCE_EXTRA_KEY]
# Structured absence declarations on a coverage row. Absence is data, never
# prose: a row states the break keys it speaks about and whether the authority
# printed none of them or the dates/edition are still pending.
ABSENCE_KEYS = ["absence_breaks", "absence_kind"]
ABSENCE_ROW_KINDS = ("school_holiday_coverage",)
ABSENCE_KINDS = ("printed_none", "pending")
HOLIDAY_EXTRA_KEYS = ["holiday_name", "end_boundary_source", "school_group"]
END_BOUNDARY_KEYS = ["source_url", "source_title", "accessed_on", "source_edition",
                     "source_locator"]
# The WAVE0-MERGE card carries the approved holiday fragments' attestation
# fields on registry rows: `status` (attested/unknown), `grade` (the evidence
# grade), `quoted_span` (the verbatim source text), `capture_paths`/`capture`
# (the saved captures), the row identities (`row_id`, `coverage_id`) and the
# absence fields (`absence_kind`, `reason`, `expected_note`, `what_applies`).
# Every field is optional; when present it must be well-formed. A `null`
# start/end date is legal only on an `unknown` row (a published category whose
# dates are not yet fixed - the AR Ley 27.399 and Proclamation 1427 Sec. 2
# precedents - never inferred, never filled).
# The WAVE1-MERGE card carries the approved fragments' source-edition
# identifiers (`edition_id`), their per-row day tallies (`day_count`) and the
# tail-week proof (`tail_week_proof`) alongside the wave-0 attestation fields.
# Every field is optional; when present it must be well-formed.
FRAGMENT_ROW_KEYS = ["row_id", "coverage_id", "status", "grade", "quoted_span",
                     "capture_paths", "capture", "reason", "expected_note",
                     "what_applies", "absence_kind", "edition_id", "day_count",
                     "tail_week_proof"]


def _fragment_evidence_checks(entry, path=""):
    """Validate the optional fragment attestation fields on a registry row."""
    _p = (lambda f: f) if not path else (lambda f: path + "." + f)
    errors = []
    if "status" in entry and entry["status"] not in ("attested", "unknown"):
        errors.append((_p("status"), "type", "expected 'attested' or 'unknown'"))
    if "grade" in entry:
        grade = entry["grade"]
        if grade is None or grade not in LEDGER_GRADES + ("pending", "printed_none"):
            errors.append((_p("grade"), "type", "expected an evidence grade"))
    for field in ("row_id", "coverage_id", "quoted_span", "reason",
                  "expected_note", "what_applies"):
        if field in entry and _check_nonempty_str(entry[field], field):
            errors.append((_p(field), "type", "expected a non-empty string"))
    if "capture_paths" in entry:
        cp = entry["capture_paths"]
        if not isinstance(cp, list) or not all(isinstance(c, str) and c.strip() for c in cp):
            errors.append((_p("capture_paths"), "type", "expected an array of capture paths"))
    if "capture" in entry and _check_nonempty_str(entry["capture"], "capture"):
        errors.append((_p("capture"), "type", "expected a non-empty capture path"))
    if "absence_kind" in entry and entry["absence_kind"] not in ABSENCE_KINDS:
        errors.append((_p("absence_kind"), "type", "expected 'printed_none' or 'pending'"))
    if "edition_id" in entry and _check_nonempty_str(entry["edition_id"], "edition_id"):
        errors.append((_p("edition_id"), "type", "expected a non-empty string"))
    if "day_count" in entry:
        dc = entry["day_count"]
        if not isinstance(dc, int) or isinstance(dc, bool) or dc < 1:
            errors.append((_p("day_count"), "type", "expected a positive integer"))
    if "tail_week_proof" in entry and _check_nonempty_str(entry["tail_week_proof"], "tail_week_proof"):
        errors.append((_p("tail_week_proof"), "type", "expected a non-empty string"))
    return errors


def _school_label(value):
    """Casefolded label with runs of non-alphanumerics collapsed (Unicode)."""
    return re.sub(r"[\W_]+", " ", value.casefold()).strip() if isinstance(value, str) else ""


def _end_boundary_errors(value, path):
    """Validate the secondary citation required for a cross-edition bound."""
    if not isinstance(value, dict):
        return [(path, "type", "expected object")]
    errors = _reject_unknown_keys(value, END_BOUNDARY_KEYS, path)
    for field in END_BOUNDARY_KEYS:
        if field not in value:
            errors.append((path + "." + field, "required", "missing required field"))
            continue
        check = {"source_url": _check_url, "accessed_on": _check_iso_date}.get(
            field, lambda v, f=field: _check_nonempty_str(v, f))
        if check(value[field]):
            errors.append((path + "." + field, "type", check(value[field])))
    return errors


def _coverage_absence_checks(entry, path=""):
    """Validate the optional structured absence fields on a coverage row.

    Both fields are given together or not at all. ``absence_breaks`` is a
    non-empty array of break keys; ``absence_kind`` is ``printed_none`` (the
    authority prints no such break) or ``pending`` (dated edition unavailable).
    The school completeness gate reads only these fields, never the prose.
    """
    _p = (lambda f: f) if not path else (lambda f: path + "." + f)
    errors = []
    has_breaks = "absence_breaks" in entry
    has_kind = "absence_kind" in entry
    if has_breaks != has_kind:
        missing = "absence_kind" if has_breaks else "absence_breaks"
        errors.append((_p(missing), "required",
                       "absence_breaks and absence_kind must be given together"))
        return errors
    if not has_breaks:
        return errors
    breaks = entry.get("absence_breaks")
    kind = entry.get("absence_kind")
    if kind not in ABSENCE_KINDS:
        errors.append((_p("absence_kind"), "enum",
                       "expected 'printed_none' or 'pending'"))
    if not isinstance(breaks, list):
        errors.append((_p("absence_breaks"), "type",
                       "expected an array of break keys"))
    elif not breaks and kind != "pending":
        errors.append((_p("absence_breaks"), "type",
                       "expected a non-empty array of break keys"))
    elif not all(isinstance(b, str) and b.strip() for b in breaks):
        errors.append((_p("absence_breaks"), "type",
                       "expected a non-empty array of break keys"))
    elif len(set(breaks)) != len(breaks):
        errors.append((_p("absence_breaks"), "scope", "duplicate break key"))
    return errors


def validate_school_calendar_row(entry, jurisdiction_ids, expected_kind=None, path="",
                                 expanded=None, allowed_kinds=None, require_gloss=False):
    """Validate a calendar row; public occurrences add name/observance and must be verified.

    `require_gloss` enforces the v2.43 gloss rule: a name recorded in a script
    other than Latin needs its plain English `name_en` on the row. Registry and
    newly built page data pass True; an already-published page's embedded copy
    is a record of what shipped and is validated without it.
    """
    _p = (lambda f: f) if not path else (lambda f: path + "." + f)
    if not isinstance(entry, dict):
        return [(_p(""), "type", "expected object")]
    allowed_kinds = allowed_kinds or (CALENDAR_ROW_KINDS if expanded else SCHOOL_CALENDAR_KINDS)
    kind = entry.get("kind") if entry.get("kind") in allowed_kinds else expected_kind
    allowed = list(SHARED_KEYS) + FRAGMENT_ROW_KEYS + {
        "school_holiday": HOLIDAY_EXTRA_KEYS + GLOSS_KEYS + ["observance"],
        "public_holiday": ["holiday_name", "observance", "end_boundary_source"] + GLOSS_KEYS,
        "substitute_workday": ["holiday_name", "observance"] + GLOSS_KEYS}.get(kind, [])
    if kind in ABSENCE_ROW_KINDS:
        allowed = allowed + ABSENCE_KEYS
    errors = _reject_unknown_keys(entry, allowed, path)

    def _date_allow_unknown_null(value):
        # A `null` start/end date is legal only on an `unknown` row.
        if value is None and entry.get("status") == "unknown":
            return None
        return _check_iso_date(value)

    for field, checker in [
            ("kind", lambda v: _check_enum(v, allowed_kinds, "kind")),
            ("jurisdiction_id", lambda v: _check_nonempty_str(v, "jurisdiction id")),
            ("start_date", _date_allow_unknown_null), ("end_date", _date_allow_unknown_null),
            ("source_edition", lambda v: _check_nonempty_str(v, "source edition")),
            ("source_locator", lambda v: _check_nonempty_str(v, "source locator"))]:
        if field not in entry:
            errors.append((_p(field), "required", "missing required field"))
        elif (msg := checker(entry[field])):
            errors.append((_p(field), "type", msg))
    errors.extend(_common_evidence_checks(entry, path))
    errors.extend(_fragment_evidence_checks(entry, path))
    if kind in ABSENCE_ROW_KINDS:
        errors.extend(_coverage_absence_checks(entry, path))
    if expected_kind is not None and entry.get("kind") != expected_kind:
        errors.append((_p("kind"), "kind", "expected {!r}".format(expected_kind)))
    jid = entry.get("jurisdiction_id")
    if isinstance(jid, str):
        if jurisdiction_ids is not None and jid not in jurisdiction_ids:
            errors.append((_p("jurisdiction_id"), "jurisdiction", "outside the allowed scope"))
        elif expanded:
            # Legacy pins and raw host rows keep v2.21 semantics; only expanded
            # rows must use an ID declared for their own kind.
            if kind == "substitute_workday":
                # A compensatory workday sits on the authority that prints it:
                # the CN 调休 rows are public-layer rows; a school district's
                # make-up days (the wave-1 PPS/DISD/WCPSS rows) belong to the
                # school scope. Either declared authority accepts the kind.
                if jid not in PUBLIC_JURISDICTIONS and jid not in SCHOOL_JURISDICTIONS:
                    errors.append((_p("jurisdiction_id"), "jurisdiction",
                                   "not a declared public or school authority"))
            else:
                label = "public" if kind and kind.startswith("public_") else "school"
                if jid not in (PUBLIC_JURISDICTIONS if label == "public"
                               else SCHOOL_JURISDICTIONS):
                    errors.append((_p("jurisdiction_id"), "jurisdiction",
                                   "not a declared " + label + " authority"))
    start, end = entry.get("start_date"), entry.get("end_date")
    if isinstance(start, str) and isinstance(end, str):
        try:
            if datetime.strptime(end, "%Y-%m-%d") < datetime.strptime(start, "%Y-%m-%d"):
                errors.append((_p("end_date"), "date", "end_date before start_date"))
        except ValueError:
            pass  # already reported by the date checks
    ev = entry.get(EVIDENCE_EXTRA_KEY)
    if not isinstance(ev, dict):
        errors.append((_p(EVIDENCE_EXTRA_KEY), "type", "expected object"))
    else:
        errors.extend((_p(EVIDENCE_EXTRA_KEY + "." + key), "unknown_key", "rejected")
                      for key in ev if key not in ("observed_facts", "inference"))
        if _check_nonempty_str(ev.get("observed_facts"), "facts"):
            errors.append((_p(EVIDENCE_EXTRA_KEY + ".observed_facts"), "required",
                           "expected non-empty observed facts"))
        if "inference" in ev and _check_nonempty_str(ev.get("inference"), "inference"):
            errors.append((_p(EVIDENCE_EXTRA_KEY + ".inference"), "type",
                           "expected non-empty inference"))
    if kind == "school_holiday" and not entry.get("holiday_name"):
        errors.append((_p("holiday_name"), "required", "missing non-empty holiday name"))
    if kind == "substitute_workday" and not entry.get("holiday_name"):
        errors.append((_p("holiday_name"), "required",
                       "a compensatory workday names the swapped-in day"))
    if kind == "school_holiday" and "school_group" in entry and _check_nonempty_str(
            entry.get("school_group"), "school group"):
        errors.append((_p("school_group"), "type", "expected non-empty school group"))
    if kind == "school_holiday" and "observance" in entry \
            and entry["observance"] not in PUBLIC_OBSERVANCES:
        errors.append((_p("observance"), "type", "expected 'actual' or 'substitute'"))
    if kind == "public_holiday":
        if _check_nonempty_str(entry.get("holiday_name"), "holiday name"):
            errors.append((_p("holiday_name"), "required", "missing non-empty holiday name"))
        if entry.get("observance") not in PUBLIC_OBSERVANCES:
            errors.append((_p("observance"), "type", "expected 'actual' or 'substitute'"))
    if kind == "substitute_workday" and "observance" in entry \
            and entry["observance"] not in PUBLIC_OBSERVANCES:
        errors.append((_p("observance"), "type", "expected 'actual' or 'substitute'"))
    if require_gloss:
        errors.extend(holiday_gloss_errors(entry, kind, path))
    if kind in ("school_holiday", "public_holiday") and "end_boundary_source" in entry:
        errors.extend(_end_boundary_errors(
            entry["end_boundary_source"], _p("end_boundary_source")))
    if kind in PUBLIC_CALENDAR_KINDS:
        flagged = entry.get("needs_human_verify")
        questions = entry.get("verification_questions")
        if flagged is False:
            if questions != []:
                errors.append((_p("verification_questions"), "verification",
                               "an unflagged public row carries no open questions"))
        elif flagged is True:
            if not (isinstance(questions, list) and questions
                    and all(isinstance(q, str) and q.strip() for q in questions)):
                errors.append((_p("verification_questions"), "verification",
                               "a flagged public row needs at least one open question"))
        else:
            errors.append((_p("needs_human_verify"), "verification",
                           "expected true or false"))
    return errors


def validate_school_calendar_registry(registry, expected_jurisdiction_ids=None, expanded=None,
                                      require_gloss=True):
    """Validate the registry; its exact ID set selects the legacy or expanded form.

    `require_gloss` (default on) applies the v2.43 rule that a non-Latin holiday
    name carries its English gloss. An already-published page re-validates the
    calendar block it embedded with `require_gloss=False`.
    """
    if not isinstance(registry, dict):
        return [("", "type", "expected object")]
    errors = _reject_unknown_keys(registry, ["jurisdiction_ids", "holidays", "coverage"], "")
    declared = registry.get("jurisdiction_ids")
    if not isinstance(declared, list) or not all(isinstance(i, str) for i in declared):
        errors.append(("jurisdiction_ids", "type", "expected array of strings"))
        declared = []
    elif len(set(declared)) != len(declared):
        errors.append(("jurisdiction_ids", "scope", "must be the deduplicated fixed IDs"))
    elif expected_jurisdiction_ids is not None:
        if set(declared) != set(expected_jurisdiction_ids):
            errors.append(("jurisdiction_ids", "scope", "must be exactly the fixed IDs"))
    else:
        expanded = (set(declared) == set(CALENDAR_SCOPE_IDS)
                    or frozenset(declared) in LEGACY_CALENDAR_SCOPE_SETS)
        if not expanded and set(declared) != set(FIXED_SCHOOL_JURISDICTIONS):
            errors.append(("jurisdiction_ids", "scope",
                           "must be the legacy school set or the expanded school+public union"))
    ids = list(expected_jurisdiction_ids if expected_jurisdiction_ids is not None else declared)
    allowed = CALENDAR_ROW_KINDS if expanded else SCHOOL_CALENDAR_KINDS
    seen = {}
    for field, kinds in (("holidays", ("school_holiday", "public_holiday",
                                       "substitute_workday")),
                         ("coverage", ("school_holiday_coverage", "public_holiday_coverage"))):
        rows = registry.get(field)
        if not isinstance(rows, list):
            errors.append((field, "type", "expected array of rows"))
            continue
        for i, row in enumerate(rows):
            row_path = "{}[{}]".format(field, i)
            errors.extend(validate_school_calendar_row(
                row, ids, None, row_path, expanded=expanded, allowed_kinds=allowed,
                require_gloss=require_gloss))
            if not isinstance(row, dict):
                continue
            kind = row.get("kind")
            if kind in CALENDAR_ROW_KINDS and kind not in kinds:
                errors.append((row_path + ".kind", "kind", "unexpected kind for " + field))
            jid, start, end = (row.get(k) for k in ("jurisdiction_id", "start_date", "end_date"))
            if not (isinstance(jid, str) and isinstance(start, str) and isinstance(end, str)
                    and start <= end and _iso_day(start) and _iso_day(end)):
                continue
            if field == "holidays":
                label = _school_label(row.get("holiday_name"))
                if not label:
                    continue
                key = (kind, jid, label,
                       row.get("school_group") if kind == "school_holiday" else "",
                       row.get("observance") if kind == "public_holiday" else "")
                edition = None
            elif kind in kinds:
                key, edition = (kind, jid), row.get("source_edition")
            else:
                continue
            prior = seen.setdefault(key, [])
            if any(edition == e and (start, end) == (a, b) for e, a, b in prior):
                errors.append((row_path, "duplicate", "duplicate row"))
            elif any(start <= b and end >= a and (field == "holidays" or edition != e)
                     for e, a, b in prior):
                errors.append((row_path, "conflicting_bounds" if field == "holidays"
                               else "coverage_conflict", "conflicting bounds"))
            else:
                prior.append((edition, start, end))
    return errors


# ---------------------------------------------------------------------------
# v2.45 holiday coverage ledger (the revision-gated sidecar every rebuild card
# writes against). A ledger claims a set of scopes; every claimed scope must
# partition the audit window into exactly one status per day: `attested`,
# `unknown` (only as an audited unknown) or a scoped affirmative
# `not_applicable`. Holiday rows are never read here - rows cite the frozen
# registry edition they were built from, so a later edition cannot silently
# re-open a day this ledger already disposed of.
# ---------------------------------------------------------------------------
COVERAGE_LEDGER_SCHEMA_VERSION = "holiday-coverage-ledger/1"
COVERAGE_LEDGER_REVISION = 2
# A store at or above this refresh revision must pin the ledger and must claim
# every host scope it draws. Stores published before v2.45 are revisions 1-3,
# below the gate, and keep validating exactly as they did.
COVERAGE_LEDGER_REQUIRED_FROM_REVISION = 4
COVERAGE_LEDGER_WINDOW = ("2027-01-01", "2028-01-07")
LEDGER_KINDS = ("public_national", "public_regional", "office", "school")
LEDGER_STATUSES = ("attested", "unknown", "not_applicable")
# A day is *disposed of* when a row says how it was established. Only
# `dated_table` may claim the authority's own dated table printed that span;
# `rule_derived` is a binding permanent rule or date arithmetic,
# `derived_complement` is the span between two printed bounds, and
# `authority_flagged` is evidence the authority itself leaves open. The grade is
# the attestation vocabulary, and the open question travels with the row.
LEDGER_GRADES = ("dated_table", "rule_derived", "derived_complement",
                 "authority_flagged")
# `unknown` is only legal as an *audited* unknown: the reason code says which
# kind of silence it is, and the audit block says who looked, when and where.
# `confirmed_none` is the only way to say an authority affirmatively has no
# applicable days in the scope/window; a missing edition can never say it.
LEDGER_REASON_CODES = {
    "attested": LEDGER_GRADES,
    # 'printed_none' is the audited unknown whose authority prints the span with
    # no break in it (the wave-1 EE:tallinn, CH:zurich and DK:copenhagen coverage
    # rows); it is never relabelled dated_table and never flipped to attested.
    "unknown": ("unpublished", "access_blocked", "delegated", "not_yet_searched",
                "printed_none"),
    "not_applicable": ("confirmed_none",),
}
LEDGER_FAMILIES = {"public_national": "public", "public_regional": "public",
                   "office": "office", "school": "school"}
LEDGER_COVERAGE_KINDS = {"public": "public_holiday_coverage",
                         "school": "school_holiday_coverage",
                         "office": "municipal_office_coverage"}
# Which lanes an authority may claim is *derived* from what the published
# stores actually draw, never hand-listed here: a lane a live store draws but
# the validator refuses is a contract defect, because a revision-4 store can
# then never pass the coverage gate. `scripts/holiday_store_lanes.py` enumerates
# every `(jurisdiction_id, kind)` pair in the 14 live city.json holiday and
# coverage arrays, maps each through `store_ledger_kind`, and writes
# `references/holiday-store-lanes.json`; `--check` fails when it is stale.
LEDGER_STORE_LANES_PATH = (Path(__file__).resolve().parent.parent
                           / "references" / "holiday-store-lanes.json")


def _ledger_live_store_lanes():
    """`{jurisdiction: (ledger kinds, ...)}` derived from the store inventory."""
    try:
        inventory = json.loads(LEDGER_STORE_LANES_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    lanes = inventory.get("lanes") if isinstance(inventory, dict) else None
    out = {}
    if isinstance(lanes, dict):
        for jid, kinds in lanes.items():
            if not isinstance(jid, str) or not isinstance(kinds, list):
                continue
            permitted = tuple(sorted({kind for kind in kinds if kind in LEDGER_KINDS}))
            if permitted:
                out[jid] = permitted
    return out


LEDGER_LIVE_STORE_LANES = _ledger_live_store_lanes()
# Store-only overlay IDs are not registry authorities (the frozen 51-ID union
# predates them), but the live stores draw them. They are accepted alongside
# CALENDAR_SCOPE_IDS per derived lane; claiming one in a lane it does not own is
# still `scope`. An ID no live store draws is not an overlay.
LEDGER_OVERLAY_KINDS = {jid: lanes for jid, lanes in LEDGER_LIVE_STORE_LANES.items()
                        if jid not in CALENDAR_SCOPE_IDS}
LEDGER_OVERLAY_AUTHORITIES = frozenset(LEDGER_OVERLAY_KINDS)
# Store lanes whose `municipal_holiday` rows are office closures, not a holiday
# for everyone. Both halves of the lane map to `office` in `store_ledger_kind`.
LEDGER_OFFICE_AUTHORITIES = frozenset({"JP:kyoto", "JP:kyoto-prefecture"})
LEDGER_TOP_KEYS = ["schema_version", "ledger_revision", "window", "registry_edition",
                   "captures", "scopes", "rows", "claim_policy", "deferrals"]
LEDGER_SCOPE_KEYS = ["kind", "jurisdiction", "group", "owner", "map_section"]
LEDGER_ROW_KEYS = ["kind", "jurisdiction", "group", "start_date", "end_date", "status",
                   "reason_code", "grade", "verification", "reason", "capture_refs",
                   "recheck_trigger", "audit", "absence_kind", "absence_breaks"]
LEDGER_AUDIT_KEYS = ["last_checked", "searched", "owner", "note"]
LEDGER_VERIFICATION_KEYS = ["needs_human_verify", "question"]
LEDGER_CAPTURE_KEYS = ["sha256", "source_url", "accessed_on", "note"]
LEDGER_DEFERRAL_KEYS = ["item", "owner", "reason", "blocks"]
LEDGER_STORE_PIN_KEYS = ["revision", "path", "sha256"]
_LEDGER_REF_RE = re.compile(r"^(?P<path>[^#]+?)(?:#(?P<fragment>.+))?$")
_LEDGER_COVERAGE_REF_RE = re.compile(r"^coverage/(?P<index>\d+)$")


def _ledger_scope_key(row):
    """The claimed-scope key: kind, jurisdiction and authority/group."""
    return (row.get("kind"), row.get("jurisdiction"), row.get("group"))


def _ledger_day(value):
    try:
        return date.fromisoformat(str(value))
    except (TypeError, ValueError):
        return None


def ledger_partitions(ledger):
    """Per-scope ordered rows plus the partition verdict of each claimed scope.

    Returns ``{scope_key: {"rows": [(start, end, status)], "gaps": [...],
    "overlaps": [...], "outside": [...]}}`` in row order. A clean scope has no
    gap, no overlap and no out-of-window row, with the first row starting at the
    window start and the last ending at the window end.
    """
    window_start, window_end = (date.fromisoformat(v) for v in COVERAGE_LEDGER_WINDOW)
    out = {}
    for scope in (ledger.get("scopes") or []) if isinstance(ledger, dict) else []:
        if isinstance(scope, dict):
            out.setdefault(_ledger_scope_key(scope), {"rows": [], "gaps": [],
                                                      "overlaps": [], "outside": []})
    for row in ((ledger.get("rows") or []) if isinstance(ledger, dict) else []):
        if not isinstance(row, dict):
            continue
        start, end = _ledger_day(row.get("start_date")), _ledger_day(row.get("end_date"))
        if start is None or end is None or end < start:
            continue
        bucket = out.setdefault(_ledger_scope_key(row), {"rows": [], "gaps": [],
                                                          "overlaps": [], "outside": []})
        bucket["rows"].append((start, end, row.get("status")))
        if start < window_start or end > window_end:
            bucket["outside"].append((start, end))
    for bucket in out.values():
        info = sorted(bucket["rows"], key=lambda item: (item[0], item[1]))
        bucket["rows"] = info
        if not info:
            bucket["gaps"].append((window_start, window_end))
            continue
        if info[0][0] > window_start:
            bucket["gaps"].append((window_start, info[0][0] - timedelta(days=1)))
        for (prev_start, prev_end, _), (start, end, _) in zip(info, info[1:]):
            if start <= prev_end:
                bucket["overlaps"].append((prev_start, prev_end, start, end))
            elif start > prev_end + timedelta(days=1):
                bucket["gaps"].append((prev_end + timedelta(days=1),
                                       start - timedelta(days=1)))
        if info[-1][1] < window_end:
            bucket["gaps"].append((info[-1][1] + timedelta(days=1), window_end))
    return out


def ledger_grade_days(ledger):
    """Days per claimed scope by evidence grade (attested rows only).

    ``unknown`` and ``not_applicable`` days are not graded; the scope line
    reports them separately, so ``sum(grades) == attested`` for every scope.
    """
    out = {}
    for scope in (ledger.get("scopes") or []) if isinstance(ledger, dict) else []:
        if isinstance(scope, dict):
            out.setdefault(_ledger_scope_key(scope),
                           {grade: 0 for grade in LEDGER_GRADES})
    for row in ((ledger.get("rows") or []) if isinstance(ledger, dict) else []):
        if not isinstance(row, dict) or row.get("status") != "attested":
            continue
        start, end = _ledger_day(row.get("start_date")), _ledger_day(row.get("end_date"))
        grade = row.get("grade")
        if start is None or end is None or grade not in LEDGER_GRADES:
            continue
        bucket = out.setdefault(_ledger_scope_key(row),
                                {grade: 0 for grade in LEDGER_GRADES})
        bucket[grade] += (end - start).days + 1
    return out


def _ledger_span_text(span):
    if len(span) == 2:
        return "{}..{}".format(span[0].isoformat(), span[1].isoformat())
    return "{}..{} / {}..{}".format(*[item.isoformat() for item in span])


def _ledger_hash(path):
    digest = hashlib.sha256()
    try:
        with open(path, "rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                digest.update(chunk)
    except OSError:
        return None
    return digest.hexdigest()


def _ledger_capture_checks(ledger, root, errors):
    """Declared capture files must exist under the skill root and match their hash."""
    captures = ledger.get("captures")
    if not isinstance(captures, dict):
        errors.append(("captures", "type", "expected object of declared captures"))
        return {}
    resolved = {}
    for name in sorted(captures):
        path = root / name
        entry = captures[name]
        if not isinstance(entry, dict):
            errors.append(("captures." + name, "type", "expected object"))
            continue
        errors.extend(_reject_unknown_keys(entry, LEDGER_CAPTURE_KEYS, "captures." + name))
        digest = entry.get("sha256")
        if not isinstance(digest, str) or not SHA256_RE.match(digest):
            errors.append(("captures." + name + ".sha256", "type",
                           "expected lowercase 64-hex SHA-256"))
        elif not path.is_file():
            errors.append(("captures." + name, "capture",
                           "declared capture does not resolve to a file"))
        elif _ledger_hash(path) != digest:
            errors.append(("captures." + name, "capture",
                           "capture bytes do not match the declared SHA-256"))
        else:
            resolved[name] = (path, digest)
        if "accessed_on" in entry and (msg := _check_iso_date(entry["accessed_on"])):
            errors.append(("captures." + name + ".accessed_on", "type", msg))
        if "source_url" in entry and (msg := _check_url(entry["source_url"])):
            errors.append(("captures." + name + ".source_url", "type", msg))
    return resolved


def _ledger_edition(ledger, root, errors, resolved):
    """The frozen registry edition a ledger is built from: present and immutable."""
    edition = ledger.get("registry_edition")
    if not isinstance(edition, dict):
        errors.append(("registry_edition", "type", "expected object"))
        return None
    errors.extend(_reject_unknown_keys(edition, ["path", "sha256"], "registry_edition"))
    path_text, digest = edition.get("path"), edition.get("sha256")
    if not isinstance(path_text, str) or not path_text.strip():
        errors.append(("registry_edition.path", "required", "missing required field"))
        return None
    if not isinstance(digest, str) or not SHA256_RE.match(digest):
        errors.append(("registry_edition.sha256", "type",
                       "expected lowercase 64-hex SHA-256"))
        return None
    if path_text not in resolved:
        errors.append(("registry_edition.path", "edition",
                       "the edition must be one of the declared captures"))
    path = root / path_text
    if not path.is_file():
        errors.append(("registry_edition.path", "edition",
                       "edition file does not resolve"))
        return None
    if _ledger_hash(path) != digest:
        errors.append(("registry_edition.sha256", "edition",
                       "edition bytes do not match the declared SHA-256"))
    if Path(path_text).name != "school_holidays-{}.json".format(digest[:8]):
        errors.append(("registry_edition.path", "edition",
                       "edition filename must carry the digest prefix"))
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        errors.append(("registry_edition.path", "edition", "edition is not readable JSON"))
        return None
    if not isinstance(loaded, dict) or not isinstance(loaded.get("coverage"), list):
        errors.append(("registry_edition.path", "edition",
                       "edition must be a registry object with a coverage array"))
        return None
    return loaded


def _ledger_ref_checks(row, refs, resolved, edition, path, edition_path=None):
    """Resolve one row's refs and prove an attested row's cited union equals it."""
    errors, spans = [], []
    start, end = _ledger_day(row.get("start_date")), _ledger_day(row.get("end_date"))
    status = row.get("status")
    family = LEDGER_FAMILIES.get(row.get("kind"))
    saved_capture = False
    affirmative_capture = False
    flagged_cited = []
    for position, ref in enumerate(refs):
        ref_path = path + ".capture_refs[{}]".format(position)
        if not isinstance(ref, str) or not ref.strip():
            errors.append((ref_path, "capture", "capture ref must be a non-empty string"))
            continue
        parsed = _LEDGER_REF_RE.match(ref.strip())
        name, fragment = (parsed.group("path"), parsed.group("fragment")) if parsed else (None, None)
        if name is None or name not in resolved:
            errors.append((ref_path, "capture",
                           "capture ref does not resolve to a declared capture"))
            continue
        if fragment is None:
            # A saved capture is an evidence file, not a span. Only an `office`
            # row may rest an attested span on it: office closures have no
            # registry coverage family to cite, so the pinned raw notice is the
            # evidence instead of a fabricated coverage ref. A `not_applicable`
            # row needs it as the *affirmative statement*, never the derived
            # registry edition.
            if family == "office" and status == "attested" and start and end:
                spans.append((start, end))
                saved_capture = True
            elif status == "not_applicable":
                if edition_path is not None and name == edition_path:
                    errors.append((ref_path, "capture",
                                   "not_applicable cannot rest on the frozen registry "
                                   "edition; cite the authority's own statement capture"))
                else:
                    affirmative_capture = True
            continue
        if fragment == "absent-coverage":
            if status == "attested":
                errors.append((ref_path, "capture",
                               "an attested row cannot cite #absent-coverage"))
                continue
            if status == "not_applicable":
                errors.append((ref_path, "capture",
                               "not_applicable cannot cite #absent-coverage; silence is "
                               "an audited unknown, never a no-days finding"))
                continue
            if edition is None or LEDGER_COVERAGE_KINDS.get(family) is None:
                errors.append((ref_path, "capture", "#absent-coverage needs a registry family"))
                continue
            coverage_kind = LEDGER_COVERAGE_KINDS[family]
            clash = [item for item in edition.get("coverage") or []
                     if isinstance(item, dict) and item.get("kind") == coverage_kind
                     and item.get("jurisdiction_id") == row.get("jurisdiction")
                     and _ledger_day(item.get("start_date")) and _ledger_day(item.get("end_date"))
                     and start and end
                     and _ledger_day(item["start_date"]) <= end
                     and _ledger_day(item["end_date"]) >= start]
            if clash:
                errors.append((ref_path, "capture",
                               "#absent-coverage contradicts a coverage row in the edition"))
            continue
        match = _LEDGER_COVERAGE_REF_RE.match(fragment)
        if not match:
            errors.append((ref_path, "capture",
                           "unknown fragment #{!r}".format(fragment)))
            continue
        if status == "not_applicable":
            errors.append((ref_path, "capture",
                           "not_applicable cannot cite a registry coverage span; cite "
                           "the authority's own statement capture"))
            continue
        if edition is None or LEDGER_COVERAGE_KINDS.get(family) is None:
            errors.append((ref_path, "capture", "coverage/<n> needs the registry edition"))
            continue
        index = int(match.group("index"))
        rows = edition.get("coverage") or []
        if index >= len(rows) or not isinstance(rows[index], dict):
            errors.append((ref_path, "capture",
                           "coverage index {} does not exist".format(index)))
            continue
        cited = rows[index]
        if cited.get("kind") != LEDGER_COVERAGE_KINDS[family]:
            errors.append((ref_path, "capture",
                           "cited coverage row is not a {} row".format(family)))
            continue
        if cited.get("jurisdiction_id") != row.get("jurisdiction"):
            errors.append((ref_path, "capture",
                           "cited coverage row has a different jurisdiction"))
            continue
        cited_start, cited_end = (_ledger_day(cited.get("start_date")),
                                  _ledger_day(cited.get("end_date")))
        if None in (cited_start, cited_end, start, end):
            continue
        if cited_end < start or cited_start > end:
            errors.append((ref_path, "capture",
                           "cited coverage row does not intersect the ledger row"))
            continue
        spans.append((max(cited_start, start), min(cited_end, end)))
        if cited.get("needs_human_verify") is True:
            flagged_cited.append(index)
    if status == "attested" and start and end:
        if not spans:
            errors.append((path + ".capture_refs", "capture",
                           "an attested row needs at least one edition coverage ref"
                           + (" or saved capture" if family == "office" else "")))
        elif not saved_capture:
            union, cursor = [], start
            for span_start, span_end in sorted(spans):
                if span_start > cursor:
                    break
                cursor = max(cursor, span_end + timedelta(days=1))
            if (sorted(spans)[0][0] != start
                    or cursor != end + timedelta(days=1)):
                errors.append((path + ".capture_refs", "capture",
                               "cited coverage rows do not cover exactly the attested span"))
        if flagged_cited:
            grade = row.get("grade")
            verification = row.get("verification")
            carries = (isinstance(verification, dict)
                       and verification.get("needs_human_verify") is True
                       and isinstance(verification.get("question"), str)
                       and verification.get("question").strip())
            if grade == "dated_table":
                errors.append((path + ".grade", "grade",
                               "dated_table cannot cite a coverage row the edition flags "
                               "for human verification (coverage/{})".format(
                                   ",".join(str(i) for i in flagged_cited))))
            elif not carries:
                errors.append((path + ".verification", "grade",
                               "cites a flagged coverage row; carries "
                               "needs_human_verify and the open question"))
    if status == "not_applicable" and refs and not affirmative_capture:
        errors.append((path + ".capture_refs", "capture",
                       "not_applicable needs an affirmative statement capture from the "
                       "authority"))
    return errors


def validate_holiday_coverage_ledger(ledger, root=None, expected_ids=None):
    """Validate the coverage ledger; returns sorted (path, rule, message) errors.

    Rules a caller can rely on by name: ``gap`` (an unpartitioned day),
    ``overlap`` (two rows claiming the same day), ``duplicate`` (the same
    key+span twice), ``capture`` (a capture ref that does not resolve to the
    declared bytes or to the cited edition coverage row), ``grade`` (a missing
    or mislabelled evidence grade, or a ``dated_table`` claim resting on a
    coverage row the edition flags for human verification), ``scope`` (a row for
    a scope the ledger does not claim, or an authority or overlay outside its
    role), ``status`` (a status/reason-code mismatch, including a
    `not_applicable` with no affirmative capture), ``audit`` (an unknown that is
    not audited) and ``window`` (a row outside the contract window).
    """
    root = Path(root) if root is not None else Path(__file__).resolve().parent.parent
    if not isinstance(ledger, dict):
        return [("", "type", "expected object")]
    errors = _reject_unknown_keys(ledger, LEDGER_TOP_KEYS, "")
    for key in ("schema_version", "ledger_revision", "window", "registry_edition",
                "captures", "scopes", "rows"):
        if key not in ledger:
            errors.append((key, "required", "missing required field"))
    if ledger.get("schema_version") != COVERAGE_LEDGER_SCHEMA_VERSION:
        errors.append(("schema_version", "version",
                       "expected {!r}".format(COVERAGE_LEDGER_SCHEMA_VERSION)))
    revision = ledger.get("ledger_revision")
    if not isinstance(revision, int) or isinstance(revision, bool) or revision < 1:
        errors.append(("ledger_revision", "type", "expected a positive integer"))
    window = ledger.get("window")
    if not isinstance(window, dict):
        errors.append(("window", "type", "expected object"))
    else:
        errors.extend(_reject_unknown_keys(window, ["start_date", "end_date"], "window"))
        for field, expected in zip(("start_date", "end_date"), COVERAGE_LEDGER_WINDOW):
            value = window.get(field)
            if value != expected:
                errors.append(("window." + field, "window",
                               "the contract window is {!r}".format(expected)))
    resolved = _ledger_capture_checks(ledger, root, errors)
    edition = _ledger_edition(ledger, root, errors, resolved)
    registered = ledger.get("registry_edition")
    edition_path = registered.get("path") if isinstance(registered, dict) else None
    allowed_ids = set(CALENDAR_SCOPE_IDS if expected_ids is None else expected_ids)
    if "claim_policy" in ledger and _check_nonempty_str(ledger.get("claim_policy"),
                                                        "claim policy"):
        errors.append(("claim_policy", "type", "expected a non-empty string"))
    deferrals = ledger.get("deferrals")
    if deferrals is not None:
        if not isinstance(deferrals, list):
            errors.append(("deferrals", "type", "expected an array of deferrals"))
        else:
            for index, deferral in enumerate(deferrals):
                dpath = "deferrals[{}]".format(index)
                if not isinstance(deferral, dict):
                    errors.append((dpath, "type", "expected object"))
                    continue
                errors.extend(_reject_unknown_keys(deferral, LEDGER_DEFERRAL_KEYS, dpath))
                for field in LEDGER_DEFERRAL_KEYS:
                    if _check_nonempty_str(deferral.get(field), field):
                        errors.append((dpath + "." + field, "required",
                                       "a deferral names its item, owner, reason and "
                                       "unblocking milestone"))

    declared = {}
    scopes = ledger.get("scopes")
    if not isinstance(scopes, list):
        errors.append(("scopes", "type", "expected array of scopes"))
        scopes = []
    for index, scope in enumerate(scopes):
        path = "scopes[{}]".format(index)
        if not isinstance(scope, dict):
            errors.append((path, "type", "expected object"))
            continue
        errors.extend(_reject_unknown_keys(scope, LEDGER_SCOPE_KEYS, path))
        for field in LEDGER_SCOPE_KEYS:
            if field not in scope:
                errors.append((path + "." + field, "required", "missing required field"))
            elif _check_nonempty_str(scope[field], field):
                errors.append((path + "." + field, "type", "expected a non-empty string"))
        kind, jid = scope.get("kind"), scope.get("jurisdiction")
        if kind not in LEDGER_KINDS:
            errors.append((path + ".kind", "type",
                           "expected one of " + ", ".join(LEDGER_KINDS)))
        elif isinstance(jid, str):
            # Permitted lanes come from the derived store inventory, plus the
            # registry role when the ID is a registry authority:
            #   school authority -> school; public authority -> its national
            #   lane for a two-letter country ID, regional otherwise.
            permitted = set(LEDGER_LIVE_STORE_LANES.get(jid, ()))
            if jid in allowed_ids:
                if jid in SCHOOL_JURISDICTIONS:
                    permitted.add("school")
                if jid in PUBLIC_JURISDICTIONS:
                    permitted.add("public_national" if re.fullmatch(r"[A-Z]{2}", jid)
                                  else "public_regional")
            if jid in LEDGER_OVERLAY_AUTHORITIES:
                permitted.update(LEDGER_OVERLAY_KINDS.get(jid, ()))
            if kind not in permitted:
                if jid in LEDGER_OVERLAY_AUTHORITIES:
                    errors.append((path + ".jurisdiction", "scope",
                                   "overlay {!r} does not own a {} lane".format(jid, kind)))
                elif jid in allowed_ids:
                    errors.append((path + ".jurisdiction", "scope",
                                   "not a declared " + LEDGER_FAMILIES[kind] + " authority"))
                else:
                    errors.append((path + ".jurisdiction", "scope",
                                   "not a declared calendar or overlay authority"))
        key = _ledger_scope_key(scope)
        if key in declared:
            errors.append((path, "duplicate", "duplicate scope declaration"))
        else:
            declared[key] = scope

    rows = ledger.get("rows")
    if not isinstance(rows, list):
        errors.append(("rows", "type", "expected array of rows"))
        rows = []
    seen = {}
    start_window, end_window = (date.fromisoformat(v) for v in COVERAGE_LEDGER_WINDOW)
    for index, row in enumerate(rows):
        path = "rows[{}]".format(index)
        if not isinstance(row, dict):
            errors.append((path, "type", "expected object"))
            continue
        errors.extend(_reject_unknown_keys(row, LEDGER_ROW_KEYS, path))
        for field in ("kind", "jurisdiction", "group", "start_date", "end_date",
                      "status", "reason_code", "recheck_trigger"):
            if field not in row:
                errors.append((path + "." + field, "required", "missing required field"))
        status, code = row.get("status"), row.get("reason_code")
        if status not in LEDGER_STATUSES:
            errors.append((path + ".status", "type",
                           "expected one of " + ", ".join(LEDGER_STATUSES)))
        elif code not in LEDGER_REASON_CODES[status]:
            errors.append((path + ".reason_code", "status",
                           "{} needs one of {}".format(
                               status, ", ".join(LEDGER_REASON_CODES[status]))))
        if "absence_kind" in row and row["absence_kind"] not in ABSENCE_KINDS:
            errors.append((path + ".absence_kind", "type",
                           "expected 'printed_none' or 'pending'"))
        if "absence_breaks" in row and (
                not isinstance(row["absence_breaks"], list)
                or not all(isinstance(b, str) and b.strip()
                           for b in row["absence_breaks"])):
            errors.append((path + ".absence_breaks", "type",
                           "expected an array of break keys"))
        grade = row.get("grade")
        if status == "attested":
            if grade not in LEDGER_GRADES:
                errors.append((path + ".grade", "grade",
                               "attested needs one of " + ", ".join(LEDGER_GRADES)))
            elif code != grade:
                errors.append((path + ".reason_code", "grade",
                               "an attested row's reason_code must equal its grade"))
        elif "grade" in row:
            errors.append((path + ".grade", "grade",
                           "only an attested row carries an evidence grade"))
        verification = row.get("verification")
        needs_human_verify = False
        if verification is not None:
            if not isinstance(verification, dict):
                errors.append((path + ".verification", "type", "expected object"))
            else:
                errors.extend(_reject_unknown_keys(verification, LEDGER_VERIFICATION_KEYS,
                                                   path + ".verification"))
                flag = verification.get("needs_human_verify")
                if not isinstance(flag, bool):
                    errors.append((path + ".verification.needs_human_verify", "type",
                                   "expected true or false"))
                else:
                    needs_human_verify = flag
                if needs_human_verify and _check_nonempty_str(
                        verification.get("question"), "verification question"):
                    errors.append((path + ".verification.question", "grade",
                                   "needs_human_verify requires the open question"))
        if status == "attested" and grade == "authority_flagged" and not needs_human_verify:
            errors.append((path + ".verification", "grade",
                           "authority_flagged requires needs_human_verify and the open "
                           "question"))
        start, end = _ledger_day(row.get("start_date")), _ledger_day(row.get("end_date"))
        for field in ("start_date", "end_date"):
            if msg := _check_iso_date(row.get(field)):
                errors.append((path + "." + field, "type", msg))
        if None not in (start, end) and end < start:
            errors.append((path + ".end_date", "date", "end_date before start_date"))
        if None not in (start, end) and (start < start_window or end > end_window):
            errors.append((path, "window", "row falls outside the contract window"))
        if row.get("status") != "attested":
            if _check_nonempty_str(row.get("reason"), "reason"):
                errors.append((path + ".reason", "required",
                               "a non-attested row must state its reason"))
        if _check_nonempty_str(row.get("recheck_trigger"), "recheck trigger"):
            errors.append((path + ".recheck_trigger", "required",
                           "expected a non-empty recheck trigger"))
        audit = row.get("audit")
        if audit is not None:
            if not isinstance(audit, dict):
                errors.append((path + ".audit", "type", "expected object"))
            else:
                errors.extend(_reject_unknown_keys(audit, LEDGER_AUDIT_KEYS, path + ".audit"))
                if msg := _check_iso_date(audit.get("last_checked")):
                    errors.append((path + ".audit.last_checked", "audit", msg))
                elif _is_future_date(audit["last_checked"]):
                    errors.append((path + ".audit.last_checked", "audit",
                                   "last_checked is in the future"))
                searched = audit.get("searched")
                if not isinstance(searched, list) or not all(
                        isinstance(item, str) for item in searched):
                    errors.append((path + ".audit.searched", "audit",
                                   "expected an array of URLs"))
                else:
                    for position, item in enumerate(searched):
                        if msg := _check_url(item):
                            errors.append((path + ".audit.searched[{}]".format(position),
                                           "audit", msg))
                    if not searched and row.get("reason_code") != "not_yet_searched":
                        errors.append((path + ".audit.searched", "audit",
                                       "an audited unknown records where it searched"))
                if _check_nonempty_str(audit.get("owner"), "owner"):
                    errors.append((path + ".audit.owner", "required",
                                   "an audit names its recheck owner"))
        elif status in ("unknown", "not_applicable"):
            errors.append((path + ".audit", "audit",
                           "{} requires an audit block".format(status)))
        refs = row.get("capture_refs")
        if not isinstance(refs, list):
            errors.append((path + ".capture_refs", "capture",
                           "expected an array of capture refs"))
            refs = []
        elif not refs and status in ("attested", "not_applicable"):
            errors.append((path + ".capture_refs", "capture",
                           "{} needs a resolvable capture".format(status)))
        elif not refs and row.get("reason_code") != "not_yet_searched":
            errors.append((path + ".capture_refs", "capture",
                           "an audited unknown cites its search evidence"))
        errors.extend(_ledger_ref_checks(row, refs, resolved, edition, path,
                                         edition_path))
        key = _ledger_scope_key(row)
        if key not in declared:
            errors.append((path, "scope",
                           "row is not in a scope this ledger claims"))
        full = key + (row.get("start_date"), row.get("end_date"))
        if full in seen:
            errors.append((path, "duplicate",
                           "duplicate row key {}".format(list(full))))
        else:
            seen[full] = index

    for key, bucket in sorted(ledger_partitions(ledger).items(), key=lambda item: str(item[0])):
        label = "{}/{}/{}".format(*key)
        for span in bucket["gaps"]:
            errors.append(("rows", "gap",
                           "unpartitioned day(s) {} in {}".format(
                               _ledger_span_text(span), label)))
        for span in bucket["overlaps"]:
            errors.append(("rows", "overlap",
                           "overlapping rows {} in {}".format(
                               _ledger_span_text(span), label)))
        for span in bucket["outside"]:
            errors.append(("rows", "window",
                           "row {} in {} falls outside the window".format(
                               _ledger_span_text(span), label)))
    return sorted(errors, key=lambda item: (item[0], item[1], item[2]))


def store_ledger_kind(row):
    """The ledger kind a store row belongs to, derived from its own kind."""
    kind = str(row.get("kind") or "")
    jid = str(row.get("jurisdiction_id") or "")
    if kind in ("school_holiday", "school_holiday_coverage"):
        return "school"
    if kind in ("municipal_office_coverage", "office_closure"):
        return "office"
    if kind in ("municipal_holiday", "municipal_holiday_coverage") and \
            jid in LEDGER_OFFICE_AUTHORITIES:
        # Kyoto's `municipal_holiday` rows are office closures (city hall and
        # prefectural offices only), not a public holiday for everyone. Map both
        # halves of the lane to the same `office` claim so one ledger scope
        # covers the holiday rows and their coverage rows.
        return "office"
    if kind in ("public_holiday", "public_holiday_coverage", "municipal_holiday",
                "municipal_holiday_coverage"):
        return "public_national" if re.fullmatch(r"[A-Z]{2}", jid) else "public_regional"
    return None


def validate_store_coverage_ledger(store, ledger, ledger_sha256=None):
    """The revision gate: a store at or above the gate pins and is claimed.

    Below ``COVERAGE_LEDGER_REQUIRED_FROM_REVISION`` this returns ``[]`` so
    every published store keeps validating unchanged. At or above it the store
    must carry a matching ``coverage_ledger`` pin, and every host scope it draws
    must be a scope the pinned ledger claims - a rebuild cannot add a lane the
    contract does not cover.
    """
    if not isinstance(store, dict):
        return []
    revision = store.get("refresh_revision")
    if not isinstance(revision, int) or isinstance(revision, bool):
        revision = 0
    if revision < COVERAGE_LEDGER_REQUIRED_FROM_REVISION:
        return []
    errors = []
    pin = store.get("coverage_ledger")
    if not isinstance(pin, dict):
        return [("store.coverage_ledger", "revision",
                 "refresh_revision {} needs the pinned coverage ledger".format(revision))]
    errors.extend(_reject_unknown_keys(pin, LEDGER_STORE_PIN_KEYS, "store.coverage_ledger"))
    revision_pin = pin.get("revision")
    if not isinstance(revision_pin, int) or isinstance(revision_pin, bool):
        errors.append(("store.coverage_ledger.revision", "revision",
                       "expected an integer ledger revision"))
    elif isinstance(ledger, dict) and revision_pin != ledger.get("ledger_revision"):
        errors.append(("store.coverage_ledger.revision", "revision",
                       "pins ledger revision {} but the ledger is {}".format(
                           revision_pin, ledger.get("ledger_revision"))))
    if ledger_sha256:
        digest = pin.get("sha256")
        if not isinstance(digest, str) or digest != ledger_sha256:
            errors.append(("store.coverage_ledger.sha256", "revision",
                           "pin does not match the ledger bytes"))
    if not isinstance(ledger, dict):
        return errors
    claimed = {(_ledger_scope_key(scope)) for scope in ledger.get("scopes") or []
               if isinstance(scope, dict)}
    domains = {(scope[0], scope[1]) for scope in claimed}
    scopes = set()
    for row in (store.get("holidays") or []) + (store.get("coverage") or []):
        if not isinstance(row, dict):
            continue
        kind = store_ledger_kind(row)
        jid = str(row.get("jurisdiction_id") or "")
        if kind and jid:
            scopes.add((kind, jid))
    for kind, jid in sorted(scopes, key=lambda item: (item[0], item[1])):
        if (kind, jid) in domains:
            continue
        # A national public lane also covers a host whose rows are the country's
        # own scope only when the ledger declares that exact authority.
        errors.append(("store.coverage_ledger", "scope",
                       "host scope {}/{} is not claimed by the pinned ledger".format(
                           kind, jid)))
    return errors


# v2.21 optional `calendar_context` (schema-2.4 writes only): closed six-key, object-only reader.
CALENDAR_CONTEXT_KEYS = ["host_jurisdiction_id", "jurisdiction_ids", "holiday_reference_sha256",
                         "holidays", "coverage", "adjacent_events"]
HOST_JURISDICTION_RE = re.compile(r"^[A-Z]{2}(?:-[A-Z]{2,3})?(?::[a-z0-9][a-z0-9_-]*)?$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def candidate_dates(bundle):
    """Inclusive first-range Saturdays, else the exact target_date; ValueError if unusable."""
    if bundle.get("date_window") is None:
        if _check_iso_date(bundle.get("target_date")):
            raise ValueError("a null date_window requires a real target_date")
        return [str(bundle["target_date"])]
    if (parsed := parse_date_window_first_range(bundle.get("date_window"))) is None:
        raise ValueError("date_window is not a strict first range")
    first = parsed[0] + timedelta(days=(5 - parsed[0].weekday()) % 7)
    if not (dates := [(first + timedelta(days=7 * i)).isoformat()
                      for i in range((parsed[1] - first).days // 7 + 1)]):
        raise ValueError("date_window contains no Saturday")
    return dates


def validate_calendar_context(block, date_window, target_date, host_city_slug):
    """Closed six-key, object-only validation of the optional block."""
    if not isinstance(block, dict):
        return [("calendar_context", "type", "expected object; null is refused")]
    errors = _reject_unknown_keys(block, CALENDAR_CONTEXT_KEYS, "calendar_context")
    errors += [("calendar_context." + key, "required", "missing required field")
               for key in CALENDAR_CONTEXT_KEYS if key not in block]
    host = block.get("host_jurisdiction_id")
    if "host_jurisdiction_id" in block and not (
            isinstance(host, str) and HOST_JURISDICTION_RE.match(host)):
        errors.append(("calendar_context.host_jurisdiction_id", "type",
                       "expected CC[-SUBDIV][:authority]"))
    host_ok = isinstance(host, str) and HOST_JURISDICTION_RE.match(host)
    ids = block.get("jurisdiction_ids")
    legacy = set(FIXED_SCHOOL_JURISDICTIONS) | ({host} if host_ok else set())
    valid = isinstance(ids, list) and all(isinstance(i, str) for i in ids)
    form = None
    if valid and len(set(ids)) != len(ids):
        errors.append(("calendar_context.jurisdiction_ids", "scope",
                       "must be the deduplicated authority union"))
    elif valid and set(ids) == legacy:
        form = "legacy"
    elif valid and set(ids) == set(CALENDAR_SCOPE_IDS) \
            and CITY_SCHOOL_HOSTS.get(host_city_slug) == host:
        form = "expanded"
    elif valid and ids is not None and frozenset(ids) in LEGACY_CALENDAR_SCOPE_SETS \
            and CITY_SCHOOL_HOSTS.get(host_city_slug) == host:
        # A pin published against an earlier union keeps its historical form.
        form = "expanded"
    elif valid:
        errors.append(("calendar_context.jurisdiction_ids", "scope",
                       "must be the legacy school set or the city's expanded union"))
    scoped = {key: block[key] for key in ("jurisdiction_ids", "holidays", "coverage") if key in block}
    if len(scoped) == 3 and form:
        errors += [("calendar_context." + path if path else "calendar_context", rule, msg)
                   for path, rule, msg in validate_school_calendar_registry(
                       scoped, list(ids), expanded=(form == "expanded"),
                       # A published page's embedded calendar block records what
                       # shipped. It is validated for shape, not re-glossed: the
                       # v2.43 gloss rule guards the registry and new builds.
                       require_gloss=False)]
    digest = block.get("holiday_reference_sha256")
    if "holiday_reference_sha256" in block and not (
            isinstance(digest, str) and SHA256_RE.match(digest)):
        errors.append(("calendar_context.holiday_reference_sha256", "type",
                       "expected lowercase 64-hex SHA-256"))
    adjacent = block.get("adjacent_events")
    try:
        dates = candidate_dates({"date_window": date_window, "target_date": target_date})
    except ValueError as exc:
        errors.append(("calendar_context", "window", str(exc)))
        dates = None
    if "adjacent_events" in block and not isinstance(adjacent, list):
        errors.append(("calendar_context.adjacent_events", "type", "expected array"))
    elif adjacent and dates:
        windows = []
        for value in dates:
            monday = datetime.strptime(value, "%Y-%m-%d").date()
            monday -= timedelta(days=monday.weekday())
            windows.append((monday.isoformat(), (monday + timedelta(days=6)).isoformat()))
        errors.extend(validate_adjacent_events(adjacent, host_city_slug, windows,
                                               "calendar_context.adjacent_events"))
    return errors


def _validate_calendar_conflict_23(entry):
    """Legacy read-only 2.3/2.2/2.0 calendar validator (old shape).

    Accepts the historical record shape WITHOUT `kind`, validates the
    former relevance enum (CALENDAR_RELEVANCE_23), and keeps the
    end_date >= start_date rule. It is used ONLY by the dedicated
    read-only compatibility paths (compat_23, compat_22, compat_20) and
    is never selected for new writes: current 2.4 validation requires
    `kind` and the final relevance vocabulary.

    Networking-only/job-fair exclusion is a documented research-policy
    rule (see validate_calendar_conflict); a historical record is never
    reclassified or rejected for missing kind.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "event_name", "city_slug", "start_date", "end_date",
        "relevance", "conflict_severity",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("event_name", lambda v: _check_nonempty_str(v, "event name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("start_date", _check_iso_date),
        ("end_date", lambda v: None if v is None else _check_iso_date(v)),
        ("relevance", lambda v: _check_enum(v, CALENDAR_RELEVANCE_23, "relevance")),
        ("conflict_severity", lambda v: _check_enum(v, CALENDAR_CONFLICT_SEVERITY, "conflict_severity")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    if entry.get("start_date") and entry.get("end_date"):
        try:
            if datetime.strptime(entry["end_date"], "%Y-%m-%d") < datetime.strptime(
                entry["start_date"], "%Y-%m-%d"
            ):
                errors.append(
                    ("end_date", "date",
                     "end_date must not be before start_date")
                )
        except ValueError:
            pass  # already reported by the date checks above
    return errors


def validate_trusted_contact(entry):
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "relationship_type", "permitted_purpose",
        "contact_reference", "notes",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "contact name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("relationship_type", lambda v: _check_enum(v, TRUSTED_RELATIONSHIP_TYPE, "relationship_type")),
        ("permitted_purpose", lambda v: _check_enum(v, TRUSTED_PERMITTED_PURPOSE, "permitted_purpose")),
        ("contact_reference", lambda v: _check_nonempty_str(v, "safe contact reference")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    # Optional notes field (string or null).
    if "notes" in entry:
        msg = None if entry["notes"] is None else _check_nonempty_str(entry["notes"], "notes")
        if msg:
            errors.append(("notes", "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    # No private data in the safe contact reference.
    ref = entry.get("contact_reference") or ""
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", ref):
        errors.append(
            ("contact_reference", "anti_fabrication",
             "contact_reference must not contain an email address")
        )
    if re.search(r"\+?\d[\d\s().-]{7,}\d", ref):
        errors.append(
            ("contact_reference", "anti_fabrication",
             "contact_reference must not contain a phone number")
        )
    return errors


def validate_co_host_candidate(entry):
    """Community evidence contract plus explicit co_host_status."""
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "name", "city_slug", "community_type", "topics", "estimated_members",
        "contact_url", "collaboration_fit", "co_host_status",
    } | set(COMMON_EVIDENCE_FIELDS)
    errors.extend(_reject_unknown_keys(entry, allowed, "", extra_keys=(EVIDENCE_EXTRA_KEY,)))

    checks = [
        ("name", lambda v: _check_nonempty_str(v, "co-host name")),
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("community_type", lambda v: _check_enum(v, COMMUNITY_TYPE, "community_type")),
        ("topics", lambda v: _check_str_list(v, allow_empty=False, label="topic list")),
        ("estimated_members", lambda v: None if v is None else _check_int(v, minimum=0)),
        ("contact_url", lambda v: None if v is None else _check_url(v)),
        ("collaboration_fit", lambda v: _check_enum(v, COMMUNITY_COLLABORATION_FIT, "collaboration_fit")),
        ("co_host_status", lambda v: _check_enum(v, CO_HOST_STATUS, "co_host_status")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    errors.extend(_common_evidence_checks(entry, ""))

    # v1 never labels a relationship confirmed from a public page alone.
    if entry.get("co_host_status") == "confirmed" and entry.get("needs_human_verify") is not False:
        errors.append(
            ("co_host_status", "anti_fabrication",
             "confirmed co-host status requires needs_human_verify false")
        )
    if entry.get("contact_url") is None:
        if entry.get("needs_human_verify") is not True:
            errors.append(
                ("needs_human_verify", "anti_fabrication",
                 "missing contact_url requires needs_human_verify true")
            )
        if not entry.get("verification_questions"):
            errors.append(
                ("verification_questions", "anti_fabrication",
                 "missing contact_url requires a non-empty verification question")
            )
    return errors


def validate_city_input(entry):
    """Validate the city research input object consumed by bundle_assembler."""
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    allowed = {
        "city_slug", "city_name", "country", "target_date", "date_window",
        "target_attendance", "currency", "currency_assumptions",
        "workflow_phase", "budget_usd", "event_duration_hours", "decision_note",
        "research_completed_on", "open_questions", "recommendation",
    }
    errors.extend(_reject_unknown_keys(entry, allowed, ""))

    checks = [
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("city_name", lambda v: _check_nonempty_str(v, "city name")),
        ("country", lambda v: _check_nonempty_str(v, "country")),
        ("target_date", lambda v: None if v is None else _check_iso_date(v)),
        ("date_window", lambda v: None if v is None else _check_nonempty_str(v, "date window")),
        ("target_attendance", lambda v: _check_int(v, minimum=1)),
        ("currency", lambda v: _check_nonempty_str(v, "currency code")),
        ("currency_assumptions", lambda v: _check_str_list(v, allow_empty=True, label="currency assumptions")),
        ("workflow_phase", lambda v: _check_enum(v, WORKFLOW_PHASES, "workflow_phase")),
        ("budget_usd", lambda v: check_positive_number(v, "budget_usd")),
        ("event_duration_hours", check_event_duration),
        ("decision_note", lambda v: None if v is None else _check_nonempty_str(v, "decision note")),
        ("research_completed_on", _check_iso_date),
        ("open_questions", lambda v: _check_str_list(v, allow_empty=True, label="open questions")),
    ]
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    if "recommendation" not in entry:
        errors.append(("recommendation", "required", "missing required field"))
    elif not isinstance(entry["recommendation"], dict):
        errors.append(("recommendation", "type", "expected object"))
    else:
        rec = entry["recommendation"]
        for field in ("selected_venue", "rationale"):
            if field not in rec:
                errors.append(("recommendation." + field, "required", "missing required field"))
            elif rec[field] is not None and not isinstance(rec[field], str):
                errors.append(("recommendation." + field, "type", "expected string or null"))
        for key in rec:
            if key not in ("selected_venue", "rationale"):
                errors.append(("recommendation." + key, "unknown_key", "rejected unknown key"))

    # A speaker-phase run starts only after Joe has selected a Run A venue.
    if entry.get("workflow_phase") == "speaker" and not (entry.get("recommendation") or {}).get("selected_venue"):
        errors.append(
            ("recommendation.selected_venue", "required",
             "speaker-phase city input requires a selected Run A venue")
        )
    return errors


def validate_city_bundle(entry, legacy=False, compat_20=False, compat_22=False,
                         compat_23=False):
    """Validate a complete city event-plan bundle (object).

    legacy=True validates historical v1 bundles (schema 1.0) for readers
    that only display old artifacts. The legacy path never mutates,
    backfills, or republishes v1 bundles; v2-only contracts (workflow_phase,
    budget_usd, tier collections, phase invariants) are not applied.

    compat_20=True validates a historical schema 2.0 bundle for the
    dedicated read-only compatibility path (summary rendering only). It
    accepts structurally valid 2.0 bundles without the v2.2
    duration/window/coordinate/cost-unit fields and never backfills,
    recalculates duration, recomputes scores/flags, changes bundle members
    or current pointers, compares as a fresh decision input, or publishes.

    compat_22=True validates a historical schema 2.2 bundle for the
    dedicated read-only compatibility path (summary rendering only). It
    keeps the v2.2 `communities` shape (legacy Run B `validate_community`)
    and the v2.2 venue-phase invariant that communities stay empty. It
    never receives the v2.6 local-community projection and is never a
    current-write set.

    compat_23=True validates a historical schema 2.3 bundle for the
    dedicated read-only compatibility path (summary rendering only). It
    keeps the v2.6 `validate_local_community` communities shape (Run A
    research collection with the honest-search empty rule) but validates
    calendar records with the legacy 2.3 validator (old shape without
    `kind`, former relevance enum). It is never a current-write set and a
    2.3 bundle is never silently classified or rewritten as 2.4.

    The default path validates the current schema (2.4) for new writes:
    calendar records require `kind` plus the final relevance enum and
    cross-field rules, `communities` uses the v2.6 `validate_local_community`
    shape, Run A venue-phase bundles require speakers/trusted_contacts/
    co_host_candidates empty with communities as a validated array (empty
    only after an honest completed search, represented by an explicit
    community research question in open_questions), and speaker-phase
    bundles carry the Run A communities unchanged.
    """
    errors = []
    if not isinstance(entry, dict):
        return [("", "type", "expected object, got {}".format(type(entry).__name__))]

    schema_version = entry.get("schema_version")
    if legacy:
        if schema_version not in LEGACY_SCHEMA_VERSIONS:
            errors.append(("schema_version", "legacy",
                           "legacy validation accepts schema versions {} only, got {!r}".format(
                               sorted(LEGACY_SCHEMA_VERSIONS), schema_version)))
        allowed = {
            "schema_version", "city_slug", "city_name", "country", "target_date",
            "date_window", "target_attendance", "currency", "currency_assumptions",
            "generated_at", "calendar_conflicts", "venues",
            "venue_leads_needing_verification", "speakers", "communities",
            "trusted_contacts", "co_host_candidates", "open_questions",
            "recommendation", "sources",
        }
    elif compat_20:
        if schema_version != "2.0":
            errors.append(("schema_version", "compat_20",
                           "compatibility validation accepts schema version '2.0' "
                           "only, got {!r}".format(schema_version)))
        allowed = {
            "schema_version", "workflow_phase", "budget_usd",
            "city_slug", "city_name", "country", "target_date",
            "date_window", "target_attendance", "currency", "currency_assumptions",
            "generated_at", "calendar_conflicts", "venues",
            "shortlist_ready_venues", "venue_leads_needing_verification",
            "venue_bundle_reference", "trusted_venue_matches",
            "speakers", "communities", "trusted_contacts", "co_host_candidates",
            "open_questions", "recommendation", "sources",
        }
    elif compat_22:
        if schema_version != "2.2":
            errors.append(("schema_version", "compat_22",
                           "compatibility validation accepts schema version '2.2' "
                           "only, got {!r}".format(schema_version)))
        allowed = {
            "schema_version", "workflow_phase", "budget_usd", "event_duration_hours",
            "city_slug", "city_name", "country", "target_date",
            "date_window", "target_attendance", "currency", "currency_assumptions",
            "generated_at", "calendar_conflicts", "venues",
            "shortlist_ready_venues", "venue_leads_needing_verification",
            "venue_bundle_reference", "trusted_venue_matches",
            "speakers", "communities", "trusted_contacts", "co_host_candidates",
            "open_questions", "recommendation", "sources",
        }
    elif compat_23:
        if schema_version != "2.3":
            errors.append(("schema_version", "compat_23",
                           "compatibility validation accepts schema version '2.3' "
                           "only, got {!r}".format(schema_version)))
        allowed = {
            "schema_version", "workflow_phase", "budget_usd", "event_duration_hours",
            "city_slug", "city_name", "country", "target_date",
            "date_window", "target_attendance", "currency", "currency_assumptions",
            "generated_at", "calendar_conflicts", "venues",
            "shortlist_ready_venues", "venue_leads_needing_verification",
            "venue_bundle_reference", "trusted_venue_matches",
            "speakers", "communities", "trusted_contacts", "co_host_candidates",
            "open_questions", "recommendation", "sources",
        }
    else:
        if schema_version != SCHEMA_VERSION:
            errors.append(("schema_version", "version",
                           "expected schema version {!r}, got {!r}; v1 bundles require "
                           "--legacy, v2.0/2.2/2.3 bundles require their read-only "
                           "compatibility path".format(SCHEMA_VERSION, schema_version)))
        allowed = {
            "schema_version", "workflow_phase", "budget_usd", "event_duration_hours",
            "city_slug", "city_name", "country", "target_date",
            "date_window", "target_attendance", "currency", "currency_assumptions",
            "generated_at", "calendar_conflicts", "venues",
            "shortlist_ready_venues", "venue_leads_needing_verification",
            "venue_bundle_reference", "trusted_venue_matches",
            "speakers", "communities", "trusted_contacts", "co_host_candidates",
            "open_questions", "recommendation", "sources", "calendar_context",
        }
    errors.extend(_reject_unknown_keys(entry, allowed, ""))

    checks = [
        ("city_slug", lambda v: _check_nonempty_str(v, "city slug")),
        ("city_name", lambda v: _check_nonempty_str(v, "city name")),
        ("country", lambda v: _check_nonempty_str(v, "country")),
        ("target_date", lambda v: None if v is None else _check_iso_date(v)),
        ("date_window", lambda v: None if v is None else _check_nonempty_str(v, "date window")),
        ("target_attendance", lambda v: _check_int(v, minimum=1)),
        ("currency", lambda v: _check_nonempty_str(v, "currency code")),
        ("currency_assumptions", lambda v: _check_str_list(v, allow_empty=True, label="currency assumptions")),
        ("generated_at", lambda v: _check_nonempty_str(v, "generated_at")),
        ("open_questions", lambda v: _check_str_list(v, allow_empty=True, label="open questions")),
    ]
    if not legacy:
        checks += [
            ("workflow_phase", lambda v: _check_enum(v, WORKFLOW_PHASES, "workflow_phase")),
            ("budget_usd", lambda v: check_positive_number(v, "budget_usd")),
        ]
    if not legacy and not compat_20:
        checks.append(("event_duration_hours",
                       lambda v: check_event_duration(v)))
    for field, checker in checks:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        msg = checker(entry[field])
        if msg:
            errors.append((field, "type", msg))

    # Nested validated collections.
    if legacy:
        collection_specs = [
            ("calendar_conflicts", validate_calendar_conflict),
            ("venues", validate_venue_v1),
            ("venue_leads_needing_verification", validate_venue_v1),
            ("speakers", validate_speaker),
            ("communities", validate_community),
            ("trusted_contacts", validate_trusted_contact),
            ("co_host_candidates", validate_co_host_candidate),
        ]
    elif compat_20:
        collection_specs = [
            # Historical 2.0 calendar records carry the old shape (no kind,
            # former relevance enum); the current 2.4 validator must not be
            # applied to frozen artifacts.
            ("calendar_conflicts", _validate_calendar_conflict_23),
            ("venues", lambda e: validate_venue(e, allow_script_fields=True, v20=True)),
            ("shortlist_ready_venues",
             lambda e: validate_venue(e, allow_script_fields=True, v20=True)),
            ("venue_leads_needing_verification",
             lambda e: validate_venue(e, allow_script_fields=True, v20=True)),
            ("speakers", validate_speaker),
            ("communities", validate_community),
            ("trusted_contacts", validate_trusted_contact),
            ("co_host_candidates", validate_co_host_candidate),
        ]
    elif compat_22:
        collection_specs = [
            ("calendar_conflicts", _validate_calendar_conflict_23),
            ("venues", lambda e: validate_venue(e, allow_script_fields=True)),
            ("shortlist_ready_venues",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("venue_leads_needing_verification",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("speakers", validate_speaker),
            # The v2.2 read-only path keeps the legacy Run B community
            # shape; it never receives the v2.6 local-community projection.
            ("communities", validate_community),
            ("trusted_contacts", validate_trusted_contact),
            ("co_host_candidates", validate_co_host_candidate),
        ]
    elif compat_23:
        collection_specs = [
            # Read-only 2.3 keeps its old calendar shape (no kind); the
            # kind split is a 2.4-only current-write contract.
            ("calendar_conflicts", _validate_calendar_conflict_23),
            ("venues", lambda e: validate_venue(e, allow_script_fields=True)),
            ("shortlist_ready_venues",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("venue_leads_needing_verification",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("speakers", validate_speaker),
            # Schema 2.3 current-write used the v2.6 local-community shape
            # in every phase (Run A research input; Run B carry-forward).
            ("communities", validate_local_community),
            ("trusted_contacts", validate_trusted_contact),
            ("co_host_candidates", validate_co_host_candidate),
        ]
    else:
        collection_specs = [
            ("calendar_conflicts", validate_calendar_conflict),
            ("venues", lambda e: validate_venue(e, allow_script_fields=True)),
            ("shortlist_ready_venues",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("venue_leads_needing_verification",
             lambda e: validate_venue(e, allow_script_fields=True)),
            ("speakers", validate_speaker),
            # Schema 2.3 current-write: communities use the v2.6
            # local-community shape in every phase (Run A research input;
            # Run B carries it forward unchanged).
            ("communities", validate_local_community),
            ("trusted_contacts", validate_trusted_contact),
            ("co_host_candidates", validate_co_host_candidate),
        ]
    for field, validator in collection_specs:
        if field not in entry:
            errors.append((field, "required", "missing required field"))
            continue
        if not isinstance(entry[field], list):
            errors.append((field, "type", "expected array"))
            continue
        for i, item in enumerate(entry[field]):
            for path, rule, msg in validator(item):
                errors.append(("{0}[{1}].{2}".format(field, i, path) if path
                               else "{0}[{1}]".format(field, i), rule, msg))

    # Script-owned tier pairing: `venues` holds only eligible records,
    # `shortlist_ready_venues` only shortlist-ready records, and
    # `venue_leads_needing_verification` only lead records.
    if not legacy:
        for field, tier in (
            ("venues", "eligible"),
            ("shortlist_ready_venues", "shortlist_ready"),
            ("venue_leads_needing_verification", "lead"),
        ):
            for i, item in enumerate(entry.get(field) or []):
                if isinstance(item, dict) and item.get("venue_tier") != tier:
                    errors.append((
                        "{}[{}].venue_tier".format(field, i), "tier_mismatch",
                        "venue in {} must have venue_tier {!r}, got {!r}".format(
                            field, tier, item.get("venue_tier"))))

    # v2.2 bundle-level duration-aware checks (current schema only; a 2.0
    # compatibility bundle is never backfilled or recomputed):
    # - `estimated_from_rate` venues must use hours equal to the selected
    #   duration (the memo's "hours equal selected duration" contract).
    # - A closing time before the selected event end is valid only with
    #   evidenced non-support (`cannot_to_5`); a support claim that would
    #   require closing before the event end is rejected (the venue-level
    #   validator already rejects `allows_to_5` before 17:00 and
    #   `allows_to_6` before 18:00).
    if not legacy and not compat_20:
        duration = entry.get("event_duration_hours")
        if duration in EVENT_DURATION_HOURS:
            end_time = duration_end_time(duration)
            for field in ("venues", "shortlist_ready_venues",
                          "venue_leads_needing_verification"):
                for i, item in enumerate(entry.get(field) or []):
                    if not isinstance(item, dict):
                        continue
                    prefix = "{}[{}]".format(field, i)
                    if item.get("cost_basis") == "estimated_from_rate":
                        hours = item.get("estimated_hours")
                        if hours != duration:
                            errors.append((
                                prefix + ".estimated_hours", "duration",
                                "estimated_from_rate estimated_hours {!r} must equal "
                                "the selected event_duration_hours {!r}".format(
                                    hours, duration)))
                    closing = item.get("closing_time")
                    window_status = item.get("event_window_status")
                    if closing is not None and _compare_times(closing, end_time) < 0:
                        if window_status not in ("cannot_to_5", "unknown"):
                            errors.append((
                                prefix + ".closing_time", "window_contradiction",
                                "closing_time {} is before the selected event end "
                                "{}; a before-end closing time is valid only with "
                                "evidenced non-support (cannot_to_5) or unknown "
                                "status".format(closing, end_time)))

    # One-city contract: every city-scoped nested record must belong to the
    # bundle city. A mismatched nested slug means research from another city
    # leaked into this decision bundle.
    expected_slug = entry.get("city_slug")
    if expected_slug is not None:
        for field, _ in collection_specs:
            items = entry.get(field)
            if not isinstance(items, list):
                continue
            for i, item in enumerate(items):
                if not isinstance(item, dict):
                    continue  # shape errors are already reported
                slug = item.get("city_slug")
                if slug != expected_slug:
                    errors.append((
                        "{}[{}].city_slug".format(field, i), "city_mismatch",
                        "nested record city_slug {!r} does not match bundle "
                        "city_slug {!r}".format(slug, expected_slug)))

    # Phase-specific bundle invariants.
    if not legacy:
        if entry.get("workflow_phase") == "speaker":
            vbr = entry.get("venue_bundle_reference")
            if not isinstance(vbr, dict):
                errors.append(("venue_bundle_reference", "required",
                               "speaker-phase bundle requires a venue_bundle_reference"))
            else:
                for field in ("schema_version", "city_slug", "selected_venue_name"):
                    if not vbr.get(field):
                        errors.append(("venue_bundle_reference." + field, "required",
                                       "missing required field"))
                for key in vbr:
                    if key not in ("schema_version", "city_slug", "selected_venue_name"):
                        errors.append(("venue_bundle_reference." + key, "unknown_key",
                                       "rejected unknown key"))
                # New-2 referential integrity (v2.11): the reference must
                # point back at the same city and the same selected venue
                # as the recommendation it continues from. Both values
                # already exist, so a mismatch is internally contradictory
                # and is a hard error on every validate_city_bundle path,
                # including compat read-only rendering; a historical
                # violation surfaces through the data workflow rather than
                # being silently accepted. Comparisons run only when both
                # sides are present — missing values are reported as
                # required errors above/elsewhere, never as mismatches.
                if (expected_slug and vbr.get("city_slug")
                        and vbr["city_slug"] != expected_slug):
                    errors.append((
                        "venue_bundle_reference.city_slug", "city_mismatch",
                        "venue_bundle_reference.city_slug {!r} does not match "
                        "bundle city_slug {!r}".format(
                            vbr["city_slug"], expected_slug)))
                rec_obj = entry.get("recommendation")
                rec_selected = (rec_obj.get("selected_venue")
                                if isinstance(rec_obj, dict) else None)
                if (vbr.get("selected_venue_name") and rec_selected
                        and vbr["selected_venue_name"] != rec_selected):
                    errors.append((
                        "venue_bundle_reference.selected_venue_name",
                        "reference_mismatch",
                        "venue_bundle_reference.selected_venue_name {!r} does "
                        "not match recommendation.selected_venue {!r}".format(
                            vbr["selected_venue_name"], rec_selected)))
        elif entry.get("venue_bundle_reference") is not None:
            errors.append(("venue_bundle_reference", "phase",
                           "venue-phase bundle must not set venue_bundle_reference"))
        if entry.get("workflow_phase") == "venue":
            if compat_20 or compat_22:
                # Historical read-only paths keep the old invariant:
                # communities are deferred to Run B and must be empty.
                for field in ("speakers", "communities", "trusted_contacts",
                              "co_host_candidates"):
                    if entry.get(field):
                        errors.append((field, "phase",
                                       "venue-phase bundle requires an "
                                       "empty {} array (deferred to Run B)".format(field)))
            else:
                # Schema 2.3 Run A: speakers/trusted contacts/co-host
                # candidates stay deferred to Run B, but communities are a
                # validated Run A research collection. An empty collection
                # is allowed only after an honest completed search, which
                # must be represented by an explicit community research
                # question in open_questions — never "deferred to Run B".
                for field in ("speakers", "trusted_contacts",
                              "co_host_candidates"):
                    if entry.get(field):
                        errors.append((field, "phase",
                                       "venue-phase bundle requires an empty "
                                       "{} array (deferred to Run B)".format(field)))
                if not entry.get("communities"):
                    if not any(re.search(r"community", q, re.IGNORECASE)
                               for q in (entry.get("open_questions") or [])):
                        errors.append(
                            ("communities", "community_search",
                             "an empty communities array requires an explicit "
                             "community-research question in open_questions "
                             "(an honest completed search, never 'deferred to "
                             "Run B')"))

    # Trusted venue seeds (optional discovery provenance list).
    if "trusted_venue_matches" in entry and entry["trusted_venue_matches"] is not None:
        if not isinstance(entry["trusted_venue_matches"], list):
            errors.append(("trusted_venue_matches", "type", "expected array"))
        else:
            seen_match_ids = set()
            for i, match in enumerate(entry["trusted_venue_matches"]):
                if not isinstance(match, dict):
                    errors.append(("trusted_venue_matches[{}]".format(i), "type",
                                   "expected object"))
                    continue
                for field in ("id", "venue_name", "city_slug", "url"):
                    if not match.get(field):
                        errors.append(("trusted_venue_matches[{0}].{1}".format(i, field),
                                       "required", "missing required field"))
                # New-2 referential integrity (v2.11): ids must be unique
                # within the collection. Report each duplicate after the
                # first at its exact .id path with a deterministic
                # duplicate_id error; the first occurrence stays clean.
                match_id = match.get("id")
                if isinstance(match_id, str) and match_id:
                    if match_id in seen_match_ids:
                        errors.append((
                            "trusted_venue_matches[{}].id".format(i),
                            "duplicate_id",
                            "duplicate trusted venue match id {!r}".format(match_id)))
                    else:
                        seen_match_ids.add(match_id)
                if match.get("url") and not str(match["url"]).startswith(URL_PREFIXES):
                    errors.append(("trusted_venue_matches[{}].url".format(i), "url",
                                   "expected http:// or https:// URL"))
                prov = match.get("provenance")
                if not isinstance(prov, dict):
                    errors.append(("trusted_venue_matches[{}].provenance".format(i),
                                   "required", "missing required provenance object"))
                else:
                    for field in ("source", "accessed_on"):
                        if not prov.get(field):
                            errors.append(("trusted_venue_matches[{0}].provenance.{1}"
                                           .format(i, field), "required",
                                           "missing required field"))
                for key in match:
                    if key not in ("id", "venue_name", "city_slug", "city_name",
                                   "platform", "url", "status",
                                   "capacity_comfortable", "estimated_cost_usd",
                                   "notes", "provenance"):
                        errors.append(("trusted_venue_matches[{}].{}".format(i, key),
                                       "unknown_key", "rejected unknown key"))
                # Numeric seed facts use the same finite-number contract as
                # venue research input (null stays unknown, never NaN/Inf).
                cap = match.get("capacity_comfortable")
                if cap is not None:
                    msg = _check_int(cap, minimum=0)
                    if msg:
                        errors.append(("trusted_venue_matches[{0}].capacity_comfortable"
                                       .format(i), "type", msg))
                seed_cost = match.get("estimated_cost_usd")
                if seed_cost is not None:
                    msg = _check_number(seed_cost, minimum=0)
                    if msg:
                        errors.append(("trusted_venue_matches[{0}].estimated_cost_usd"
                                       .format(i), "type", msg))

    # Recommendation object.
    if "recommendation" not in entry:
        errors.append(("recommendation", "required", "missing required field"))
    elif not isinstance(entry["recommendation"], dict):
        errors.append(("recommendation", "type", "expected object"))
    else:
        rec = entry["recommendation"]
        for field in ("selected_venue", "rationale"):
            if field not in rec:
                errors.append(("recommendation." + field, "required", "missing required field"))
            elif rec[field] is not None and not isinstance(rec[field], str):
                errors.append(("recommendation." + field, "type", "expected string or null"))
        if "unresolved_checks" not in rec:
            errors.append(("recommendation.unresolved_checks", "required", "missing required field"))
        else:
            msg = _check_str_list(rec["unresolved_checks"], allow_empty=True)
            if msg:
                errors.append(("recommendation.unresolved_checks", "type", msg))
        for key in rec:
            if key not in ("selected_venue", "rationale", "unresolved_checks"):
                errors.append(("recommendation." + key, "unknown_key", "rejected unknown key"))
        if rec.get("selected_venue") is not None:
            if legacy:
                venues = entry.get("venues") or []
                if not any(v.get("name") == rec["selected_venue"] for v in venues):
                    errors.append(
                        ("recommendation.selected_venue", "anti_fabrication",
                         "selected venue must appear in the venues collection")
                    )
            else:
                selectable = [
                    v.get("name")
                    for v in (entry.get("venues") or [])
                    + (entry.get("shortlist_ready_venues") or [])
                ]
                if rec["selected_venue"] not in selectable:
                    errors.append(
                        ("recommendation.selected_venue", "anti_fabrication",
                         "selected venue must appear in venues or shortlist_ready_venues; "
                         "lead venues are never selectable")
                    )
        elif not legacy and entry.get("workflow_phase") == "speaker":
            errors.append(("recommendation.selected_venue", "required",
                           "speaker-phase bundle requires a selected venue"))

    # Source manifest.
    if "sources" not in entry:
        errors.append(("sources", "required", "missing required field"))
    elif not isinstance(entry["sources"], list):
        errors.append(("sources", "type", "expected array"))
    else:
        for i, src in enumerate(entry["sources"]):
            if not isinstance(src, dict):
                errors.append(("sources[{}]".format(i), "type", "expected object"))
                continue
            if "url" not in src:
                errors.append(("sources[{}].url".format(i), "required", "missing required field"))
            else:
                msg = _check_url(src["url"])
                if msg:
                    errors.append(("sources[{}].url".format(i), "url", msg))
            for field, checker in (
                ("title", lambda v: None if v is None else _check_nonempty_str(v, "title")),
                ("accessed_on", lambda v: None if v is None else _check_iso_date(v)),
            ):
                if field in src:
                    msg = checker(src[field])
                    if msg:
                        errors.append(("sources[{0}].{1}".format(i, field), "type", msg))
            for key in src:
                if key not in ("url", "title", "accessed_on"):
                    errors.append(("sources[{}].{}".format(i, key), "unknown_key", "rejected unknown key"))

    # v2.21 optional block: current 2.4 writes only; old readers reject it.
    if "calendar_context" in entry and not (legacy or compat_20 or compat_22 or compat_23):
        errors.extend(validate_calendar_context(entry["calendar_context"], entry.get("date_window"),
                                                entry.get("target_date"), entry.get("city_slug")))

    return errors


# ---------------------------------------------------------------------------
# P2 R2 (v2.11): pure warning collection for coverage-window guardrails.
#
# Warning records use the same deterministic (path, rule, message) shape
# as errors but are informational: they never change validation success,
# never change the errors-only return contract of `validate_city_bundle`,
# and never produce a warning-only exit code. The schema-2.4 `city_bundle`
# CLI path invokes `collect_r2_warnings` explicitly AFTER structural
# validation; legacy/compat read-only paths and `generate_summary.py`
# never invoke it and emit no warnings. In-process current-write callers
# (bundle_assembler Run A / Run B) invoke the same helpers; see P2-2.
# ---------------------------------------------------------------------------


def parse_date_window_first_range(value):
    """Strict first-range date-window parser shared by warning collection
    and future error promotion.

    Accepts only a string that begins at byte 0 with
    `YYYY-MM-DD to YYYY-MM-DD` or `YYYY-MM-DD through YYYY-MM-DD`,
    validates both ISO dates with the real-calendar-date validator, and
    requires the start date to be on or before the end date. This
    ordering check is an intentional warning-only strengthening beyond
    P1's `_title_quarter`, which derives a quarter from the second date
    and does not enforce ordering. Trailing text is permitted and
    ignored (first range only).

    Returns a (start_date, end_date) tuple of `datetime.date` objects on
    success, or None when the value is null, not a string, or not a
    parseable range. `None` is the explicit compatibility case: it
    produces no R2 range warning (P1 handles it with the exact
    `target_date` fallback).
    """
    if not isinstance(value, str):
        return None
    match = DATE_WINDOW_FIRST_RANGE_RE.match(value)
    if not match:
        return None
    start_text, end_text = match.group(1), match.group(2)
    try:
        start = datetime.strptime(start_text, "%Y-%m-%d")
        end = datetime.strptime(end_text, "%Y-%m-%d")
    except ValueError:
        return None
    if start > end:
        return None
    return (start.date(), end.date())


def collect_r2_warnings(entry):
    """Collect deterministic R2 coverage-window warnings for a city bundle.

    Pure and object-only: accepts a bundle object directly, reads no
    files, fetches no data, and never changes validation success.
    Returns a list of (path, rule, message) warning triples in stable
    sorted order (empty when nothing to report).

    Rules (schema 2.4, v2.11 warning-first):
    - `date_window_range` at `date_window`: a non-null `date_window`
      that is not a strict first range (`YYYY-MM-DD to|through
      YYYY-MM-DD`, real dates, start <= end) produces exactly one
      warning. Parse failure never adds calendar endpoint warnings
      (no noisy derivative warnings).
    - `calendar_outside_date_window` at the exact endpoint path: for a
      parseable window, every non-null `calendar_conflicts[i].start_date`
      or `end_date` outside the inclusive range produces one warning.
      A one-day event with `end_date: null` checks only `start_date`.
    - `null` `date_window` produces no range warning (explicit
      compatibility case).

    Structural shape problems (non-dict bundle, non-list calendar
    collection, non-dict records, malformed endpoint dates) are already
    reported by `validate_city_bundle` and never crash this collector.
    """
    warnings = []
    if not isinstance(entry, dict):
        return warnings
    window = entry.get("date_window")
    if window is None:
        return warnings
    parsed = parse_date_window_first_range(window)
    if parsed is None:
        warnings.append((
            "date_window", "date_window_range",
            "date_window {!r} is not a strict first range; expected "
            "'YYYY-MM-DD to YYYY-MM-DD' or 'YYYY-MM-DD through "
            "YYYY-MM-DD' with real ISO dates and start on or before "
            "end".format(window)))
        return warnings
    start, end = parsed
    conflicts = entry.get("calendar_conflicts")
    if not isinstance(conflicts, list):
        return warnings
    for i, record in enumerate(conflicts):
        if not isinstance(record, dict):
            continue  # shape errors are reported by validate_city_bundle
        for field in ("start_date", "end_date"):
            value = record.get(field)
            if value is None:
                continue
            try:
                day = datetime.strptime(value, "%Y-%m-%d").date()
            except (TypeError, ValueError):
                continue  # date errors are reported by validate_city_bundle
            if day < start or day > end:
                warnings.append((
                    "calendar_conflicts[{}].{}".format(i, field),
                    "calendar_outside_date_window",
                    "{} {} is outside the inclusive date_window {} through "
                    "{}".format(field, value, start.isoformat(),
                                end.isoformat())))
    return sorted(warnings, key=lambda w: (w[0], w[1], w[2]))


def collect_r5_warnings(registry_record, parsed_range=None):
    """Collect deterministic R5 date-window-note drift warnings.

    Pure and object-only: accepts a registry record (a cities.json stub
    object) and an optional parsed city-input range directly, reads no
    files, fetches no data, and never changes validation success.
    Returns a list of (path, rule, message) warning triples in stable
    sorted order (empty when nothing to report).

    Rules (schema 2.4, v2.11 warning-first):
    - Extract only strings matching `YYYY-MM-DD` from the record's
      `date_window_note` using the existing non-anchored ISO-date
      regex. Prose such as "Sep-Oct 2026" is never parsed, and the note
      is not required to repeat both range endpoints.
    - Validate each extracted token as a real calendar date before
      comparing. Invalid ISO-looking fragments (for example
      `2026-02-30`) are not parseable dates and never become a
      semantic-language parser.
    - `date_window_note_no_iso_date` at `date_window_note`: emitted
      when no parseable ISO date exists in the note.
    - `date_window_note_outside_date_window` at `date_window_note`:
      emitted for every parseable note date outside the paired
      inclusive city-input range.
    - When `parsed_range` is None (null or unparseable paired
      `date_window`), the outside-window comparison is skipped; the
      no-ISO check still applies. This preserves P1's null-window
      fallback while keeping R5 useful.

    A missing registry record is handled by the caller (no R5 warning
    is produced because there is no note to validate); a non-dict
    record here returns no warnings.
    """
    warnings = []
    if not isinstance(registry_record, dict):
        return warnings
    note = registry_record.get("date_window_note")
    if not isinstance(note, str) or not note:
        # No note content means no parseable ISO date exists; the rule is
        # "warn on no parseable token", so an empty/missing/non-string
        # note still emits the no-ISO warning (never a semantic parser).
        warnings.append((
            "date_window_note", "date_window_note_no_iso_date",
            "date_window_note has no parseable ISO date: {!r}".format(note)))
        return warnings
    parsed_dates = []
    for match in ISO_DATE_ANYWHERE_RE.finditer(note):
        token = match.group(0)
        try:
            parsed_dates.append(datetime.strptime(token, "%Y-%m-%d").date())
        except ValueError:
            continue  # ISO-looking fragment that is not a real date
    if not parsed_dates:
        warnings.append((
            "date_window_note", "date_window_note_no_iso_date",
            "date_window_note has no parseable ISO date: {!r}".format(note)))
        return warnings
    if parsed_range is None:
        return warnings
    start, end = parsed_range
    for day in parsed_dates:
        if day < start or day > end:
            warnings.append((
                "date_window_note", "date_window_note_outside_date_window",
                "note date {} is outside the paired inclusive city-input "
                "date_window {} through {}".format(
                    day.isoformat(), start.isoformat(), end.isoformat())))
    return sorted(warnings, key=lambda w: (w[0], w[1], w[2]))


# ---------------------------------------------------------------------------
# Run B (v2.16) speaker/cohost research — object-root kind.
# Research-only sidecar: validates speakers.raw.json against the explicitly
# supplied Run A communities collection (never the run_a_sources.communities
# path string, which is never dereferenced or trusted) and produces
# deterministic sorted errors. All user-visible wording is pinned by plan v2
# plus the P3-1 structural/type additions; no unpinned wording is emitted.
# ---------------------------------------------------------------------------

SPEAKER_RESEARCH_SCHEMA = "speakers.raw.json@1"
SPEAKER_SHORTLIST_SCHEMA = "speakers.shortlist.json@1"
SPEAKER_RESEARCH_SOURCE_POOLS = [
    "past_deai_day", "numerai_ecosystem", "run_a_community", "local_web",
]
SPEAKER_TOPICS = ["ai", "web3", "ml", "decentralized_ai"]
SPEAKER_FORMATS = ["talk", "workshop", "demo", "lightning"]
SPEAKER_ATTENDANCE_MODES = [
    "local", "self_funded_travel", "unknown", "remote_only",
]
SPEAKER_TIERS = ["shortlist", "watchlist", "rejected"]
SPEAKER_REJECT_REASONS = [
    "no-artifact", "marketing-only", "unverifiable-identity",
    "private-only-evidence", "remote-only",
]
SPEAKER_AFFILIATION_TYPES = [
    "participant", "coe", "signals", "forum_contributor", "past_speaker",
]
SPEAKER_EVIDENCE_SOURCE_TYPES = [
    "luma_event_page", "github_repo", "huggingface_model", "forum_post",
    "leaderboard_page", "community_page", "conference_speaker_page",
    "talk_recording", "project_page", "official_document",
    "other_public_page",
]
SPEAKER_CONTACT_ROUTE_TYPES = ["public_email", "community_channel"]
# Exactly five integer score components: (name, maximum). Sum is 100.
SPEAKER_SCORE_COMPONENTS = [
    ("artifact_depth", 30),
    ("relevance", 25),
    ("format_fit", 15),
    ("numerai_affinity", 15),
    ("community_embeddedness", 15),
]
SPEAKER_SHORTLIST_MIN_SCORE = 70
SPEAKER_SHORTLIST_CAP = 8

# People-search / email-aggregator / social / login-gated source blocklist.
# docs/run_b.md is the authoritative, integrity-locked list; the seed comes
# from plan v2 and is extended here without weakening. The guard rejects the
# exact hostname or any subdomain.
SPEAKER_BLOCKED_SOURCE_DOMAINS = (
    # People-search / email-aggregator (plan v2 seed).
    "radaris.com", "spokeo.com", "whitepages.com", "truepeoplesearch.com",
    "fastpeoplesearch.com", "beenverified.com", "pipl.com", "hunter.io",
    "apollo.io", "rocketreach.co", "zoominfo.com", "skrapp.io",
    "contactout.com", "email-format.com", "anybirthday.com", "peekyou.com",
    # People-search / email-aggregator (documented extension; see docs/run_b.md).
    "intelius.com", "mylife.com", "peoplefinders.com", "zabasearch.com",
    "ussearch.com", "thatsthem.com", "searchpeoplefree.com",
    "advancedbackgroundchecks.com", "freepeoplesearch.com",
    "publicrecordsnow.com", "cubib.com", "nuwber.com", "findpeoplesearch.com",
    "familytreenow.com", "voilanorbert.com", "anymailfinder.com",
    "findymail.com", "dropcontact.io", "snov.io", "leadmagic.io",
    "clearbit.com",
    # Social networks (plan v2 seed).
    "linkedin.com", "facebook.com", "instagram.com", "tiktok.com",
    "threads.net", "twitter.com", "x.com",
)

# Login-gated, invite-only, or member-only route markers. Conservative
# reject-not-guess posture: a URL containing any marker is rejected rather
# than guessed safe.
SPEAKER_LOGIN_GATED_MARKERS = (
    "/login", "/signin", "/sign-in", "/sign_up", "/signup", "/auth",
    "member", "private", "discord.gg", "discord.com/invite",
    "discordapp.com/invite", "join.slack.com", "slack.com/archives",
    "slack.com/app_redirect",
)


def _run_b_blocked_source(url):
    """Return True when url is not an allowed public Run B source.

    Applies the strict HTTP(S) rule, the blocklist (exact hostname or any
    subdomain), and the login-gated/member-only/invite route markers.
    Conservative reject-not-guess posture: anything uncertain is rejected.
    """
    if _check_url(url):
        return True
    lowered = url.lower()
    rest = lowered
    scheme_end = rest.find("://")
    if scheme_end == -1:
        return True
    rest = rest[scheme_end + 3:]
    for marker in ("/", "?", "#"):
        idx = rest.find(marker)
        if idx != -1:
            rest = rest[:idx]
            break
    if "@" in rest:
        rest = rest.rsplit("@", 1)[1]
    if ":" in rest:
        rest = rest.split(":", 1)[0]
    host = rest.rstrip(".")
    if not host:
        return True
    for blocked in SPEAKER_BLOCKED_SOURCE_DOMAINS:
        if host == blocked or host.endswith("." + blocked):
            return True
    for marker in SPEAKER_LOGIN_GATED_MARKERS:
        if marker in lowered:
            return True
    return False


def _run_b_communities_index(communities):
    """Return {group_name: record} from an explicitly supplied Run A
    communities collection (a list of local-community records).

    Non-dict records and records without a non-empty string group_name are
    ignored here (their shape is owned by the Run A local_community
    validator); the Run B validator only needs group-name membership,
    group-name matching, and the cohost_open flag for foreign keys.
    """
    index = {}
    for record in communities or []:
        if isinstance(record, dict) \
                and isinstance(record.get("group_name"), str) \
                and record["group_name"]:
            index.setdefault(record["group_name"], record)
    return index


def _run_b_check_contact_route(route, path, errors):
    """Append Run B contact_route errors for candidate/cohost records."""
    if route is None:
        return
    if not isinstance(route, dict):
        errors.append((path, "type",
                       "contact_route must be an object or null"))
        return
    for key in route:
        if key not in ("type", "source_url"):
            errors.append((path + "." + key, "unknown_key",
                           "contact_route must contain only type and source_url"))
    if "type" not in route:
        errors.append((path + ".type", "required",
                       "contact_route.type must be public_email or "
                       "community_channel"))
    elif route["type"] not in SPEAKER_CONTACT_ROUTE_TYPES:
        errors.append((path + ".type", "type",
                       "contact_route.type must be public_email or "
                       "community_channel"))
    if "source_url" not in route:
        errors.append((path + ".source_url", "required",
                       "contact_route.source_url is required"))
    elif _run_b_blocked_source(route["source_url"]):
        errors.append((path + ".source_url", "source",
                       "contact_route.source_url is not an allowed public "
                       "source"))
    elif isinstance(route["source_url"], str) \
            and not route["source_url"].startswith("https://"):
        errors.append((path + ".source_url", "scheme",
                       "contact_route.source_url must be an HTTPS URL"))
    type_text = route.get("type") if isinstance(route.get("type"), str) else ""
    url_text = route.get("source_url") \
        if isinstance(route.get("source_url"), str) else ""
    if _contact_label_has_private_data(type_text) \
            or _contact_label_has_private_data(url_text):
        errors.append((path, "privacy",
                       "contact_route must not contain contact details"))


def _run_b_check_evidence(evidence, path, errors):
    """Append Run B evidence-array errors. Returns True when the evidence
    array is a non-empty list of dicts (callers may then rely on it)."""
    if not isinstance(evidence, list) or not evidence:
        errors.append((path, "required",
                       "evidence must contain at least one item"))
        return False
    for i, item in enumerate(evidence):
        item_path = "{}[{}]".format(path, i)
        if not isinstance(item, dict):
            errors.append((item_path, "type",
                           "evidence[] must contain only allowed fields"))
            continue
        for key in item:
            if key not in ("source_url", "source_type", "observed_facts",
                           "accessed_date", "public_self_identification"):
                errors.append((item_path + "." + key, "unknown_key",
                               "evidence[] must contain only allowed fields"))
        if "source_url" not in item:
            errors.append((item_path + ".source_url", "required",
                           "evidence[].source_url is required"))
        elif _run_b_blocked_source(item["source_url"]):
            errors.append((item_path + ".source_url", "source",
                           "evidence[].source_url is not an allowed public "
                           "source"))
        if "source_type" not in item \
                or item["source_type"] not in SPEAKER_EVIDENCE_SOURCE_TYPES:
            errors.append((item_path + ".source_type", "type",
                           "evidence[].source_type is invalid"))
        if "observed_facts" not in item \
                or _check_nonempty_str(item["observed_facts"],
                                       "observed facts"):
            errors.append((item_path + ".observed_facts", "required",
                           "evidence[].observed_facts must be non-empty"))
        if "accessed_date" not in item \
                or _check_iso_date(item["accessed_date"]):
            errors.append((item_path + ".accessed_date", "date",
                           "evidence[].accessed_date must be a real ISO date"))
        if "public_self_identification" in item \
                and not isinstance(item["public_self_identification"], bool):
            errors.append((item_path + ".public_self_identification", "type",
                           "evidence[].public_self_identification must be a "
                           "boolean"))
    return True


def _run_b_self_identification_evidenced(evidence):
    """Return True when any evidence item carries the public
    self-identification marker set to true."""
    if not isinstance(evidence, list):
        return False
    for item in evidence:
        if isinstance(item, dict) \
                and item.get("public_self_identification") is True:
            return True
    return False


def _run_b_candidate_errors(candidate, index, communities_index,
                            expected_city, year, seen_ids):
    """Validate one Run B speaker candidate. Returns (errors, self_id)."""
    path = "candidates[{}]".format(index)
    errors = []
    if not isinstance(candidate, dict):
        errors.append((path, "type", "candidate must be an object"))
        return errors, False
    allowed = {
        "candidate_id", "name", "real_name", "source_pool", "community_id",
        "artifact_summary", "topics", "format_fit", "attendance_mode",
        "location_city", "numerai_affiliation", "zero_hype_fit",
        "score_breakdown", "score", "tier", "reject_reason",
        "needs_human_verify", "verify_reason", "unknowns", "contact_route",
        "evidence",
    }
    for key in candidate:
        if key not in allowed:
            errors.append((path + "." + key, "unknown_key",
                           "candidate must contain only allowed fields"))

    # candidate_id: unique, concrete <city>-<year> template.
    candidate_id = candidate.get("candidate_id")
    if expected_city is not None and year is not None:
        pattern = re.compile(
            r"^speaker-" + re.escape(expected_city) + r"-" + re.escape(year)
            + r"-\d{3}$")
        id_message = "candidate_id must match speaker-{}-{}-NNN".format(
            expected_city, year)
        if not isinstance(candidate_id, str) or not pattern.match(candidate_id):
            errors.append((path + ".candidate_id", "type", id_message))
        elif candidate_id in seen_ids:
            errors.append((path + ".candidate_id", "duplicate",
                           "duplicate candidate_id"))
        else:
            seen_ids.add(candidate_id)
    elif candidate_id is not None:
        if candidate_id in seen_ids:
            errors.append((path + ".candidate_id", "duplicate",
                           "duplicate candidate_id"))
        else:
            seen_ids.add(candidate_id)

    # name.
    if "name" not in candidate:
        errors.append((path + ".name", "required", "name is required"))
    elif not isinstance(candidate["name"], str) \
            or not candidate["name"].strip():
        errors.append((path + ".name", "type",
                       "name must be a non-empty string"))
    elif len(candidate["name"]) > 120:
        errors.append((path + ".name", "type",
                       "name must be at most 120 characters"))

    # real_name: identity boundary — never inferred from a username.
    real_name = candidate.get("real_name")
    if real_name is not None and not isinstance(real_name, str):
        errors.append((path + ".real_name", "type",
                       "real_name must be a string or null"))
    self_id = _run_b_self_identification_evidenced(candidate.get("evidence"))
    if real_name is not None and not self_id:
        errors.append((path + ".real_name", "identity",
                       "real_name requires public self-identification "
                       "evidence"))

    # source_pool / community_id.
    source_pool = candidate.get("source_pool")
    if source_pool not in SPEAKER_RESEARCH_SOURCE_POOLS:
        errors.append((path + ".source_pool", "type",
                       "source_pool must be one of past_deai_day, "
                       "numerai_ecosystem, run_a_community, local_web"))
    community_id = candidate.get("community_id")
    if source_pool == "run_a_community":
        if community_id is None:
            errors.append((path + ".community_id", "required",
                           "community_id required for run_a_community"))
        elif community_id not in communities_index:
            errors.append((path + ".community_id", "foreign_key",
                           "community_id not found in communities.raw.json"))
    elif community_id is not None:
        errors.append((path + ".community_id", "type",
                       "community_id must be null unless "
                       "source_pool=run_a_community"))

    # artifact_summary.
    if "artifact_summary" not in candidate:
        errors.append((path + ".artifact_summary", "required",
                       "artifact_summary is required"))
    elif not isinstance(candidate["artifact_summary"], str) \
            or not candidate["artifact_summary"].strip():
        errors.append((path + ".artifact_summary", "type",
                       "artifact_summary must be a non-empty string"))
    else:
        length = len(candidate["artifact_summary"])
        if length < 20 or length > 500:
            errors.append((path + ".artifact_summary", "type",
                           "artifact_summary must be 20-500 characters"))

    # topics / format_fit.
    topics = candidate.get("topics")
    if not isinstance(topics, list) or not topics:
        errors.append((path + ".topics", "required",
                       "topics must contain at least one allowed topic"))
    elif any(not isinstance(t, str) or t not in SPEAKER_TOPICS
             for t in topics) or len(set(topics)) != len(topics):
        errors.append((path + ".topics", "type",
                       "topics contains an invalid or duplicate topic"))
    format_fit = candidate.get("format_fit")
    if not isinstance(format_fit, list) \
            or any(not isinstance(f, str) or f not in SPEAKER_FORMATS
                   for f in format_fit) \
            or len(set(format_fit)) != len(format_fit):
        errors.append((path + ".format_fit", "type",
                       "format_fit contains an invalid or duplicate format"))

    # attendance_mode / location_city.
    attendance_mode = candidate.get("attendance_mode")
    if attendance_mode not in SPEAKER_ATTENDANCE_MODES:
        errors.append((path + ".attendance_mode", "type",
                       "attendance_mode must be local, self_funded_travel, "
                       "unknown, or remote_only"))
    location_city = candidate.get("location_city")
    if attendance_mode == "local":
        if not isinstance(location_city, str) or not location_city.strip():
            errors.append((path + ".location_city", "required",
                           "location_city required when attendance_mode=local"))
    elif location_city is not None:
        errors.append((path + ".location_city", "type",
                       "location_city must be null unless "
                       "attendance_mode=local"))

    # numerai_affiliation.
    na = candidate.get("numerai_affiliation")
    if na is not None:
        if not isinstance(na, dict):
            errors.append((path + ".numerai_affiliation", "type",
                           "numerai_affiliation must be an object or null"))
        else:
            for key in na:
                if key not in ("is_affiliated", "types", "evidence_urls",
                               "public_username"):
                    errors.append((path + ".numerai_affiliation." + key,
                                   "unknown_key",
                                   "numerai_affiliation must contain only "
                                   "allowed fields"))
            aff = na.get("is_affiliated")
            if not isinstance(aff, bool):
                errors.append((path + ".numerai_affiliation.is_affiliated",
                               "type",
                               "numerai_affiliation.is_affiliated must be a "
                               "boolean"))
            types = na.get("types")
            if types is not None:
                if not isinstance(types, list) \
                        or any(not isinstance(t, str)
                               or t not in SPEAKER_AFFILIATION_TYPES
                               for t in types):
                    errors.append((path + ".numerai_affiliation.types", "type",
                                   "numerai_affiliation.types contains an "
                                   "invalid type"))
            urls = na.get("evidence_urls")
            if aff is True:
                if not urls:
                    errors.append((path + ".numerai_affiliation", "required",
                                   "numerai_affiliation requires "
                                   "evidence_urls"))
                elif not isinstance(urls, list) \
                        or any(_run_b_blocked_source(u) for u in urls):
                    errors.append(
                        (path + ".numerai_affiliation.evidence_urls", "type",
                         "numerai_affiliation evidence_urls must be public "
                         "HTTP(S) URLs"))
            if "public_username" in na \
                    and na["public_username"] is not None \
                    and not isinstance(na["public_username"], str):
                errors.append((path + ".numerai_affiliation.public_username",
                               "type",
                               "numerai_affiliation.public_username must be "
                               "a string or null"))

    # zero_hype_fit and its rejected coupling.
    zero_hype_fit = candidate.get("zero_hype_fit")
    if not isinstance(zero_hype_fit, bool):
        errors.append((path + ".zero_hype_fit", "type",
                       "zero_hype_fit must be a boolean"))
    tier = candidate.get("tier")
    if tier not in SPEAKER_TIERS:
        errors.append((path + ".tier", "type",
                       "tier must be shortlist, watchlist, or rejected"))
    reject_reason = candidate.get("reject_reason")
    if zero_hype_fit is False and tier != "rejected":
        errors.append((path + ".zero_hype_fit", "anti_fabrication",
                       "zero_hype_fit=false requires tier=rejected"))
    if zero_hype_fit is False and reject_reason != "marketing-only":
        errors.append((path + ".zero_hype_fit", "anti_fabrication",
                       "zero_hype_fit=false requires "
                       "reject_reason=marketing-only"))
    if attendance_mode == "remote_only" \
            and (tier != "rejected" or reject_reason != "remote-only"):
        errors.append((path + ".attendance_mode", "anti_fabrication",
                       "remote_only requires tier=rejected and "
                       "reject_reason=remote-only"))

    # score / score_breakdown.
    score = candidate.get("score")
    breakdown = candidate.get("score_breakdown")
    if tier == "rejected":
        if score is not None:
            errors.append((path + ".score", "type",
                           "rejected candidate must have null score and "
                           "score_breakdown"))
        if breakdown is not None:
            errors.append((path + ".score_breakdown", "type",
                           "rejected candidate must have null score and "
                           "score_breakdown"))
    else:
        if "score" not in candidate:
            errors.append((path + ".score", "required",
                           "score required for non-rejected candidate"))
        elif isinstance(score, bool) or not isinstance(score, int) \
                or score < 0 or score > 100:
            errors.append((path + ".score", "type",
                           "score must be an integer 0-100"))
        if "score_breakdown" not in candidate:
            errors.append((path + ".score_breakdown", "required",
                           "score_breakdown required for non-rejected "
                           "candidate"))
        elif not isinstance(breakdown, dict) \
                or set(breakdown.keys()) != {name for name, _ in
                                             SPEAKER_SCORE_COMPONENTS}:
            errors.append((path + ".score_breakdown", "type",
                           "score_breakdown must contain exactly five "
                           "components"))
        else:
            total = 0
            valid_components = True
            for name, maximum in SPEAKER_SCORE_COMPONENTS:
                value = breakdown[name]
                if isinstance(value, bool) or not isinstance(value, int) \
                        or value < 0 or value > maximum:
                    errors.append(
                        (path + ".score_breakdown." + name, "type",
                         "score_breakdown.{0} out of range 0-{1}".format(
                             name, maximum)))
                    valid_components = False
                else:
                    total += value
            if valid_components and not isinstance(score, bool) \
                    and isinstance(score, int) and total != score:
                errors.append((path + ".score_breakdown", "sum",
                               "score_breakdown components must sum to "
                               "score"))

    # reject_reason nullability and enum.
    if tier == "rejected":
        if reject_reason is None:
            errors.append((path + ".reject_reason", "required",
                           "reject_reason required when tier=rejected"))
        elif reject_reason not in SPEAKER_REJECT_REASONS:
            errors.append((path + ".reject_reason", "type",
                           "reject_reason must be one of no-artifact, "
                           "marketing-only, unverifiable-identity, "
                           "private-only-evidence, remote-only"))
    elif reject_reason is not None:
        errors.append((path + ".reject_reason", "type",
                       "reject_reason must be null unless tier=rejected"))

    # needs_human_verify / verify_reason.
    needs_human_verify = candidate.get("needs_human_verify")
    if not isinstance(needs_human_verify, bool):
        errors.append((path + ".needs_human_verify", "type",
                       "needs_human_verify must be a boolean"))
    verify_reason = candidate.get("verify_reason")
    if needs_human_verify is True:
        if not isinstance(verify_reason, str) or not verify_reason.strip():
            errors.append((path + ".verify_reason", "required",
                           "verify_reason required when "
                           "needs_human_verify=true"))
    elif verify_reason is not None:
        errors.append((path + ".verify_reason", "type",
                       "verify_reason must be null when "
                       "needs_human_verify=false"))

    # unknowns.
    unknowns = candidate.get("unknowns")
    if not isinstance(unknowns, list) \
            or any(not isinstance(u, str) or not u.strip() for u in unknowns):
        errors.append((path + ".unknowns", "type",
                       "unknowns entries must be non-empty strings"))

    # contact_route / evidence.
    _run_b_check_contact_route(candidate.get("contact_route"),
                               path + ".contact_route", errors)
    _run_b_check_evidence(candidate.get("evidence"), path + ".evidence",
                          errors)
    return errors, self_id


def _run_b_cohost_errors(cohost, index, communities_index, expected_city,
                         year, seen_ids, candidate_ids):
    """Validate one Run B cohost candidate."""
    path = "cohost_candidates[{}]".format(index)
    errors = []
    if not isinstance(cohost, dict):
        errors.append((path, "type", "cohost must be an object"))
        return errors
    allowed = {
        "cohost_id", "community_id", "community_name", "cohost_open",
        "organizer", "contact_route", "needs_human_verify", "verify_reason",
        "unknowns", "linked_speaker_candidate_id", "evidence",
    }
    for key in cohost:
        if key not in allowed:
            errors.append((path + "." + key, "unknown_key",
                           "cohost must contain only allowed fields"))

    # cohost_id: unique, concrete <city>-<year> template.
    cohost_id = cohost.get("cohost_id")
    if expected_city is not None and year is not None:
        pattern = re.compile(
            r"^cohost-" + re.escape(expected_city) + r"-" + re.escape(year)
            + r"-\d{3}$")
        id_message = "cohost_id must match cohost-{}-{}-NNN".format(
            expected_city, year)
        if not isinstance(cohost_id, str) or not pattern.match(cohost_id):
            errors.append((path + ".cohost_id", "type", id_message))
        elif cohost_id in seen_ids:
            errors.append((path + ".cohost_id", "duplicate",
                           "duplicate cohost_id"))
        else:
            seen_ids.add(cohost_id)
    elif cohost_id is not None:
        if cohost_id in seen_ids:
            errors.append((path + ".cohost_id", "duplicate",
                           "duplicate cohost_id"))
        else:
            seen_ids.add(cohost_id)

    # community foreign keys: id exists, name matches group_name, open true.
    community_id = cohost.get("community_id")
    record = communities_index.get(community_id) \
        if community_id is not None else None
    if record is None:
        errors.append((path + ".community_id", "foreign_key",
                       "cohost community_id not found in "
                       "communities.raw.json"))
    else:
        if cohost.get("community_name") != record.get("group_name"):
            errors.append((path + ".community_name", "foreign_key",
                           "cohost community_name does not match "
                           "communities.raw.json"))
        cohost_open = cohost.get("cohost_open")
        if not isinstance(cohost_open, bool):
            errors.append((path + ".cohost_open", "type",
                           "cohost_open must be a boolean"))
        if cohost_open is not True or record.get("cohost_open") is not True:
            errors.append((path + ".cohost_open", "foreign_key",
                           "cohost_open must be true and match "
                           "communities.raw.json"))

    # organizer: null or {name, public_role, source_url}, publicly listed.
    organizer = cohost.get("organizer")
    if organizer is not None:
        if not isinstance(organizer, dict):
            errors.append((path + ".organizer", "type",
                           "cohost organizer must be null or contain only "
                           "name, public_role, source_url"))
        else:
            for key in organizer:
                if key not in ("name", "public_role", "source_url"):
                    errors.append((path + ".organizer." + key, "unknown_key",
                                   "cohost organizer must be null or contain "
                                   "only name, public_role, source_url"))
            if not isinstance(organizer.get("name"), str) \
                    or not organizer["name"].strip():
                errors.append((path + ".organizer", "type",
                               "cohost organizer must be publicly listed"))
            if not isinstance(organizer.get("public_role"), str) \
                    or not organizer["public_role"].strip():
                errors.append((path + ".organizer", "type",
                               "cohost organizer must be publicly listed"))
            if not isinstance(organizer.get("source_url"), str) \
                    or _run_b_blocked_source(organizer["source_url"]):
                errors.append((path + ".organizer", "source",
                               "cohost organizer must be publicly listed"))

    # linked speaker reference.
    linked = cohost.get("linked_speaker_candidate_id")
    if linked is not None and linked not in candidate_ids:
        errors.append((path + ".linked_speaker_candidate_id", "foreign_key",
                       "linked_speaker_candidate_id not found in candidates"))

    # Contact, verification, unknown, and evidence rules equal candidate
    # rules (shared helpers; same pinned messages).
    _run_b_check_contact_route(cohost.get("contact_route"),
                               path + ".contact_route", errors)
    needs_human_verify = cohost.get("needs_human_verify")
    if not isinstance(needs_human_verify, bool):
        errors.append((path + ".needs_human_verify", "type",
                       "needs_human_verify must be a boolean"))
    verify_reason = cohost.get("verify_reason")
    if needs_human_verify is True:
        if not isinstance(verify_reason, str) or not verify_reason.strip():
            errors.append((path + ".verify_reason", "required",
                           "verify_reason required when "
                           "needs_human_verify=true"))
    elif verify_reason is not None:
        errors.append((path + ".verify_reason", "type",
                       "verify_reason must be null when "
                       "needs_human_verify=false"))
    unknowns = cohost.get("unknowns")
    if not isinstance(unknowns, list) \
            or any(not isinstance(u, str) or not u.strip() for u in unknowns):
        errors.append((path + ".unknowns", "type",
                       "unknowns entries must be non-empty strings"))
    _run_b_check_evidence(cohost.get("evidence"), path + ".evidence", errors)
    return errors


def validate_speaker_research(data, communities=None):
    """Validate a speakers.raw.json@1 research object (Run B, v2.16).

    `communities` is the explicitly supplied Run A communities collection (a
    list of local-community records). The validator builds a group-name index
    from it for community foreign keys; it never reads or dereferences the
    `run_a_sources.communities` path string. Returns deterministic sorted
    (path, rule, message) errors.
    """
    errors = []
    if not isinstance(data, dict):
        return [("", "type", "speaker_research must be an object")]

    root_allowed = {
        "schema", "plan_event_schema_version", "city", "event_date",
        "run_a_sources", "candidates", "cohost_candidates",
    }
    for key in data:
        if key not in root_allowed:
            errors.append(("root." + key, "unknown_key",
                           "speaker_research must contain only allowed "
                           "fields"))

    if data.get("schema") != SPEAKER_RESEARCH_SCHEMA:
        errors.append(("schema", "schema",
                       "speaker_research.schema must equal "
                       "speakers.raw.json@1"))
    if data.get("plan_event_schema_version") != SCHEMA_VERSION:
        errors.append(("plan_event_schema_version", "version",
                       "plan_event_schema_version must equal 2.4"))

    city = data.get("city")
    if city is None:
        errors.append(("city", "required", "city is required"))
    elif not isinstance(city, str) or not city.strip():
        errors.append(("city", "type", "city must be a non-empty string"))
    expected_city = city if isinstance(city, str) and city.strip() else None

    event_date = data.get("event_date")
    if _check_iso_date(event_date):
        errors.append(("event_date", "date",
                       "event_date must be a real ISO date"))
    year = None
    if isinstance(event_date, str) and ISO_DATE_RE.match(event_date):
        try:
            datetime.strptime(event_date, "%Y-%m-%d")
            year = event_date[:4]
        except ValueError:
            year = None

    run_a_sources = data.get("run_a_sources")
    if run_a_sources is None:
        errors.append(("run_a_sources", "required",
                       "run_a_sources is required"))
    elif not isinstance(run_a_sources, dict):
        errors.append(("run_a_sources", "type",
                       "run_a_sources must be an object"))
    else:
        communities_path = run_a_sources.get("communities")
        if not isinstance(communities_path, str) \
                or not communities_path.strip():
            errors.append(("run_a_sources.communities", "type",
                           "run_a_sources.communities must be a non-empty "
                           "string"))

    candidates = data.get("candidates")
    if candidates is None:
        errors.append(("candidates", "required", "candidates is required"))
    elif not isinstance(candidates, list):
        errors.append(("candidates", "type", "candidates must be an array"))
    cohost_candidates = data.get("cohost_candidates")
    if cohost_candidates is None:
        errors.append(("cohost_candidates", "required",
                       "cohost_candidates is required"))
    elif not isinstance(cohost_candidates, list):
        errors.append(("cohost_candidates", "type",
                       "cohost_candidates must be an array"))

    communities_index = _run_b_communities_index(communities)

    seen_candidate_ids = set()
    candidate_ids = set()
    if isinstance(candidates, list):
        for i, candidate in enumerate(candidates):
            cand_errors, _ = _run_b_candidate_errors(
                candidate, i, communities_index, expected_city, year,
                seen_candidate_ids)
            errors.extend(cand_errors)
            if isinstance(candidate, dict) \
                    and isinstance(candidate.get("candidate_id"), str):
                candidate_ids.add(candidate["candidate_id"])

    seen_cohost_ids = set()
    if isinstance(cohost_candidates, list):
        for i, cohost in enumerate(cohost_candidates):
            errors.extend(_run_b_cohost_errors(
                cohost, i, communities_index, expected_city, year,
                seen_cohost_ids, candidate_ids))

    return sorted(errors, key=lambda e: (e[0], e[1], e[2]))


# ---------------------------------------------------------------------------
# File-level validation and CLI.
# ---------------------------------------------------------------------------

VALIDATORS = {
    "venue": lambda e: validate_venue(e, allow_script_fields=False),
    "speaker": validate_speaker,
    "community": validate_community,
    "local_community": validate_local_community,
    "calendar_conflict": validate_calendar_conflict,
    "city_bundle": validate_city_bundle,
    "speaker_research": validate_speaker_research,
    "city_store_brief": validate_city_store_brief,
    "holiday_coverage_ledger": validate_holiday_coverage_ledger,
}

ARRAY_KINDS = {"venue", "speaker", "community", "local_community",
               "calendar_conflict"}


def ledger_report_lines(ledger):
    """One pasteable line per claimed scope: the partition proof of the ledger."""
    window_start, window_end = (date.fromisoformat(v) for v in COVERAGE_LEDGER_WINDOW)
    window_days = (window_end - window_start).days + 1
    if not isinstance(ledger, dict):
        return ["ledger: not an object"]
    lines = []
    partitions = ledger_partitions(ledger)
    grades = ledger_grade_days(ledger)
    for key in sorted(partitions, key=lambda item: tuple(str(part) for part in item)):
        bucket = partitions[key]
        counts = {"attested": 0, "unknown": 0, "not_applicable": 0}
        for start, end, status in bucket["rows"]:
            if status in counts:
                counts[status] += (end - start).days + 1
        grade_counts = grades.get(key, {grade: 0 for grade in LEDGER_GRADES})
        problems = []
        if bucket["gaps"]:
            problems.append("gap=" + ",".join(_ledger_span_text(span)
                                              for span in bucket["gaps"]))
        if bucket["overlaps"]:
            problems.append("overlap=" + ",".join(_ledger_span_text(span)
                                                  for span in bucket["overlaps"]))
        if bucket["outside"]:
            problems.append("outside=" + ",".join(_ledger_span_text(span)
                                                  for span in bucket["outside"]))
        total = sum(counts.values())
        if total == window_days and not problems:
            verdict = "ok"
        else:
            problems.append("days={}".format(total))
            verdict = " ".join(problems)
        lines.append(
            "scope={}/{}/{} window_days={} attested={} unknown={} not_applicable={} "
            "dated_table={} rule_derived={} derived_complement={} authority_flagged={} "
            "rows={} partition={}".format(
                key[0], key[1], key[2], window_days, counts["attested"],
                counts["unknown"], counts["not_applicable"],
                grade_counts["dated_table"], grade_counts["rule_derived"],
                grade_counts["derived_complement"], grade_counts["authority_flagged"],
                len(bucket["rows"]), verdict))
    return lines


def validate_file(data, kind, legacy=False, communities=None):
    """Validate loaded JSON against a kind. Returns sorted (path, rule, msg)."""
    validator = VALIDATORS[kind]
    errors = []
    if kind == "city_bundle":
        for path, rule, msg in validator(data, legacy=legacy):
            errors.append((path, rule, msg))
    elif kind in ("speaker_research", "city_store_brief", "holiday_coverage_ledger"):
        if kind == "speaker_research":
            for path, rule, msg in validator(data, communities=communities):
                errors.append((path, rule, msg))
        else:
            for path, rule, msg in validator(data):
                errors.append((path, rule, msg))
    else:
        for i, entry in enumerate(data):
            for path, rule, msg in validator(entry):
                prefix = "[{}]".format(i) if path else "[{}]".format(i)
                errors.append((prefix + ("." + path if path else ""), rule, msg))
    return sorted(errors, key=lambda e: (e[0], e[1], e[2]))


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="validate_schema.py",
        description="Validate plan-event JSON research entries against the "
                    "Decentralized AI Days schemas (stdlib only, no network).",
    )
    parser.add_argument("kind", choices=sorted(VALIDATION_KINDS),
                        help="schema kind: " + ", ".join(sorted(VALIDATION_KINDS)))
    parser.add_argument("input", help="path to the JSON input file")
    parser.add_argument("--legacy", action="store_true",
                        help="validate a historical v1 city bundle (schema 1.0) "
                             "for display-only readers; never mutates or republishes")
    parser.add_argument("--communities", default=None,
                        help="path to the Run A communities JSON array "
                             "(required for kind 'speaker_research'; the "
                             "validator never reads run_a_sources.communities)")
    parser.add_argument("--partition-report", action="store_true",
                        help="for kind 'holiday_coverage_ledger', print one "
                             "per-scope partition proof line to stdout")
    args = parser.parse_args(argv)

    try:
        data = load_json_strict(args.input)
    except FileNotFoundError:
        print("error: input file not found: {}".format(args.input), file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print("error: malformed JSON in {}: {}".format(args.input, exc), file=sys.stderr)
        return 2
    except ValueError as exc:
        print("error: non-finite JSON constant in {}: {}".format(args.input, exc),
              file=sys.stderr)
        return 2
    except OSError as exc:
        print("error: cannot read {}: {}".format(args.input, exc), file=sys.stderr)
        return 2

    if args.kind in ARRAY_KINDS and not isinstance(data, list):
        print("error: kind {!r} expects a JSON array, got {}".format(
            args.kind, type(data).__name__), file=sys.stderr)
        return 2
    if args.kind in OBJECT_KINDS and not isinstance(data, dict):
        print("error: kind {!r} expects a JSON object, got {}".format(
            args.kind, type(data).__name__), file=sys.stderr)
        return 2

    # v2.16 Run B: the speaker_research CLI strictly loads the Run A
    # communities collection and passes it explicitly to the validator. It
    # never reads or trusts the run_a_sources.communities path string.
    # Missing/unreadable/invalid-JSON/wrong-root communities is an I/O or
    # usage failure (exit 2); validly loaded communities plus invalid
    # speaker-research data is a validation failure (exit 1). Existing kinds
    # ignore --communities and keep their CLI behavior unchanged.
    communities = None
    if args.kind == "speaker_research":
        if not args.communities:
            print("error: --communities is required for kind "
                  "'speaker_research'", file=sys.stderr)
            return 2
        try:
            communities = load_json_strict(args.communities)
        except FileNotFoundError:
            print("error: communities file not found: {}".format(
                args.communities), file=sys.stderr)
            return 2
        except json.JSONDecodeError as exc:
            print("error: malformed JSON in {}: {}".format(
                args.communities, exc), file=sys.stderr)
            return 2
        except ValueError as exc:
            print("error: non-finite JSON constant in {}: {}".format(
                args.communities, exc), file=sys.stderr)
            return 2
        except OSError as exc:
            print("error: cannot read {}: {}".format(
                args.communities, exc), file=sys.stderr)
            return 2
        if not isinstance(communities, list):
            print("error: --communities expects a JSON array of Run A "
                  "communities, got {}".format(type(communities).__name__),
                  file=sys.stderr)
            return 2

    errors = validate_file(data, args.kind, legacy=args.legacy,
                           communities=communities)

    if args.kind == "holiday_coverage_ledger" and args.partition_report:
        for line in ledger_report_lines(data):
            print(line)

    # P2 R2 (v2.11, warning-first): the schema-2.4 `city_bundle` CLI path
    # explicitly invokes the pure warning collector AFTER structural
    # validation and emits every returned warning to stderr in stable
    # sorted order as `WARNING: <path>: <rule>: <message>`. Warnings are
    # informational: they are emitted even when validation errors exist
    # (the process still exits 1), they never alter the errors-only
    # contract, and a warning-free-but-error-free run keeps exit 0 with
    # the successful `PASS:` stdout line. Legacy/compat read-only paths
    # never invoke the collector and emit no warnings.
    warnings = []
    if args.kind == "city_bundle" and not args.legacy:
        warnings = collect_r2_warnings(data)
    for path, rule, msg in warnings:
        print("WARNING: {}: {}: {}".format(path, rule, msg), file=sys.stderr)

    if errors:
        for path, rule, msg in errors:
            print("{}: {}: {}".format(path, rule, msg))
        print("FAIL: {} validation error(s) in {} [{}]".format(
            len(errors), args.input, args.kind))
        return 1

    print("PASS: {} is valid [{}]".format(args.input, args.kind))
    return 0


if __name__ == "__main__":
    sys.exit(main())
