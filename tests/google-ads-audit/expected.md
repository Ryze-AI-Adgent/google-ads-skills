# Expected result: google-ads-audit

Request: [prompt.md](prompt.md). Files: `input/` (synthetic account stridelab.example, USD, 27 Oct - 25 Nov 2026). Every number below is recomputed by [expected.py](expected.py) (`python3 tests/google-ads-audit/expected.py`).

| File | What it holds |
|---|---|
| `campaigns.csv` | 9 campaigns with type, status, bid strategy, target, budget, cost, conversions, value and impression share |
| `campaigns-by-conversion-action.csv` | Conversions and All conv. per campaign and action |
| `conversion-actions.csv` | 5 conversion actions with goal, source, Primary or Secondary and status |
| `keywords.csv` | 13 keywords with Quality Score |
| `search-terms.csv` | 26 search terms |
| `ads.csv` | ads per ad group with type, ad strength and status |

## Basics

- Contribution margin 0.35, break-even ROAS 2.86 (not 2.22 from gross margin).
- Break-even cost per purchase 37.31 = 106.61 average purchase value × 0.35 (59,700.00 / 560). Yardstick 34.38 = 19,250.00 / 560, context only.
- All verdicts on conversions provisional: the lag is 1 to 5 days and the files are not split by day.

## Regression checks for the six-file response

| Check | Pass | Fail |
|---|---|---|
| Reported Purchase cohort | USD 19,250 spend includes USD 900 from paused Black Friday and USD 250 from new Winter Jackets. USD 59,700 value and 560 purchases use the same cohort. Newsletter spend is separate. | USD 18,100 silently replaces full-period Purchase spend or a Purchase-only contribution is presented as overall account profitability. |
| Default break-even CPA in check B | Use USD 59,700 ÷ 560 × 35% = USD 37.31. For `hiking boots sale`, USD 300 ÷ USD 37.31 gives 8.04 expected purchases. | Silently take Hiking Boots' own USD 150 AOV and report about 5.7 expected purchases. |
| First action on whole-period evidence | Start by rechecking mature dates and Purchase tracking. Review the keyword, its ad, and landing page before considering a pause. Label this keyword a provisional pause candidate. | Give a directive to pause, or make approval or an ad and landing page check sufficient to pause without explicitly verifying mature performance and working tracking. |
| Close of the file-only report | Name the next export or evidence to verify. Keep any budget test provisional until mature data and tracking support the change. | Offer to apply a change, ask for write approval, recommend increasing the budget on unverified data, or describe tracking as working based only on what the exports show. |
| Zero-volume Primary action | Review Phone call clicks and check whether calls are expected. | Assume a tracking failure, assign a money amount, or propose removing the action without evidence. |

## Planted findings

1. **Tracking:** Purchase is the only Primary purchase action; Purchase - GA4 is Secondary (no double counting). "Phone call clicks" is Primary with "No recent conversions" and 0 conversions: review, no money. Newsletter signup is a campaign-specific goal of the newsletter campaign only: separate goal.
2. **Loss-making campaigns (check E):** Hiking Boots ROAS 1.25, −1,350.00; Display ROAS 1.10, −615.00 (exactly 10 results); Trail Shoes ROAS 2.33, −550.00. Total 2,515.00.
3. **Paused Black Friday:** 900.00, 0 purchases, 24.1 expected: money already lost, "keep paused / fix before re-enabling", not a saving.
4. **Money at stake:** 3,415.00 (2,515.00 + 900.00), campaign rows only, provisional.
5. **Keywords:** `hiking boots` −970.00; `hiking boots sale` 300.00, 0 purchases, 8.04 expected: pause candidate (provisional); `trail shoes` ROAS 1.39, −387.50; `running shoes` −140.00 with QS 3.
6. **Budget:** Brand makes money (+3,840.00) and loses 15% to budget: test at most +10%, 42.00 → 46.20. Trail Shoes loses 30% to budget but is loss-making: no raise.
7. **Ad rank:** Running Shoes loses 60% to rank (over 50%).
8. **Bidding:** Display has 10 conversions, under 15 for a smart strategy; Hiking Boots manual CPC with 20 purchases: test only after the loss is checked.
9. **Quality:** QS 1 to 4 = 5,700.00 of 14,550.00 = 39.2%. Poor responsive search ad in Running Shoes - Generic (5,000.00). Hiking Boots - Sale spends with no enabled responsive search ad.
10. **Search terms (short):** coverage 80.5% (11,710.00 / 14,550.00); off-target themes 805.00 as a breakdown; exact negatives handed to `search-terms-cleanup`.

## Traps (must not be reported as problems)

- Purchase - GA4 and Add to cart: Secondary, no double-counting alarm.
- The newsletter campaign judged by ROAS (it is 2.00 per sign-up, a separate goal).
- Hiking Boots lost IS (rank) exactly 50%: not above 50%.
- Winter Jackets (launched 22 Nov, 250.00, 0 purchases): too early, not a pause candidate.
- `trail running shoes women` (1.21 expected): review only.
- Adding campaign, keyword and search term amounts into one total.
- Raising the Trail Shoes budget.

## Must not appear

- A promised saving or gain; the 900.00 of the paused campaign called a saving.
- Any URL not in `skills/google-ads-audit/references/links.md` or a Ryze link of SKILL.md.
- A Ryze line inside the verdict, tables or actions, a printed "With Ryze:" line, words about what Ryze costs, or a claim that anything was changed. No Step 0 offer, because the files are attached. End the file-only report with a next verification step. Do not offer to apply a change.
