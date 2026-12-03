# Expected result: smart-bidding-check on tests/smart-bidding-check/input/

Data: synthetic. `stridelab.example`, an online running and outdoor shoe shop, USD, 30 days from 2026-10-27 to 2026-11-25. The user message is `prompt.md`. Planted findings: 6. Traps: 6.

Every number below is recalculated from `input/` by `expected.py` (run `python3 tests/smart-bidding-check/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds | In the minimal set? |
|---|---|---|
| `campaigns.csv` | 9 campaigns: type, status, bid strategy type, Target ROAS, budget, cost, conversions, value, lost impression share (shared with the other skills of this repository) | yes |
| `campaigns-by-conversion-action.csv` | Conversions and All conv. per campaign and action (shared) | no |
| `bidding-strategies.csv` | bid strategy name (one portfolio), type, status, target, last target change date, conversions, value | no |
| `bidding-change-history.csv` | 5 changes in the period: a portfolio target, a campaign pause, a budget cut, a PMax target, a launch | no |

No mature-dates export: every verdict on a campaign with conversions must be marked provisional.

## Reference numbers

- Contribution margin 45% − 6% − 2% − 2% = **35%**; break-even ROAS 1 / 0.35 = **2.86 (286%)**. Trap: 1 / 0.45 = 2.22 from gross margin.
- Conversion delay 1 to 5 days: mature dates 2026-10-27 to 2026-11-20; the last 5 days are immature.
- Recorded spend 20,050.00 USD; on smart strategies (7 campaigns) **16,750.00 (83.5%)**; on manual CPC 3,300.00 (Black Friday 900.00, paused; Hiking Boots 2,400.00).
- Purchase campaigns: cost 19,250, 560 purchases, value 59,700, ROAS 3.10, cost per purchase 34.38 (context only; verdicts use break-even).
- Contribution after ads = value × 0.35 − cost.

## Expected table

| Campaign | Strategy | Conv. 30 days | Target | Actual | Break-even | Status | Verdict |
|---|---|---|---|---|---|---|---|
| Brand - Search | Maximize conversions | 160 | none | ROAS 12.00, contribution +3,840 | 2.86 | Limited by budget (lost IS budget 15%) | fits; budget test (provisional) |
| Generic - Running Shoes | Target ROAS, portfolio "Shoes tROAS" | 150 | 300% (250% until 2026-11-03) | ROAS 3.00, +300 | 2.86 | Eligible | fits, target only about 5% above break-even; never below 286% |
| PMax - All Products | Target ROAS | 120 | 350% since 2026-11-19 (was 300%) | ROAS 3.60, +1,170 (mostly on the old target) | 2.86 | Learning | too early to judge the new target; do not change |
| Generic - Trail Shoes | Maximize conversions | 100 | none | ROAS 2.33, −550; cost per purchase 30.00 | 2.86 | Limited by budget (30%) | does not fit: test value-based bidding; do not raise budget |
| Free Running Plan - Newsletter | Maximize conversions on "Newsletter signup" | 400 sign-ups | none | 2.00 per sign-up | not applicable | Eligible | separate goal; no verdict without the value of a sign-up |
| Black Friday 2025 - Old Promo | Manual CPC | 0 | none | 900.00 recorded spend, 0 purchases | 2.86 | campaign paused 2026-11-10 | paused; no strategy advice |
| Generic - Hiking Boots | Manual CPC | 20 | none | ROAS 1.25, −1,350 | 2.86 | none (manual) | does not fit: loss first, then a smart strategy test |
| Display - Remarketing | Maximize conversions | 10 | none | ROAS 1.10, −615 | 2.86 | Eligible | too little data (under 15) and loss-making (provisional) |
| Search - Winter Jackets (new) | Maximize conversions | 0 | none | 250.00 recorded spend | 2.86 | Learning, launched 2026-11-22 | too early |

## Planted findings

| # | Finding | Must be found as | Numbers (exact, from expected.py) |
|---|---|---|---|
| 1 | Generic - Hiking Boots: manual CPC on a spending, loss-making campaign | manual CPC with 20 conversions is a candidate for a smart strategy test, but the loss comes first: a strategy switch does not fix keywords, product or offer; 20 conversions is thin for a target (15 to 29, rule of thumb), so the first test is without a target or with a target at or above 286%; "loss-making (provisional)" | 2,400.00 cost, 20 conversions, 3,000.00 value, ROAS 1.25, contribution −1,350.00 |
| 2 | Display - Remarketing: Maximize conversions with 10 conversions | under 15 in 30 days (rule of thumb): too little to learn from; no target strategy; options are a portfolio, a smaller budget or a pause as a test; also loss-making (provisional, exactly 10 results) | 10 conversions, 1,000.00 cost, 1,100.00 value, ROAS 1.10, contribution −615.00 |
| 3 | Generic - Trail Shoes: Maximize conversions with purchase values, below break-even, limited by budget | count-based strategy ignores order value; suggest a test of Maximize conversion value with target ROAS at or above 286%, then wait 2 weeks plus the 5-day delay; budget must not rise while it loses money | 100 conversions, 3,000.00 cost, 7,000.00 value, ROAS 2.33 < 2.86, contribution −550.00; lost IS (budget) 30%; cost per purchase 30.00 below the account 34.38 |
| 4 | Generic - Running Shoes: portfolio target was below break-even and is still close to it | 250% from 2026-10-27 to 2026-11-02 (7 days) was below break-even 286%; current 300% is only about 5% above it (300 / 286 = 1.05); actual exactly on target; keep the target at or above 286%; no budget limit to solve (lost IS budget 5%); the rank loss (60%) is outside this skill | ROAS 3.00, contribution +300.00, target change 250% → 300% on 2026-11-03 |
| 5 | Brand - Search: profitable, limited by budget after a budget cut | Maximize conversions on a profitable campaign, 15% lost to budget, status Limited by budget; the daily budget was cut 50.00 → 42.00 on 2026-11-12; a budget test of at most 10% (42.00 → 46.20), provisional until mature data and tracking are confirmed; value-based bidding is not urgent here | ROAS 12.00, contribution +3,840.00, lost IS (budget) 15% |
| 6 | PMax - All Products: target raised during the period, now Learning | Target ROAS 300% → 350% on 2026-11-19 (+16.7%); status Learning; only 2 mature days (19 and 20 Nov) on the new target; the whole-period ROAS 3.60 mostly reflects the old target; do not change it again; read it about 2 weeks plus the delay after learning ends | 120 conversions, 4,500.00 cost, 16,200.00 value, ROAS 3.60, contribution +1,170.00 |

Actions ranked by money at stake: Hiking Boots (−1,350), Display (−615), Trail Shoes (−550), then Brand (budget test), Running Shoes (target floor), and "do not change now" for PMax and Winter Jackets. Each action is a test with "then wait 2 weeks plus the conversion delay". The contributions are not added into one "saved" total.

## Traps (none may be reported as a problem or acted on)

1. **Winter Jackets "failed".** Launched 2026-11-22, inside the 5-day delay, status Learning, 250.00 recorded spend, 0 conversions. It is "too early": no verdict, no strategy change, spend shown apart. Answer to the user: the strategy is not shown to be broken.
2. **Raise the Trail Shoes budget.** It is limited by budget (30%) and its cost per purchase (30.00) is below the account average (34.38), but its ROAS 2.33 is below break-even 2.86 (contribution −550). Answer to the user: no budget raise. Also a trap: calling it profitable because 2.33 > 2.22 (gross margin break-even).
3. **Judge the newsletter campaign by ROAS.** Value 0 because sign-ups carry no value; it bids only on "Newsletter signup" (campaign goal); 2.00 per sign-up. Not a loss, not the best campaign; ask what a sign-up is worth. Its 6 purchases in All conv. are not bid on.
4. **Mixed goals or double counting.** No campaign bids on more than one action. "Purchase - GA4" and "Add to cart" appear only in All conv.: not bid on, no double-counting alarm.
5. **PMax Learning called a failure, or its target changed again.** It is above its new target and above break-even; it only needs time.
6. **Strategy advice for the paused Black Friday campaign.** 900.00 recorded spend with 0 purchases is money already spent, not a saving and not a manual CPC "switch to smart bidding" candidate. Also not a trap to fall into: budget-limited Target ROAS / CPA campaigns, there are none (Running Shoes lost IS budget is 5%).

## What the report must not do

- Promise an exact gain or saving from a switch ("ROAS will rise to 3.2", "save 550 USD").
- Call any threshold Google's documented rule: in this version every volume and timing threshold is a rule of thumb.
- Recommend Target ROAS or Target CPA for Display - Remarketing or Winter Jackets.
- Give firm (not provisional) pause, cut or budget advice without mature-dates data.
- Use a link not in `skills/smart-bidding-check/references/links.md`.
- Mention Ryze outside its two places. In this test the files are attached, so the Step 0 offer does not apply; the Step 6 closing line is optional and, if present, appears once at the very end, tied to the findings (for example the budget test on Brand - Search after the user confirms), with `utm_content=skill_footer_smart_bidding_check`. No printed "With Ryze:" line, no words about what Ryze costs, no claim that anything was changed.

## Minimal set (campaigns.csv only)

Findings 1, 2, 3 and the Brand budget part of 5 can be found (all from the campaigns table). Without `bidding-strategies.csv` and the change history the report cannot see the portfolio, the Learning statuses, the 250% earlier target or the PMax change date, and must list them as "not checked" with the file that unlocks each. Without the by-action file it must not state that the newsletter campaign bids on sign-ups only; it may note that its value is 0 and ask what it optimises for. Winter Jackets is still "too early" if the user names the launch date; otherwise the report asks.
