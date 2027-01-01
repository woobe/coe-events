#!/usr/bin/env python3
"""score_venues.py — Tier classification and weighted ranking of venues.

Pure Python (stdlib only). No network. Deterministic output.

Accepts only validator-approved venue arrays (see validate_schema.py). Each
venue is classified into a script-owned tier:

- `eligible`: all material venue facts are evidenced and the venue has
  comfortable capacity of at least 50, confirmed screen and Wi-Fi, a
  sourced numeric cost within the soft budget, and no unresolved
  verification questions.
- `shortlist_ready`: core venue needs are evidenced (capacity at least 40)
  but one or more minor/manual checks remain — unknown/no screen or Wi-Fi,
  availability, final room assignment, booking terms, final quote, an
  unknown cost (confirm with venue), a 40-49 capacity flag, or an
  over-soft-budget amount. `shortlist_ready` venues are selectable by Joe.
- `lead`: an important fact is missing, stale/contradictory, or below the
  core threshold (null/unknown capacity, capacity under 40, a material
  verification question, or evidence that cannot support the claimed
  rate). Leads remain visible and evidence-bound but receive `score: null`
  and are never selectable.

Cost is never a tier gate: a venue with no published price stays in
consideration as `shortlist_ready` with a `cost_unknown` flag (Joe's
amendment 1), and an over-budget venue stays tierable with a zero budget
factor and an `over_soft_budget` flag. Screen/Wi-Fi `no` keeps a venue in
`shortlist_ready` as a global soft rule (workaround/equipment acceptable).

Usage:
    python3 score_venues.py <venues.json> --output <shortlist.json> \
        [--budget-usd 5000] [--target-attendance 50] [--event-date YYYY-MM-DD]

Exit codes:
    0  success (input validated and shortlist written)
    1  validation/business failure (input fails the venue schema)
    2  usage/parse/I/O failure (bad args, missing file, malformed JSON,
       wrong root type)
"""

import argparse
import json
import math
import sys
from datetime import date, datetime

from validate_schema import (
    EVENT_DURATION_HOURS,
    EVENT_WINDOW_STATUS,
    MATERIAL_VERIFICATION_KINDS,
    SCHEMA_VERSION,
    VENUE_FLAGS,
    check_event_duration,
    check_positive_number,
    duration_end_time,
    load_json_strict,
    validate_venue,
)

# ---------------------------------------------------------------------------
# Weights and factors — the single scoring authority. Sum is exactly 1.00.
# ---------------------------------------------------------------------------

WEIGHT_BUDGET = 0.20
WEIGHT_CAPACITY = 0.20
WEIGHT_CATERING = 0.15
WEIGHT_RECORDING = 0.15
WEIGHT_BOOKING = 0.10
WEIGHT_EVIDENCE = 0.10
WEIGHT_TECHNICAL = 0.05
WEIGHT_EVENT_WINDOW = 0.05

WEIGHTS = {
    "budget_efficiency": WEIGHT_BUDGET,
    "capacity_fit": WEIGHT_CAPACITY,
    "catering_flexibility": WEIGHT_CATERING,
    "recording_suitability": WEIGHT_RECORDING,
    "booking_path": WEIGHT_BOOKING,
    "evidence_freshness": WEIGHT_EVIDENCE,
    "technical_readiness": WEIGHT_TECHNICAL,
    "event_window_fit": WEIGHT_EVENT_WINDOW,
}

# Soft budget: a ranking signal, never a hard ceiling. Over-budget venues
# lose the full budget contribution but remain tierable and selectable.
DEFAULT_BUDGET_USD = 5000.0
DEFAULT_TARGET_ATTENDANCE = 50

# Capacity bands (integer fact, never inferred).
MIN_SHORTLIST_CAPACITY = 40
MIN_ELIGIBLE_CAPACITY = 50
CAPACITY_FULL_MAX = 125
CAPACITY_40_49_MAX = 49
CAPACITY_40_49_CREDIT = 0.70
CAPACITY_PARTIAL_MAX = 160
CAPACITY_PARTIAL_CREDIT = 0.60

FRESHNESS_FULL_DAYS = 30
FRESHNESS_ZERO_DAYS = 90

# Null-cost venues receive a deterministic neutral budget factor so they
# rank below confirmed-cheap venues but above over-budget ones.
NULL_COST_BUDGET_FACTOR = 0.5

# v2.2 event-window fit: 1.0 when the sourced window supports the selected
# duration (allows_to_6 for either duration; allows_to_5 for eight hours),
# 0.5 when the window is unknown (soft manual check), and 0.0 when the
# window cannot support the selected duration (nine-hour allows_to_5, or
# cannot_to_5 for either duration).
EVENT_WINDOW_FIT = {
    "allows_to_6": 1.0,
    "unknown": 0.5,
}


def event_window_fit(status, duration):
    """Return the deterministic event-window fit factor for a status and
    the selected duration (8 or 9 hours)."""
    if status == "allows_to_6":
        return 1.0
    if status == "allows_to_5":
        return 1.0 if duration == 8 else 0.0
    if status == "cannot_to_5":
        return 0.0
    return 0.5  # unknown

CATERING_FACTOR = {
    "outside_allowed": 1.0,
    "delivery_allowed": 0.70,
    "in_house_available": 0.70,
    "in_house_only": 0.25,
    "not_allowed": 0.0,
    "unknown": 0.0,
}

RECORDING_FACTOR = {
    "confirmed_good": 1.0,
    "likely_good": 0.55,
    "unknown": 0.0,
    "poor": 0.0,
}

SOURCED_COST_BASIS = ("published_rate", "written_quote", "free", "estimated_from_rate")

TIER_ORDER = ["eligible", "shortlist_ready", "lead"]


# ---------------------------------------------------------------------------
# Tier classification (replaces the v1 fail-closed hard gates).
# ---------------------------------------------------------------------------


def classify_venue(venue, budget_usd, duration=8):
    """Return (tier, tier_reasons, tier_flags) for one venue.

    Deterministic and independent of the event date. Material gaps produce
    `lead`; soft operational concerns produce `shortlist_ready` with flags;
    a fully evidenced venue is `eligible`. `tier_flags` are the subset of
    `venue_flags` that affect the tier; the scorer adds the informational
    `stale_evidence` flag separately once it knows the event date.

    v2.2 adds duration-aware flags: `duration_unconfirmed` (unknown window),
    `duration_9h_not_supported` (a nine-hour event whose window only
    supports 17:00 or cannot support 17:00), and
    `duration_window_not_supported` (a venue that cannot support an event
    ending at 17:00 for any selected duration). A soft/zero duration
    outcome remains `shortlist_ready` unless another material lead
    condition applies — it never asserts booking confirmation.
    """
    reasons = []
    flags = []
    kinds = venue.get("verification_question_kinds") or []

    # Material verification questions are conservative gaps.
    material_kinds = sorted(k for k in kinds if k in MATERIAL_VERIFICATION_KINDS)
    if material_kinds:
        reasons.append("material verification question(s): " + ", ".join(material_kinds))

    # Capacity is a known integer fact, never an inference.
    capacity = venue.get("capacity_comfortable")
    if capacity is None:
        reasons.append("capacity_comfortable is unknown")
    elif capacity < MIN_SHORTLIST_CAPACITY:
        reasons.append("capacity_comfortable {} below minimum {}".format(
            capacity, MIN_SHORTLIST_CAPACITY))
    elif capacity <= CAPACITY_40_49_MAX:
        flags.append("capacity_40_49")
    elif capacity > CAPACITY_PARTIAL_MAX:
        flags.append("oversized_capacity")

    # Cost is never a tier gate: null cost stays in consideration with a
    # cost_unknown flag; a claimed rate without a sourced basis is a lead.
    cost = venue.get("estimated_cost_usd")
    basis = venue.get("cost_basis")
    if cost is None:
        if basis != "unknown":
            reasons.append("cost_basis {!r} cannot support a null cost".format(basis))
        else:
            flags.append("cost_unknown")
    else:
        if basis not in SOURCED_COST_BASIS:
            reasons.append("cost_basis {!r} cannot support the claimed rate".format(basis))
        elif cost > budget_usd:
            flags.append("over_soft_budget")

    # Screen/Wi-Fi are soft operational fields: `no` or `unknown` keeps the
    # venue in consideration with a manual verification question.
    if venue.get("screen_status") == "no":
        flags.append("screen_unavailable")
    elif venue.get("screen_status") == "unknown":
        flags.append("screen_unknown")
    if venue.get("wifi_status") == "no":
        flags.append("wifi_unavailable")
    elif venue.get("wifi_status") == "unknown":
        flags.append("wifi_unknown")

    # Soft kinds surface as decision-context flags.
    if "availability" in kinds:
        flags.append("availability_unconfirmed")
    if "final_quote" in kinds:
        flags.append("final_quote_required")

    # v2.2 duration-aware flags. A soft/zero window outcome is a soft
    # condition that keeps the venue in shortlist_ready (unless a material
    # reason already made it a lead); it never asserts booking
    # confirmation.
    window_status = venue.get("event_window_status")
    if window_status == "unknown":
        flags.append("duration_unconfirmed")
    if window_status in ("allows_to_5", "cannot_to_5") and duration == 9:
        flags.append("duration_9h_not_supported")
    if window_status == "cannot_to_5":
        flags.append("duration_window_not_supported")
    # A max-booking-hours ceiling below the selected duration cannot
    # support the full event window even when the closing time does.
    max_booking = venue.get("max_booking_hours")
    if max_booking is not None and max_booking < duration:
        flags.append("duration_window_not_supported")

    if reasons:
        return "lead", reasons, flags
    if venue.get("needs_human_verify") or kinds or flags:
        return "shortlist_ready", reasons, flags
    return "eligible", reasons, flags


# ---------------------------------------------------------------------------
# Factors and scoring.
# ---------------------------------------------------------------------------


def budget_factor(cost_usd, budget_usd):
    """Soft budget factor.

    From USD 0 through the configured soft budget: 1 - cost / budget,
    bounded to 0-1. Above the soft budget: 0.0 (over-budget venues keep a
    zero budget contribution but stay tierable). Null cost (no published
    price): deterministic neutral 0.5 so the venue ranks below
    confirmed-cheap venues but above over-budget ones.
    """
    if cost_usd is None:
        return NULL_COST_BUDGET_FACTOR
    if budget_usd <= 0:
        return 0.0
    return max(0.0, min(1.0, 1.0 - (cost_usd / budget_usd)))


def capacity_factor(capacity):
    """Full credit 50-125, 0.70 for 40-49, 0.60 for 126-160, none above 160.

    Returns None for null or sub-40 capacity — those venues are leads and
    receive no numeric score.
    """
    if capacity is None or capacity < MIN_SHORTLIST_CAPACITY:
        return None
    if capacity <= CAPACITY_40_49_MAX:
        return CAPACITY_40_49_CREDIT
    if capacity <= CAPACITY_FULL_MAX:
        return 1.0
    if capacity <= CAPACITY_PARTIAL_MAX:
        return CAPACITY_PARTIAL_CREDIT
    return 0.0


def technical_readiness(screen_status, wifi_status):
    """Both confirmed: 1.0; one unknown/no: 0.5; both unknown/no: 0.0.

    A ranking signal only — never a tier gate.
    """
    confirmed = sum(
        1 for s in (screen_status, wifi_status) if s == "confirmed"
    )
    if confirmed == 2:
        return 1.0
    if confirmed == 1:
        return 0.5
    return 0.0


def freshness_factor(accessed_on, event_date):
    """Full credit within 30 days of the event; linear decay to 0 by 90 days."""
    days = (event_date - accessed_on).days
    if days <= FRESHNESS_FULL_DAYS:
        return 1.0
    if days >= FRESHNESS_ZERO_DAYS:
        return 0.0
    span = FRESHNESS_ZERO_DAYS - FRESHNESS_FULL_DAYS
    return (FRESHNESS_ZERO_DAYS - days) / span


def stale_evidence_flag(accessed_on, event_date):
    """Return 'stale_evidence' when the claim was accessed more than 30 days
    before the target event, else None. Informational context only — it does
    not change the tier."""
    days = (event_date - accessed_on).days
    if days > FRESHNESS_FULL_DAYS:
        return "stale_evidence"
    return None


def score_venue(venue, budget_usd, event_date, duration=8):
    """Return (unrounded_total, breakdown_dict_with_raw_factors)."""
    cost = venue.get("estimated_cost_usd")
    capacity = venue.get("capacity_comfortable")
    cap_factor = capacity_factor(capacity)
    if cap_factor is None:
        raise ValueError("cannot score a lead venue (null or sub-40 capacity)")
    factors = {
        "budget_efficiency": budget_factor(cost, budget_usd),
        "capacity_fit": cap_factor,
        "catering_flexibility": CATERING_FACTOR.get(venue.get("catering_policy"), 0.0),
        "recording_suitability": RECORDING_FACTOR.get(venue.get("recording_suitability"), 0.0),
        "booking_path": 1.0 if venue.get("booking_url") else 0.0,
        "evidence_freshness": freshness_factor(
            datetime.strptime(venue["accessed_on"], "%Y-%m-%d").date(), event_date
        ),
        "technical_readiness": technical_readiness(
            venue.get("screen_status"), venue.get("wifi_status")),
        "event_window_fit": event_window_fit(
            venue.get("event_window_status"), duration),
    }
    total = sum(factors[k] * WEIGHTS[k] for k in WEIGHTS)
    return total, factors


def _rounded(value):
    return round(value, 4)


def build_breakdown(factors):
    """Full factor breakdown with rounded display values."""
    breakdown = {}
    for key, factor in factors.items():
        weight = WEIGHTS[key]
        breakdown[key] = {
            "factor": _rounded(factor),
            "weight": weight,
            "contribution": _rounded(factor * weight),
        }
    breakdown["total"] = _rounded(sum(factors[k] * WEIGHTS[k] for k in WEIGHTS))
    return breakdown


def _map_location_unknown_flag(venue):
    """Return 'map_location_unknown' when the validated venue has a null
    coordinate pair (the scorer emits the flag once; it has no score/tier
    effect). Non-null pairs never produce the flag."""
    if venue.get("latitude") is None and venue.get("longitude") is None:
        return "map_location_unknown"
    return None


def process_venues(venues, budget_usd, event_date, duration=8):
    """Classify and score validated venues into three tier collections.

    Canonical ordering is tier first (`eligible`, then `shortlist_ready`,
    then `lead`) and score second (descending, unrounded); leads have a
    null score and sort by case-folded name. Deterministic ties break on
    case-folded venue name.
    """
    eligible = []
    shortlist_ready = []
    lead = []
    for venue in venues:
        tier, reasons, flags = classify_venue(venue, budget_usd, duration=duration)
        stale = stale_evidence_flag(
            datetime.strptime(venue["accessed_on"], "%Y-%m-%d").date(), event_date)
        map_flag = _map_location_unknown_flag(venue)
        all_flags = list(flags)
        if map_flag and map_flag not in all_flags:
            all_flags.append(map_flag)
        if stale and stale not in all_flags:
            all_flags.append(stale)
        if tier == "lead":
            lead.append({
                **venue,
                "venue_tier": "lead",
                "tier_reasons": reasons,
                "venue_flags": all_flags,
                "score": None,
                "score_breakdown": None,
            })
            continue
        total, factors = score_venue(venue, budget_usd, event_date, duration=duration)
        record = {
            **venue,
            "venue_tier": tier,
            "tier_reasons": reasons,
            "venue_flags": all_flags,
            "score": _rounded(total),
            "score_breakdown": build_breakdown(factors),
        }
        if tier == "eligible":
            eligible.append(record)
        else:
            shortlist_ready.append(record)

    eligible.sort(key=lambda v: (-v["score"], v["name"].casefold()))
    shortlist_ready.sort(key=lambda v: (-v["score"], v["name"].casefold()))
    lead.sort(key=lambda v: v["name"].casefold())
    return eligible, shortlist_ready, lead


def verify_city_bundle_integrity(bundle, event_date=None):
    """Return refusal reason strings when a persisted city bundle's
    script-owned venue fields do not survive an independent recompute.

    The canonical scored-venue integrity gate for Run B inputs. Recomputes
    tier, tier reasons, tier flags (plus the informational `stale_evidence`
    flag from the carried event date), and the score / score breakdown from
    the raw venue evidence and the carried soft budget, then rejects any
    mismatch. Caller-supplied collection placement and script-owned fields
    are never trusted, so a tampered serialized Run A bundle is refused
    instead of carried forward. The event date defaults to the bundle's
    carried ``target_date``; a bundle without one cannot be verified and is
    refused (fail closed).
    """
    reasons = []
    budget = bundle.get("budget_usd")
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) \
            or not math.isfinite(budget) or budget <= 0:
        reasons.append("bundle budget_usd must be a positive finite number")
        return reasons
    duration = bundle.get("event_duration_hours")
    duration_msg = check_event_duration(duration)
    if duration_msg:
        reasons.append("bundle event_duration_hours must be 8 or 9")
        return reasons
    if event_date is None:
        event_date = bundle.get("target_date")
    if not event_date:
        reasons.append("bundle target_date is required to verify scored-venue "
                       "integrity (the carried event date)")
        return reasons
    try:
        event_date = datetime.strptime(event_date, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        reasons.append("bundle target_date must be YYYY-MM-DD")
        return reasons

    for tier, field in (("eligible", "venues"),
                        ("shortlist_ready", "shortlist_ready_venues"),
                        ("lead", "venue_leads_needing_verification")):
        for i, venue in enumerate(bundle.get(field) or []):
            if not isinstance(venue, dict):
                continue  # shape errors are reported by schema validation
            name = venue.get("name")
            recomputed_tier, recomputed_reasons, recomputed_flags = classify_venue(
                venue, budget, duration=duration)
            if venue.get("venue_tier") != recomputed_tier:
                reasons.append("{0}[{1}] {2} venue_tier {3!r} does not match "
                               "fresh recompute {4!r}".format(
                                   field, i, name, venue.get("venue_tier"),
                                   recomputed_tier))
            if (venue.get("tier_reasons") or []) != recomputed_reasons:
                reasons.append("{0}[{1}] {2} tier_reasons do not match a fresh "
                               "recompute (stored {3!r}, recomputed {4!r})".format(
                                   field, i, name, venue.get("tier_reasons"),
                                   recomputed_reasons))
            try:
                stale = stale_evidence_flag(
                    datetime.strptime(venue["accessed_on"], "%Y-%m-%d").date(),
                    event_date)
            except (KeyError, TypeError, ValueError):
                stale = None  # date shape errors are reported by schema validation
            expected_flags = list(recomputed_flags)
            map_flag = _map_location_unknown_flag(venue)
            if map_flag and map_flag not in expected_flags:
                expected_flags.append(map_flag)
            if stale and stale not in expected_flags:
                expected_flags.append(stale)
            if sorted(venue.get("venue_flags") or []) != sorted(expected_flags):
                reasons.append("{0}[{1}] {2} venue_flags do not match a fresh "
                               "recompute (stored {3!r}, recomputed {4!r})".format(
                                   field, i, name, venue.get("venue_flags"),
                                   expected_flags))
            if recomputed_tier == "lead":
                if venue.get("score") is not None:
                    reasons.append("{0}[{1}] {2} must have a null score in a "
                                   "lead tier".format(field, i, name))
                if venue.get("score_breakdown") is not None:
                    reasons.append("{0}[{1}] {2} must have a null "
                                   "score_breakdown in a lead tier".format(
                                       field, i, name))
                continue
            try:
                total, factors = score_venue(venue, budget, event_date,
                                             duration=duration)
            except ValueError:
                continue  # cannot be scored; the tier mismatch is reported above
            expected_score = _rounded(total)
            if venue.get("score") != expected_score:
                reasons.append("{0}[{1}] {2} score {3!r} does not match a fresh "
                               "recompute {4!r}".format(
                                   field, i, name, venue.get("score"),
                                   expected_score))
            if venue.get("score_breakdown") != build_breakdown(factors):
                reasons.append("{0}[{1}] {2} score_breakdown does not match a "
                               "fresh recompute".format(field, i, name))
    return reasons


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="score_venues.py",
        description="Classify and rank Decentralized AI Days venue candidates "
                    "(stdlib only, no network).",
    )
    parser.add_argument("venues", help="validator-approved venue JSON array")
    parser.add_argument("--output", required=True,
                        help="path for the shortlist JSON output")
    parser.add_argument("--budget-usd", type=float, default=DEFAULT_BUDGET_USD,
                        help="soft budget in USD (default 5000); over-budget "
                             "venues stay tierable with a zero budget factor")
    parser.add_argument("--target-attendance", type=int,
                        default=DEFAULT_TARGET_ATTENDANCE,
                        help="target attendance (context for the report; "
                             "capacity bands are absolute in v2)")
    parser.add_argument("--event-date", default=date.today().isoformat(),
                        help="target event date YYYY-MM-DD for evidence "
                             "freshness (default today)")
    parser.add_argument("--event-duration-hours", type=int, default=8,
                        choices=EVENT_DURATION_HOURS,
                        help="selected event duration: 8 (09:00-17:00, "
                             "default) or 9 (09:00-18:00, only where "
                             "evidence supports it)")
    args = parser.parse_args(argv)

    msg = check_positive_number(args.budget_usd, "--budget-usd soft budget")
    if msg:
        print("error: {}".format(msg), file=sys.stderr)
        return 2

    try:
        event_date = datetime.strptime(args.event_date, "%Y-%m-%d").date()
    except ValueError:
        print("error: --event-date must be YYYY-MM-DD, got {!r}".format(args.event_date),
              file=sys.stderr)
        return 2

    try:
        data = load_json_strict(args.venues)
    except FileNotFoundError:
        print("error: input file not found: {}".format(args.venues), file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print("error: malformed JSON in {}: {}".format(args.venues, exc), file=sys.stderr)
        return 2
    except ValueError as exc:
        print("error: non-finite JSON constant in {}: {}".format(args.venues, exc),
              file=sys.stderr)
        return 2
    except OSError as exc:
        print("error: cannot read {}: {}".format(args.venues, exc), file=sys.stderr)
        return 2

    if not isinstance(data, list):
        print("error: expected a JSON array of venues, got {}".format(
            type(data).__name__), file=sys.stderr)
        return 2

    # Accept only validator-approved venue arrays (fail closed).
    validation_errors = []
    for i, entry in enumerate(data):
        for path, rule, msg in validate_venue(entry, allow_script_fields=False):
            prefix = "[{}]".format(i) + ("." + path if path else "")
            validation_errors.append((prefix, rule, msg))
    if validation_errors:
        for path, rule, msg in sorted(validation_errors, key=lambda e: (e[0], e[1], e[2])):
            print("{}: {}: {}".format(path, rule, msg))
        print("FAIL: input is not validator-approved; refusing to score "
              "({} error(s))".format(len(validation_errors)), file=sys.stderr)
        return 1

    # v2.2 duration-exact rate estimates: only `estimated_from_rate` is
    # duration-derived, and its hours must equal the selected event
    # duration. A stale estimate computed for a different window is refused
    # rather than silently re-scored or presented as current.
    for i, entry in enumerate(data):
        if entry.get("cost_basis") == "estimated_from_rate" \
                and entry.get("estimated_hours") != args.event_duration_hours:
            print("error: [{}] {} estimated_from_rate estimated_hours {!r} "
                  "does not match --event-duration-hours {!r}; regenerate "
                  "the rate estimate for the selected duration".format(
                      i, entry.get("name"), entry.get("estimated_hours"),
                      args.event_duration_hours), file=sys.stderr)
            return 1

    eligible, shortlist_ready, lead = process_venues(
        data, args.budget_usd, event_date, duration=args.event_duration_hours)

    output = {
        "meta": {
            "generator": "score_venues.py",
            "schema_version": SCHEMA_VERSION,
            "budget_usd": args.budget_usd,
            "target_attendance": args.target_attendance,
            "event_date": args.event_date,
            "event_duration_hours": args.event_duration_hours,
            "weights": {k: v for k, v in WEIGHTS.items()},
            "tier_order": list(TIER_ORDER),
        },
        "eligible": eligible,
        "shortlist_ready": shortlist_ready,
        "lead": lead,
    }
    try:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(output, fh, indent=2, ensure_ascii=False, allow_nan=False)
            fh.write("\n")
    except ValueError as exc:
        print("error: refusing to emit non-finite JSON in {}: {}".format(
            args.output, exc), file=sys.stderr)
        return 2
    except OSError as exc:
        print("error: cannot write {}: {}".format(args.output, exc), file=sys.stderr)
        return 2

    # Deterministic stdout report.
    print("eligible: {}".format(len(eligible)))
    print("shortlist_ready: {}".format(len(shortlist_ready)))
    print("lead: {}".format(len(lead)))
    top = None
    for tier in TIER_ORDER:
        pool = {"eligible": eligible, "shortlist_ready": shortlist_ready,
                "lead": lead}[tier]
        if pool:
            top = pool[0]
            break
    if top is not None:
        score_txt = "{:.4f}".format(top["score"]) if top["score"] is not None else "null"
        print("top selectable: {} (score {}, tier {})".format(
            top["name"], score_txt, top["venue_tier"]))
    else:
        print("top selectable: (none — no scored venues)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
