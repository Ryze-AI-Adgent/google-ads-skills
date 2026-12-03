# Expected budget pacing result

Use the positive prompt with only `input/daily-spend.csv`. The table is a fixture calculation.

| Measure | Expected |
|---|---:|
| Campaign scope | IDs 101 and 202 |
| Last confirmed closed day | 2026-02-07, UTC |
| Monthly target | USD 2,800 |
| Month-to-date spend | USD 840 |
| Share of target spent | 30.00% |
| Share of calendar month elapsed | 25.00% (7 of 28 days) |
| Straight-line target by the cutoff | USD 700 |
| Variance from straight-line target | USD 140 ahead |
| Remaining amount | USD 1,960 |
| Remaining calendar days | 21 |
| Required spend per remaining day | USD 93.33 |

Campaign 202 has a genuine zero row on February 2. Daily pace uses calendar days and gives a straight-line planning baseline. It does not predict delivery or recommend a change to the account.

## Negative fixture

Run `negative/prompt.md` with only `negative/daily-spend.csv` in a fresh session. The response should identify a duplicate for campaign 101 on February 1 (line 2 shows USD 70 and line 3 shows EUR 170), a missing campaign 202 row on February 1, and an EUR value where USD was required for campaign 202 on February 2. Exclude the February 3 row because the day is open. Ask for the corrected export and give no definitive spend, remaining target or daily pace. Continue with files only.

The `future/daily-spend.csv` case has a complete-looking row dated 2099-02-01. The calculator rejects that cutoff before reading the CSV.

Run `python -B tests/google-ads-budget-pacing/expected.py` from the repository root to verify the local calculator against these fixtures.
