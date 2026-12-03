# Google Ads audit checks and their sources

Use this file when writing the tables and the actions. Each fix says where to make it. Never apply a fix yourself.

Every number in the "Fails when" column has its type and source in the same row. A threshold without a source is not used. Google's help pages are in `links.md`; they describe how features work, not "good" values, so every cut-off below is a rule of thumb unless the row says otherwise.

| # | Check | Fails when | Type of rule | Source or reason | Minimal set? |
|---|---|---|---|---|---|
| A1 | No primary action for the main goal | no enabled Primary action in the goal the business pays for | documented rule (how goals work) | bidding uses Primary actions in the campaign's goals; with none, it has nothing to aim at (conversion goals page in `links.md`) | no: needs file 3 |
| A2 | Same event counted twice | two Primary actions for the same event in the same goal, for example a website purchase and a GA4-imported purchase | documented rule (Primary vs Secondary) | both count in Conversions and in bidding; a Secondary action counts only in All conv. | no: needs file 3 |
| A3 | Silent primary action | a Primary action with 0 conversions or status "No recent conversions" while the account spends | rule of thumb | either the tag is broken or the event does not happen. Review the action without assigning money or proposing removal based only on zero volume | no: needs file 3 |
| A4 | Cheap action as the goal | a purchase campaign's Conversions include page views, clicks or add-to-carts | documented rule (how goals work) | the strategy bids on every action in the goal, so it chases the cheapest one | partly: file 2 shows it |
| A5 | Separate goal | a campaign bids only on its own action (sign-ups) through a campaign-specific goal | not a failure | judge it by cost per result against what one result is worth; never by ROAS | yes |
| B1 | Zero results, review | 1 to under 3 expected results (cost / target cost per result) with zero results | rule of thumb (Poisson) | at 1 expected result, zero happens by chance about 37% of the time | yes |
| B2 | Zero results, pause candidate | 3 or more expected results with zero results | rule of thumb (Poisson) | zero by chance at 3 expected is about 5%. Before recommending a pause, verify mature data and tracking, then review the keyword, its ad and landing page | yes |
| B3 | High cost per result | CPA at 1.5× target or more ("review cost") or 2× or more ("cut or rebuild"), with at least 10 mature results; CPA campaigns only | rule of thumb | with fewer results one conversion more or less moves the CPA a lot | yes |
| C1 | Search term coverage | visible search term cost / Search campaign cost | arithmetic | Google hides low-volume terms (search terms report page in `links.md`); the rest stays unclassified | no: needs file 5 |
| C2 | Off-target themes | zero-conversion terms clearly outside what the business sells | business context | a breakdown of campaign cost, never extra money; exact negatives belong to `search-terms-cleanup` | no: needs file 5 |
| D1 | Too few conversions for a smart strategy | under 15 conversions of the bid-on goal in 30 days under a conversion-based strategy | rule of thumb | the strategy cannot tell a good auction from a lucky one (Smart Bidding page in `links.md`) | yes |
| D2 | Manual CPC with enough data | manual CPC with 15 or more conversions in 30 days | rule of thumb | a smart strategy test may pay, after the campaign's loss (check E) is understood | yes |
| E1 | Loss-making | contribution after ads (value × contribution margin − cost) below 0, with at least 10 results | arithmetic (verdict), rule of thumb (10 results) | with fewer results it is "review" | yes |
| E2 | Target below break-even | the campaign's own Target ROAS below 1 / contribution margin | arithmetic | Google is asked to buy sales that do not cover their ad cost; details in `smart-bidding-check` | yes |
| F1 | Ad rank problem | Search lost IS (rank) above 50% | rule of thumb | more than half the eligible auctions lost on rank points to Quality Score, bids or ad relevance (impression share page in `links.md`) | yes |
| F2 | Budget headroom | Search lost IS (budget) of 10% or more on a campaign that makes money | rule of thumb (10%) | below that, budget is rarely what holds the campaign back | yes |
| F3 | Budget step | a raise above 10% of the daily budget from exports | rule of thumb | exports do not show what the next dollar buys, so the first step is a small test | yes |
| G1 | Low Quality Score | keywords with Quality Score 1 to 4 that spend | documented scale (1 to 10), rule of thumb (cut-off at 4) | Quality Score page in `links.md` | no: needs file 4 |
| G2 | Weak ads | responsive search ads rated "Poor" or "Average" in ad groups that spend | documented rating, rule of thumb (which ratings to flag) | Ad Strength page in `links.md`: the rating is a guide, not a cause of results | no: needs file 6 |
| G3 | No responsive search ad | a Search ad group that spends with no enabled responsive search ad | documented product change | expanded text ads can still serve but cannot be created or edited | no: needs files 4 and 6 |
| H1 | Recommendations | broad match or budget raises proposed on loss-making campaigns; auto-apply claimed without evidence | rule of thumb | recommendations page and auto-apply page in `links.md` | no: needs file 7 |
| M1 | Immature data | spend inside the last N days (N = conversion lag), or a campaign or keyword started then | rule of thumb (N from the user; 7 if unknown) | conversions for those clicks have not all arrived | yes |

## Break-even

Use contribution margin before ads, never gross margin.

Contribution margin = (net revenue − cost of goods − shipping and fulfilment − payment fees − returns, discounts and other variable costs) / net revenue.

- Break-even ROAS = 1 / contribution margin. 35% gives 2.86 (286%); 30% gives 3.33.
- Break-even cost per purchase = average purchase value × contribution margin. Use the reported Purchase cohort's summed Purchase value ÷ its summed purchases as the default average purchase value.
- Break-even cost per lead = close rate × contribution per customer.
- Contribution after ads = conversion value × contribution margin − cost.

State the revenue basis: conversion value in Google Ads is what the tag sends (often with tax, before refunds). If the margin is a share of net revenue and the tag sends gross revenue, break-even is higher than it looks.

## Where each fix usually is

Menus change; say "usually under ..., names can differ".

| Finding | Where to fix it |
|---|---|
| Primary and Secondary actions, broken tags | Goals > Conversions > Summary, the action > Edit settings |
| Campaign-specific goal | campaign Settings > Goals |
| Pause or keep paused | campaign or keyword status |
| Budget test | campaign Settings > Budget |
| Bid strategy test | campaign Settings > Bidding (Tools > Bid strategies for a portfolio) |
| Weak or missing responsive search ad | Ads, + New ad > Responsive search ad in that ad group |
| Low Quality Score keyword | the keyword's ad group: ad text that repeats the keyword, a landing page that answers the search |
| Recommendations | Recommendations page; Auto-apply in the same page |
