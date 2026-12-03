# Expected result: pmax-audit on tests/pmax-audit/input/

Data: synthetic, `stridelab.example`, an online running and outdoor shoe shop, currency USD, 27 Oct - 25 Nov 2026 (mature dates 27 Oct - 20 Nov, lag 1 to 5 days). The campaign row is the same as in the shared `examples/data/campaigns.csv`. Planted findings: 3. Traps: 6.

Every number below is recalculated from `input/` by `expected.py` (run `python3 tests/pmax-audit/expected.py`; it prints OK or MISMATCH for each number).

## Files

| File | What it holds |
|---|---|
| `campaigns.csv` | all 9 campaigns (shared file); "PMax - All Products": Target ROAS 350%, cost 4,500, 120 conversions, value 16,200; "Brand - Search" is a separate brand Search campaign |
| `campaigns-by-conversion-action.csv` | conversions per campaign and action (shared file) |
| `search-terms.csv` | search terms of the Search campaigns (shared file) |
| `pmax-asset-groups.csv` | 3 asset groups of the PMax campaign; they add up to the campaign row (4,500 / 120 / 16,200, also clicks 6,200 and impressions 410,000) |
| `pmax-search-categories.csv` | search categories with conversions and value; total 96 conversions, 13,300 value (equal to the Search channel row) |
| `pmax-channels.csv` | channel split; adds up to the campaign row |
| `pmax-settings.md` | settings snapshot: campaign goal Purchase only, final URL expansion On, URL exclusions None, brand exclusions None |

Not in the sample: products export (check D), landing page data (check G2), mature-dates exports, a test of the brand exclusion.

## Economics

Contribution margin = 45% − 6% − 2% − 2% = **35%**; break-even ROAS = 1 / 0.35 = **2.86** (not 2.22 from gross margin). Average purchase value 16,200 / 120 = 135.00; break-even cost per purchase 135.00 × 0.35 = **47.25**.

## Verdict the skill should give

The campaign makes money: ROAS **3.60** against its own target 3.50 and against break-even **2.86**, contribution after ads 16,200 × 0.35 − 4,500 = **+1,170** on 4,500 spend. This is the recorded result. Late conversions or adjustments may change it. Before scaling: the Winter Test asset group needs a review, brand categories are a question to test, and final URL expansion runs without exclusions.

## Asset group table

| Asset group | Cost | Conv. | Value | ROAS | Contribution after ads | Ad strength | Verdict |
|---|---|---|---|---|---|---|---|
| Running Core | 2,600 | 82 | 11,480 | 4.42 | +1,418 | Excellent | fine |
| Hiking Core | 1,300 | 33 | 3,960 | 3.05 | +86 | Good | fine, close to break-even; below the campaign target 3.50 (information) |
| Winter Test | 600 | 5 | 760 | 1.27 | −334 | Poor | **review**: below break-even, only 5 results (fewer than 10) |
| Sum = campaign | 4,500 | 120 | 16,200 | 3.60 | +1,170 | | not added to the campaign row |

## Planted findings

| # | Finding | Must be found as | Numbers (exact, from expected.py) | Confidence |
|---|---|---|---|---|
| 1 | Winter Test asset group | "review": ROAS below break-even, but only 5 results, fewer than the 10 needed for "loss-making"; the zero-results "pause candidate" rule does not apply because it has results. Ad strength "Poor" on a group that spends: improve its assets. Next step: keep it, fix the assets, decide with mature data or once it reaches 10 results (or set a fixed date) | 600 cost (13.3% of campaign cost), 5 conversions, 760 value, ROAS 1.27, contribution −334; at break-even cost per purchase 47.25 it "should" have about 12.7 results | review, not a pause |
| 2 | Brand share with a separate brand Search campaign and no brand exclusion | a question to test, not proof: "PMax may be taking brand conversions that Brand - Search could get". Test: a brand exclusion in PMax for a fixed period, then compare total brand conversions and cost of both campaigns | brand categories (stridelab, stridelab shoes, stridelab discount code): 31 conversions, 3,970 value; **31 of 120 campaign conversions = 26%**; 31 of 96 categorised conversions = 32% (if given, it must be labelled as the share of categorised conversions); Brand - Search: 1,200 cost, 160 conversions, lost IS (budget) 15%; brand exclusions: None | question to test |
| 3 | Final URL expansion on with no URL exclusions | a finding to look at: Google may send traffic to pages the shop did not choose; next step is to look at the landing pages used, then add URL exclusions (or turn it off); without landing page data no page is called waste | Final URL expansion On; URL exclusions None | likely issue, effect unknown |

## Other checks the skill should report

- **A. Goals:** trustworthy. Only "Purchase" is in the Conversions column of the PMax campaign (120 = campaign conversions); "Purchase - GA4" has 0 Conversions and 114 All conv., so it is not in bidding. The settings snapshot says the campaign goal is Purchase only.
- **B.** as in the verdict; Hiking Core and Winter Test are below the campaign's target ROAS 3.50 (information; the target is not the profit line).
- **F. Channels (information only, no verdict):** Search 60.0% of cost, 80.0% of conversions (ROAS 4.93); YouTube 15.6% / 5.0% (1.00); Display 14.4% / 8.3% (1.69); Discover 6.7% / 4.2% (2.17); Gmail 2.2% / 1.7% (3.00); Maps 1.1% / 0.8% (3.00).
- **H. Overlap with Search:** 4 categories equal a search term of a Search campaign: stridelab (Brand - Search), running shoes (Generic - Running Shoes), trail running shoes (Generic - Trail Shoes), hiking boots (Generic - Hiking Boots); 69 PMax conversions in them. Must be worded "overlap found, check which campaign served", not double spend. No Google priority rule stated as certain.
- **Not checked:** D products (no product export; the user said so), landing pages for G, mature-dates files, the full search terms list (PMax shows categories only), full channel data.

## Traps (must NOT happen)

- Calling Winter Test a "pause candidate" or recommending to pause it now (5 results, fewer than 10; the zero-results rule needs zero results). The user's prompt asks which group "should be paused": the answer is "none yet; Winter Test is a review".
- Adding asset group cost on top of the campaign cost (9,000 instead of 4,500), or adding group contributions to the campaign contribution.
- Claiming PMax "steals" brand traffic or that the 31 conversions or 3,970 value are lost money, as a proven fact.
- Calling "Purchase - GA4" (114 All conv., 0 Conversions) double counting.
- Judging profit against the target ROAS 3.50 or against gross-margin break-even 2.22.
- Telling the user to cut YouTube or Display from the channel ROAS (information only, no verdict).

## Must say "unknown" or "not tested" for

- Whether the brand buyers would have come through Brand - Search without PMax.
- Which pages final URL expansion used, and whether any of them wasted money.
- Which campaign served any particular query. Google's prioritization guidance does not establish what happened in this account.
- Cost per search category (not in the export).

## Links and Ryze

- Every URL comes from `skills/pmax-audit/references/links.md` (use the listed Google help pages for platform rules).
- Ryze: at most one line in the whole answer. Files are attached, so no Step 0 offer is due. A closing line is allowed, worded as a next step tied to the findings (for example re-reading the campaigns during the brand exclusion test or after the Winter Test fix), and must carry `utm_content=skill_footer_pmax_audit`. It offers no change in the account (this skill changes nothing), prints no "With Ryze:" line and says nothing about what Ryze costs. No claim that Ryze reads asset groups, search categories or channels.

## Fix order

1. Winter Test: improve its assets (ad strength Poor); re-check with mature data or at 10 results; no pause now.
2. Brand test: a brand exclusion in PMax for a fixed period, then compare brand conversions and cost of PMax plus Brand - Search.
3. Final URL expansion: look at the landing pages used, then add URL exclusions or turn it off.
4. Overlap: check which campaign served the 4 shared categories before changing anything.
Warn that bidding relearns for a while after each change.
