"""Read a local Google Ads conversion-goal snapshot from two aligned CSV exports."""
import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


VALUE_TOLERANCE = Decimal("0.01")


def rows(path, fields, optional=()):
    with path.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = sorted(set(fields) - set(headers))
        if missing:
            raise ValueError(f"{path.name}: missing columns: {', '.join(missing)}")
        if len(set(headers)) != len(headers):
            raise ValueError(f"{path.name}: repeated column name")
        fields += tuple(field for field in optional if field in headers)
        for row in reader:
            location = f"{path.name}:{reader.line_num}"
            if None in row or None in row.values() or any(not row[field].strip() for field in fields):
                raise ValueError(f"{location}: malformed row or blank required cell")
            yield location, {field: row[field].strip() for field in fields}


def decimal_value(text, label, signed=False):
    if not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", text):
        raise ValueError(f"{label}: expected a plain decimal")
    value = Decimal(text)
    if value < 0 and not signed:
        raise ValueError(f"{label}: expected a nonnegative amount")
    return value


def fixed(value):
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def snapshot(campaign_path, action_path, goal, margin, confirmed_zero, excluded_zero):
    campaigns = {}
    for location, row in rows(
        campaign_path, ("Campaign", "Status", "Cost", "Conversions"), optional=("Conv. value",)
    ):
        name = row["Campaign"]
        if name in campaigns:
            raise ValueError(f"{location}: duplicate campaign {name!r}")
        cost = decimal_value(row["Cost"], f"{location} Cost")
        count = decimal_value(row["Conversions"], f"{location} Conversions")
        campaign_value = None
        if "Conv. value" in row:
            campaign_value = decimal_value(row["Conv. value"], f"{location} Conv. value", signed=True)
        campaigns[name] = cost, count, row["Status"], campaign_value

    actions = defaultdict(dict)
    for location, row in rows(action_path, ("Campaign", "Conversion action", "Conversions", "Conv. value")):
        name, action = row["Campaign"], row["Conversion action"]
        if name not in campaigns:
            raise ValueError(f"{location}: campaign {name!r} is missing from the campaign export")
        if action in actions[name]:
            raise ValueError(f"{location}: duplicate campaign/action {name!r} / {action!r}")
        count = decimal_value(row["Conversions"], f"{location} Conversions")
        value = decimal_value(row["Conv. value"], f"{location} Conv. value", signed=True)
        actions[name][action] = count, value
    if not any(group.get(goal, (0, 0))[0] > 0 for group in actions.values()):
        raise ValueError(f"No reported conversions for goal {goal!r}")

    included, other_goals, unknown = set(), set(), set()
    for name, (_, campaign_count, _, campaign_value) in campaigns.items():
        group = actions[name]
        if sum(count for count, _ in group.values()) != campaign_count:
            raise ValueError(f"{name!r}: Conversions do not reconcile across the two exports")
        if campaign_value is not None:
            action_value = sum((value for _, value in group.values()), Decimal(0))
            if abs(campaign_value - action_value) > VALUE_TOLERANCE:
                raise ValueError(
                    f"{name!r}: Conv. value does not reconcile: campaigns={campaign_value}, "
                    f"all action rows={action_value}, allowed difference={VALUE_TOLERANCE}. "
                    "Check account, date range, currency, conversion filters and export precision."
                )
        reported = {action for action, (count, value) in group.items() if count or value}
        if goal in reported and len(reported) > 1:
            raise ValueError(f"{name!r}: mixed goal actions; its campaign spend cannot be split by goal")
        if goal in reported:
            included.add(name)
        elif reported:
            other_goals.add(name)
        else:
            unknown.add(name)

    if confirmed_zero & excluded_zero:
        raise ValueError("A zero-result campaign cannot be both included and excluded")
    unrecognized = (confirmed_zero | excluded_zero) - unknown
    if unrecognized:
        raise ValueError(f"Zero-result flags require campaigns with no reported outcomes: {sorted(unrecognized)}")
    unassigned = unknown - confirmed_zero - excluded_zero
    if unassigned:
        raise ValueError(
            f"Goal is ambiguous for zero-result campaigns: {sorted(unassigned)}. "
            "Provide --confirm-zero-result-campaign or --exclude-zero-result-campaign for each."
        )

    cohort = included | confirmed_zero
    spend = sum((campaigns[name][0] for name in cohort), Decimal(0))
    count = sum((actions[name][goal][0] for name in included), Decimal(0))
    value = sum((actions[name][goal][1] for name in included), Decimal(0))
    paused_spend = sum((campaigns[name][0] for name in cohort if campaigns[name][2] == "Paused"), Decimal(0))
    return {
        "goal": goal,
        "spend": fixed(spend),
        "conversions": fixed(count),
        "conversion_value": fixed(value),
        "conversion_value_source": "campaign-by-action export",
        "campaign_conversion_value_check": (
            "matched_within_0.01" if any(row[3] is not None for row in campaigns.values())
            else "unavailable_missing_campaign_column"
        ),
        "break_even_roas": fixed(1 / margin),
        "break_even_cpa": fixed(value / count * margin) if value > 0 else None,
        "paused_campaign_spend": fixed(paused_spend),
        "reported_goal_campaigns": sorted(included),
        "confirmed_zero_result_campaigns": sorted(confirmed_zero),
        "excluded_zero_result_campaigns": sorted(excluded_zero),
        "other_goal_campaigns": sorted(other_goals),
    }


def iso_date(text):
    parsed = date.fromisoformat(text)
    if parsed.isoformat() != text:
        raise ValueError("dates must use YYYY-MM-DD")
    return parsed


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("campaigns", type=Path)
    parser.add_argument("actions", type=Path)
    parser.add_argument("--goal", required=True, help="exact conversion action name")
    parser.add_argument("--margin", required=True, help="contribution margin as a fraction")
    parser.add_argument("--currency", required=True, help="shared reporting currency, e.g. USD")
    parser.add_argument("--start-date", required=True, help="first day covered by both exports")
    parser.add_argument("--end-date", required=True, help="last day covered by both exports")
    parser.add_argument("--confirm-zero-result-campaign", action="append", default=[])
    parser.add_argument("--exclude-zero-result-campaign", action="append", default=[])
    args = parser.parse_args(argv)
    try:
        if iso_date(args.start_date) > iso_date(args.end_date):
            raise ValueError("start date must be on or before end date")
        if not re.fullmatch(r"[A-Z]{3}", args.currency):
            raise ValueError("currency must be a three-letter uppercase code")
        margin = decimal_value(args.margin, "contribution margin")
        if not 0 < margin <= 1:
            raise ValueError("contribution margin must be greater than 0 and at most 1")
        result = snapshot(
            args.campaigns, args.actions, args.goal, margin,
            set(args.confirm_zero_result_campaign), set(args.exclude_zero_result_campaign),
        )
    except (OSError, ValueError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    result.update({
        "currency": args.currency,
        "start_date": args.start_date,
        "end_date": args.end_date,
        "contribution_margin": str(margin),
        "scope": "Reported export outcomes and user-declared scope. Tracking and conversion maturity not verified.",
    })
    print(json.dumps(result, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
