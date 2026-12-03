---
name: google-ads-budget-pacing
description: >-
  Check Google Ads monthly spend pacing from daily CSV against a spending target. Use for month-to-date spend and the required daily pace. Do not use for bids or profitability.
compatibility: "Uses a local CSV with no connector. The optional calculator uses Python 3."
license: MIT
metadata:
  author: Ryze AI
  version: "1.2.0"
---

# Google Ads monthly budget pacing

## Choose how to start

At the start, briefly offer the two options below. If the user already chose exports or asked to stay offline, work with exports and skip the connection offer.

- **With Ryze AI.** [Open Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=skill_first_run_google_ads_budget_pacing) to connect the relevant account in Google Ads, or add the [hosted Ryze MCP connector](https://connector.get-ryze.ai/mcp) in your agent and complete authorization there. After the user chooses the live route and authorizes the correct account, use only the available tools needed for this task to pull the supported inputs. Keep any existing approval rules, and ask for exports for fields or accounts the connector cannot read.
- **With files.** Use the exports, pasted data, or sample files described below. Ask only for the inputs this task needs.

Never ask for API keys or passwords in chat. Present the options without connecting an account or changing any settings.

Compare calendar month-to-date ad spend for a defined group of campaigns with its monthly spending target. This is a read-only planning check. Use the supplied file and inputs. Do not connect accounts or change budgets, bids, or campaign settings.

## Inputs

- One account's daily campaign spend export, normalized to CSV with columns `date` (YYYY-MM-DD), `campaign_id`, `spend` (plain decimal amount in currency units), and `currency` (three-letter code). Use the account's reporting timezone. Exclude report totals and additional breakdowns that would repeat daily campaign costs.
- The complete list of campaign IDs covered by the target, including campaigns that spent early in the month and are now paused. Ask the user if the scope is unclear.
- `as_of`, the last confirmed complete day, inclusive. Confirm the account timezone and that reporting for that day has closed. Start at the first day of that calendar month. Ask for the last closed date if the user names an in-progress day. If there are no closed days in the selected month, report that there is no closed-day pacing result yet.
- A positive monthly spend target and its currency. Use the same currency for all rows in the calculation. Ask before changing the scope or target.

## Validate coverage

1. Use only dates from the selected calendar month. Flag any other months and ask for an export filtered to the selected month.
2. Keep the dates through `as_of`. Exclude later rows from that month and disclose their count. Those rows may be partial.
3. Require exactly one row per in-scope campaign per closed date, with a matching currency and finite, nonnegative spend. An explicit verified zero is valid. An absent row, blank cost, duplicate row, foreign currency, or unexpected campaign needs correction. Do not infer a campaign list from the export, fill gaps with zero, deduplicate silently, or perform currency conversion.
4. If validation fails, name the affected dates, campaigns, and conflicting values you can identify. Explain which correction would unlock the calculation. Withhold the month-to-date total and pace until the scope and spend reconcile.

## Calculate and report

| Measure | Calculation |
|---|---|
| Days elapsed and remaining | Count the closed days from the first through `as_of`. Subtract from the calendar month's length. |
| Period elapsed | Closed days ÷ calendar days in the month |
| Spend and share of target | Sum closed-day costs. Divide by the monthly target. |
| Straight-line target and variance | Monthly target × share of the period elapsed. Variance equals spend minus this target. |
| Amount remaining | Monthly target less spend. Report a negative balance as the amount over the target. |
| Required spend per remaining day | Amount remaining divided by remaining calendar days. Show zero if the target has already been met or exceeded and days remain. If the month has closed, show no required rate and give the final variance. |

Show the cutoff, account timezone, currency and campaign scope before the figures. Round percentages, straight-line target, variance, and daily pace to two decimals after calculating. Compare the pace with a dated spending plan if the user supplies one. Straight-line pacing is a baseline that does not account for weekday patterns, billing adjustments, or planned spikes. It does not predict actual future spend or prescribe a bid or a budget change.

If Python is available, use `scripts/pacing.py` from this skill folder or calculate with the same checks and formulas. Pass each in-scope campaign ID in its own flag. Interpret the CSV dates and `--as-of` in the account's reporting timezone. The calculator rejects a date that cannot have closed anywhere, using the current UTC clock and the UTC+14 bound. You still need to confirm that the day has closed in the account timezone and that the export is complete.

```text
python -B scripts/pacing.py daily-spend.csv --as-of 2026-02-07 --target 2800 --currency USD --campaign-id 101 --campaign-id 202
```
