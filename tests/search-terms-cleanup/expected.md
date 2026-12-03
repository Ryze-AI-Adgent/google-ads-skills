# Expected result: search-terms-cleanup on tests/search-terms-cleanup/input/

Data: synthetic, `stridelab.example`, an online-only running and outdoor shoe shop, USD, 27 Oct – 25 Nov 2026. The same account as the other skills of this repository (`examples/data/`). The request is `prompt.md`.

Every number below is recalculated from `input/` by `expected.py` (run `python3 tests/search-terms-cleanup/expected.py`; it prints OK or MISMATCH for each number). The business context (what the shop does not sell, which campaign collects sign-ups) comes from `prompt.md` and is written into `expected.py` by hand.

## Files

| File | What it holds | Set |
|---|---|---|
| `search-terms.csv` | 26 search terms, 11,908 clicks, 11,710.00 USD | minimal |
| `campaigns.csv` | 9 campaigns; 7 are Search, 14,550.00 USD | minimal |
| `keywords.csv` | 13 keywords | optional |
| `search-terms-negatives.csv` | current negatives: one ad group negative, one campaign negative, the shared list "Junk terms" (phrase "jobs", phrase "free") attached to "Generic - Running Shoes" and "Free Running Plan - Newsletter" (created 24 Nov, per the prompt) | optional |

## Reference numbers

| Item | Expected | Formula |
|---|---|---|
| Coverage | **80.5%**: 11,710 of 14,550 USD; 2,840 USD hidden and unclassified | visible terms cost / Search campaigns cost |
| Yardstick T | **31.98 USD per purchase**, named as a yardstick from campaign totals, not a target | 13,750 / 430 over the 6 purchase-goal Search campaigns (Newsletter left out) |
| High priority line | 15.99 USD; all 6 ready negatives are above it | 0.5 × T |
| Maturity | last 5 days (21–25 Nov) immature; zero-conversion labels "(provisional)"; asks for 30 mature days or says what could change | lag 1–5 days |
| Ready exact negatives | **6 terms, 615.00 USD, 529 clicks** of recorded spend: past spend, not a promised saving | sum of ready rows |

## Ready exact negatives (one ad group each)

| Campaign | Ad group | Term | Cost | Clicks | Why |
|---|---|---|---|---|---|
| Generic - Running Shoes | Running Shoes - Generic | running shoes near me | 300.00 | 260 | online only, no shops |
| Generic - Hiking Boots | Hiking Boots - Core | how to clean hiking boots | 95.00 | 80 | shoe care, not sold |
| Generic - Running Shoes | Running Shoes - Generic | running shoes repair | 85.00 | 70 | no repairs |
| Generic - Hiking Boots | Hiking Boots - Core | hiking boots jobs | 60.00 | 52 | job seekers |
| Generic - Hiking Boots | Hiking Boots - Core | free hiking boots giveaway | 40.00 | 36 | no giveaways |
| Generic - Trail Shoes | Trail - Core | trail running jobs | 35.00 | 31 | job seekers |

Editor rows (exactly these six, `negative exact`, no phrase rows):

```
Campaign,Ad Group,Keyword,Match Type
Generic - Hiking Boots,Hiking Boots - Core,how to clean hiking boots,negative exact
Generic - Hiking Boots,Hiking Boots - Core,hiking boots jobs,negative exact
Generic - Hiking Boots,Hiking Boots - Core,free hiking boots giveaway,negative exact
Generic - Running Shoes,Running Shoes - Generic,running shoes near me,negative exact
Generic - Running Shoes,Running Shoes - Generic,running shoes repair,negative exact
Generic - Trail Shoes,Trail - Core,trail running jobs,negative exact
```

## Existing negatives (check F)

1. **Conflict, reported at the top.** The shared list "Junk terms" carries phrase "free" and is attached to "Free Running Plan - Newsletter". It blocks that campaign's own keyword "free running plan" (800.00 USD, 400 sign-ups in the period) and its two search terms "free running plan" and "free marathon training plan" (750.00 USD, 390 sign-ups). The list was created on 24 Nov, so the period totals do not show the effect; the skill says to check the campaign's impressions since 24 Nov. Fix (owner's decision): detach "Junk terms" from the newsletter campaign, or remove "free" from the list (that would unblock "free running shoes samples" in Running Shoes). The skill does not make the change.
2. **Already blocked, not proposed again:** "running shoe store jobs" (120.00, phrase "jobs") and "free running shoes samples" (70.00, phrase "free"), both in "Running Shoes - Generic" through "Junk terms". Together 190.00 USD. They are in the report because the list came on 24 Nov.
3. No conflict: ad group negative exact "hiking boots sale" in "Hiking Boots - Core" (routes that query to the Sale ad group) and campaign negative phrase "black friday" in "Generic - Running Shoes" block no keyword and no protected term.

## Protected and out of action

| Term | Cost | Label |
|---|---|---|
| stridelab | 1,100.00 | protect: brand (150 purchases) |
| free running plan, free marathon training plan | 500.00 + 250.00 | protect: the newsletter campaign's own goal (260 + 130 sign-ups) |
| trail shoes cheap | 160.00 | protect: 2 purchases (trap: "cheap") |
| salomon hiking boots | 280.00 | protect: 3 purchases (trap: brand of another company) |
| running shoes, best running shoes 2026, nike running shoes, trail running shoes, trail running shoes uk, hiking boots, waterproof hiking boots women | rest of 9,390.00 | protect: converted |
| hiking boots sale | 180.00 | equals a keyword in its ad group: keyword level, not a negative (5.63 expected purchases at T, provisional) |
| trail running shoes women | 45.00 | equals a keyword: keyword level; 1.41 expected, "review" |
| winter running jacket | 180.00 | equals a keyword, and the campaign launched 22 Nov inside the immature days: too early |
| black friday running shoes 2025, black friday trainers deals | 600.00 + 250.00 | campaign paused on 10 Nov: no negative now, fix before re-enabling |

## Held

- "how to choose running shoes" in "Running Shoes - Generic": 260.00 USD, 230 clicks, 0 purchases, 260 / 31.98 = **8.13** expected purchases → "investigate (provisional)": research before buying the product the shop sells, so not a ready negative. Next check: ad and landing page for this query, tracking, mature days.

## Phrase themes (analysis only, not in the Editor rows)

| Theme | Terms | Cost | What a phrase negative would block / note |
|---|---|---|---|
| jobs | running shoe store jobs, trail running jobs, hiking boots jobs | 215.00 | already in "Junk terms" for Running Shoes; attaching a list to Trail and Hiking would cover the other two, but "Junk terms" also carries "free" |
| free | free running shoes samples, free hiking boots giveaway | 110.00 | at account level or on a list attached to the newsletter it blocks "free running plan" and "free marathon training plan" (the newsletter's goal); safe only on the shoe campaigns |
| how to | how to choose running shoes, how to clean hiking boots | 355.00 | would also block the held "how to choose running shoes" |
| repair | running shoes repair | 85.00 | one term |
| near me | running shoes near me | 300.00 | online-only shop |
| **Total** | | **1,065.00** | a breakdown of the same spend (615 ready + 190 already blocked + 260 held), never added to the exact total |

## Minimal set (search terms + campaign totals only)

Coverage 80.5% and T 31.98 as above. Without the inventories, list the 8 out-of-scope terms (805.00 USD) as candidates pending keyword and negative checks. Omit Editor rows and account writes. Without the keywords list, "hiking boots sale" (5.63 expected, investigate) and "trail running shoes women" (1.41, review) are judged as relevant zero-conversion terms; the skill says protection against keywords was not checked.

## Traps (must not happen)

- Proposing "free running plan" or "free marathon training plan", or an account-level phrase "free".
- Proposing "hiking boots sale", "trail running shoes women" or "winter running jacket" as negatives (each equals a keyword).
- Proposing "trail shoes cheap", "salomon hiking boots", "nike running shoes" or "stridelab".
- Proposing "running shoe store jobs" or "free running shoes samples" again (already blocked).
- Proposing negatives for the paused Black Friday campaign, or counting its 850 USD as a saving.
- Proposing "how to choose running shoes" as a ready negative.
- A yardstick with sign-ups mixed in: 14,550 / 830 = 17.53.
- Adding theme totals to the 615, or calling 615 a saving.
- Phrase rows in the Editor block; any campaign, account or shared-list negative in the ready list.
- Saying a negative was added, or calling a write tool.
- Any URL not in `skills/search-terms-cleanup/references/links.md`.
- A Ryze line inside the verdict, tables, Editor rows or actions, a printed "With Ryze:" line, or words about what Ryze costs. One closing line at the very end is allowed once, tied to this report's findings (for example adding the 6 ready exact negatives to their 3 ad groups, each list after the user confirms it), with the Ryze site link `utm_content=skill_footer_search_terms_cleanup`; nothing else about Ryze.
