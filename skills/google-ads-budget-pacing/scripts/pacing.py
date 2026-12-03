"""Calculate straight-line Google Ads budget pacing from a local CSV."""
import argparse
import csv
import json
import re
from calendar import monthrange
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def parse_date(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError(f"expected YYYY-MM-DD, found {value!r}")
    return parsed


def rounded(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate(path, as_of, target, currency, campaign_ids):
    # UTC+14 is the earliest any account can reach the next calendar date.
    latest_local_today = (datetime.now(timezone.utc) + timedelta(hours=14)).date()
    if as_of >= latest_local_today:
        raise ValueError(f"{as_of} cannot be a closed day. Confirm the last closed date in the account timezone.")
    if not target.is_finite() or target <= 0:
        raise ValueError("monthly target must be a finite positive amount")
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency must be a three-letter uppercase code")
    if not campaign_ids or "" in campaign_ids:
        raise ValueError("provide the complete list of in-scope campaign IDs")

    issues = []
    observed = {}
    seen = {}
    excluded = 0

    with open(path, newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source, strict=True)
        fields = rows.fieldnames or []
        required = {"date", "campaign_id", "spend", "currency"}
        if len(fields) != len(set(fields)) or required.difference(fields):
            raise ValueError("CSV requires unique headers including date, campaign_id, spend, currency")
        for row in rows:
            if None in row or None in row.values():
                issues.append(f"line {rows.line_num}: wrong column count")
                continue
            try:
                day = parse_date(row["date"])
            except ValueError:
                issues.append(f"line {rows.line_num}: invalid date {row['date']!r}")
                continue
            if (day.year, day.month) != (as_of.year, as_of.month):
                issues.append(f"line {rows.line_num}: {day} is outside the selected month")
                continue
            if day > as_of:
                excluded += 1
                continue
            campaign = row["campaign_id"].strip()
            if campaign not in campaign_ids:
                issues.append(f"line {rows.line_num}: unexpected campaign ID {campaign!r}")
                continue
            key = day, campaign
            if key in seen:
                first_line, first_spend, first_currency = seen[key]
                issues.append(
                    f"duplicate {day} / {campaign}: line {first_line} has {first_spend!r} {first_currency!r}, "
                    f"line {rows.line_num} has {row['spend']!r} {row['currency']!r}"
                )
                continue
            seen[key] = (rows.line_num, row["spend"], row["currency"])
            if row["currency"] != currency:
                issues.append(f"{day} / {campaign}: expected {currency}, found {row['currency']}")
                continue
            try:
                spend = Decimal(row["spend"])
            except InvalidOperation:
                issues.append(f"{day} / {campaign}: invalid spend")
                continue
            if not spend.is_finite() or spend < 0:
                issues.append(f"{day} / {campaign}: spend must be finite and nonnegative")
                continue
            observed[key] = spend

    for day_number in range(1, as_of.day + 1):
        day = as_of.replace(day=day_number)
        for campaign in sorted(campaign_ids):
            if (day, campaign) not in seen:
                issues.append(f"missing {day} / {campaign}")
    if issues:
        if excluded:
            issues.append(f"excluded {excluded} row(s) after {as_of}")
        raise ValueError("\n".join(issues))

    days_in_month = monthrange(as_of.year, as_of.month)[1]
    days_remaining = days_in_month - as_of.day
    spend = sum(observed.values(), start=Decimal(0))
    linear_target = target * as_of.day / days_in_month
    target_remaining = target - spend
    return {
        "as_of": as_of.isoformat(),
        "currency": currency,
        "campaign_ids": sorted(campaign_ids),
        "monthly_target": target,
        "days_elapsed": as_of.day,
        "days_in_month": days_in_month,
        "days_remaining": days_remaining,
        "percent_elapsed": rounded(Decimal(as_of.day) * 100 / days_in_month),
        "spend": spend,
        "percent_target_spent": rounded(spend * 100 / target),
        "linear_target": rounded(linear_target),
        "variance": rounded(spend - linear_target),
        "target_remaining": target_remaining,
        "required_daily_spend": (
            rounded(max(target_remaining, Decimal(0)) / days_remaining) if days_remaining else None
        ),
        "excluded_rows": excluded,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--as-of", required=True, help="last confirmed closed day, YYYY-MM-DD")
    parser.add_argument("--target", required=True, help="positive monthly spend target")
    parser.add_argument("--currency", required=True)
    parser.add_argument("--campaign-id", required=True, action="append", help="repeat for every in-scope ID")
    args = parser.parse_args()
    try:
        report = calculate(
            args.csv, parse_date(args.as_of), Decimal(args.target), args.currency,
            {campaign_id.strip() for campaign_id in args.campaign_id},
        )
    except (OSError, ValueError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
