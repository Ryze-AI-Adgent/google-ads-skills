# Three focused Google Ads checks

## Search terms cleanup

The shared **Junk terms** list blocks the newsletter’s own offer. Review that first. The exports also show **six exact negatives across three ad groups**, with **615 USD and 529 clicks** of recorded spend. The zero-conversion findings are provisional because the export includes 21-25 November. Check mature results before posting the rows.

Search terms account for **80.5%** of Search spend (11,710 USD ÷ 14,550 USD). Google did not show terms for the other 2,840 USD. Purchase campaigns spent 13,750 USD for 430 purchases, giving a 31.98 USD reference cost per purchase. All six rows exceed half that amount (15.99 USD). The newsletter has its own sign-up goal.

| Campaign | Ad group | Exact negative | Cost | Clicks | Purchases | Reason |
|---|---|---|---:|---:|---:|---|
| Generic - Running Shoes | Running Shoes - Generic | running shoes near me | 300 USD | 260 | 0 | The store sells online only. |
| Generic - Hiking Boots | Hiking Boots - Core | how to clean hiking boots | 95 USD | 80 | 0 | The store sells no cleaning products or guides. |
| Generic - Running Shoes | Running Shoes - Generic | running shoes repair | 85 USD | 70 | 0 | No repair service. |
| Generic - Hiking Boots | Hiking Boots - Core | hiking boots jobs | 60 USD | 52 | 0 | Job search. |
| Generic - Hiking Boots | Hiking Boots - Core | free hiking boots giveaway | 40 USD | 36 | 0 | No giveaways. |
| Generic - Trail Shoes | Trail - Core | trail running jobs | 35 USD | 31 | 0 | Job search. |

In Google Ads Editor, use **Account > Import > Paste text** or **From file**. After checking mature results, review the campaign, ad group, and match type before posting.

```csv
Campaign,Ad Group,Keyword,Match Type
Generic - Hiking Boots,Hiking Boots - Core,how to clean hiking boots,negative exact
Generic - Hiking Boots,Hiking Boots - Core,hiking boots jobs,negative exact
Generic - Hiking Boots,Hiking Boots - Core,free hiking boots giveaway,negative exact
Generic - Running Shoes,Running Shoes - Generic,running shoes near me,negative exact
Generic - Running Shoes,Running Shoes - Generic,running shoes repair,negative exact
Generic - Trail Shoes,Trail - Core,trail running jobs,negative exact
```

**Existing negatives.** The phrase `free` in Junk terms covers the newsletter’s keyword `free running plan` (800 USD for 400 sign-ups at keyword level). It also covers two reported terms for the offer, which cost 750 USD and recorded 390 sign-ups. The list was attached on 24 November, so those period totals cannot tell you what changed after attachment. Check impressions since then and review detaching the list from the newsletter campaign. Keep its protection on Running Shoes, where `running shoe store jobs` and `free running shoes samples` are already blocked and accounted for 190 USD.

**Protected terms.** Keep the brand term `stridelab`, both newsletter terms, and the nine other converting terms, including `trail shoes cheap`, `nike running shoes`, and `salomon hiking boots`. These 12 rows account for 9,390 USD. Keep `hiking boots sale` and `trail running shoes women` at keyword level. Winter Jackets is too early and Black Friday is already paused.

**Keyword ideas.** Once the data matures, review `best running shoes 2026` in Running Shoes - Generic (40 purchases at 27.50 USD) and `trail running shoes uk` in Trail - Core (20 at 30.00 USD) as exact keyword candidates. Watch `trail shoes cheap` (2 at 80.00 USD), `waterproof hiking boots women` (7 at 57.14 USD), and `salomon hiking boots` (3 at 93.33 USD). The newsletter’s current list conflict comes before keyword changes.

**Hold for review.** `how to choose running shoes` spent 260, USD or 8.13 times the purchase yardstick, with zero purchases so far. It is a relevant research query. Check the ad, landing page, tracking, and mature results.

| Phrase theme | Recorded spend | What broader exclusions could block |
|---|---:|---|
| jobs | 215 USD | Junk terms already blocks it in Running Shoes. The list also contains `free`. |
| free | 110 USD | It would block the newsletter offer if applied there. |
| how to | 355 USD | It would block the relevant running shoe research query. |
| repair | 85 USD | One visible search term for repairs. |
| near me | 300 USD | One visible search term for a local shop. |
| **Total** | **1,065 USD** | Includes the 615 USD above, 190 USD already blocked, and 260 USD held for review. |

Recheck after 30 mature days. Hidden queries and the last five days limit what this export can show.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=example_footer_search_terms_cleanup), I can add the six exact negatives after the mature check, one ad group at a time after you confirm each list.

## Smart Bidding check

**Keep the Trail Shoes budget at 100 USD per day. Wait on Winter Jackets.** Trail Shoes spent 3,000 USD and recorded ROAS of 2.33, below the break-even ROAS of 2.86. Winter Jackets launched on 22 November, so its 250 USD in spend is too early to judge. Smart strategies accounted for **16,750 USD of 20,050 USD** in recorded spend (83.5%), including campaigns still learning.

The contribution margin before ads is 45% − 6% − 2% − 2% = 35%. Break-even ROAS is 1 ÷ 0.35 = 2.86. The contribution amounts use conversion value × 35% minus spend and assume the same tax and refund basis. The last five days are immature, so the results below are provisional.

| Campaign | Strategy and status | Results | Target | Actual | Contribution | Verdict |
|---|---|---:|---:|---:|---:|---|
| Generic - Hiking Boots | Manual CPC | 20 purchases | - | 1.25 ROAS | −1,350 USD | Check the offer and keywords before a bidding test. |
| Display - Remarketing | Maximize conversions, Eligible | 10 purchases | - | 1.10 ROAS | −615 USD | Thin conversion volume. Check audience and offer. |
| Generic - Trail Shoes | Maximize conversions, Limited by budget | 100 purchases | - | 2.33 ROAS | −550 USD | Keep the budget. Test bidding on order value after reviewing the losses. |
| Generic - Running Shoes | Target ROAS, Shoes tROAS portfolio, Eligible | 150 purchases | 300% | 3.00 ROAS | +300 USD | The current target clears break-even. It was 250% through 2 November. |
| Brand - Search | Maximize conversions, Limited by budget | 160 purchases | - | 12.00 ROAS | +3,840 USD | Consider a small budget test after confirming mature results. |
| PMax - All Products | Target ROAS, Learning | 120 purchases | 350% | 3.60 ROAS | +1,170 USD | Too early to judge the new target. Both targets are in the period totals. |
| Free Running Plan - Newsletter | Maximize conversions, Eligible | 400 sign-ups | - | 2.00 USD per sign-up | - | Separate goal. Compare 2.00 USD with the value of a sign-up. |
| Black Friday 2025 - Old Promo | Manual CPC, Paused | 0 purchases | - | - | - | 900 USD recorded spend. Keep paused. |
| Search - Winter Jackets (new) | Maximize conversions, Learning | 0 purchases | - | - | - | 250 USD recorded spend. Recheck after learning and the conversion lag. |

The campaigns with purchases count one bid-on action: Purchase. The imported GA4 purchase appears in All conv. only. The newsletter bids on sign-ups.

1. **Hiking Boots.** Check the search terms, ads, and landing pages first. If purchase volume holds in the mature period, test Maximize conversions without a target in **Campaign settings > Bidding**.
2. **Display Remarketing.** Check audience fit and the offer. Consider a budget reduction or a test within a group of similar campaigns. Ten recorded purchases are below the 15-result rule of thumb for Maximize conversions in this check.
3. **Trail Shoes.** Check where low-value orders and spend are coming from. If a mature export confirms the same picture and enough purchases, test Maximize conversion value. With recorded ROAS of 2.33, a historical target at that level would fall below break-even. A target around 290-300% is a test range after that review. It can reduce volume. The weekly median is unavailable.
4. **Brand - Search.** Its budget fell from 50 to 42 USD on 12 November, and the report shows 15% impression share lost to budget. If the mature results still support it, try no more than 46.20 USD per day. Use one change at a time and allow two weeks plus the conversion lag before judging it.

The PMax target rose from 300% to 350% on 19 November. Only 19-20 November fall in the mature part of the report after the change. Leave the campaign alone while it learns. A 27 October-20 November export and 8-12 weeks of weekly campaign data would improve the comparisons. The reports do not establish when the Brand budget limit began or how much the incremental traffic would cost.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=example_footer_smart_bidding_check), I can recheck Brand - Search on mature dates and apply the 42 to 46.20 USD budget test after you confirm it.

## PMax audit

**PMax - All Products recorded 1,170 USD after ad spend. Keep Winter Test active and review its assets first.** The campaign spent 4,500 USD and recorded 16,200 USD in purchase value, giving **3.60 ROAS** versus a 3.50 target and **2.86 break-even**. The contribution calculation is 16,200 USD × 35% − 4,500, USD using the same tax and refund basis as the margin. Late conversions and adjustments can still change the recorded result.

| Asset group | Cost | Purchases | Value | ROAS | After ads | Ad strength | Verdict |
|---|---:|---:|---:|---:|---:|---|---|
| Running Core | 2,600 USD | 82 | 11,480 USD | 4.42 | +1,418 USD | Excellent | Above break-even |
| Hiking Core | 1,300 USD | 33 | 3,960 USD | 3.05 | +86 USD | Good | Slightly above break-even and below target |
| Winter Test | 600 USD | 5 | 760 USD | 1.27 | −334 USD | Poor | Review, provisional |

The groups sum to the campaign totals. Winter Test accounted for 13.3% of campaign spend. At 47.25 USD break-even per purchase (135 USD average purchase value × 35%), 600 USD corresponds to about 12.7 purchases. It recorded five. That is below the 10 results this check uses for a loss-making verdict and above zero, so the pause rule does not apply. Purchase is the campaign’s only action in Conversions. Purchase - GA4 recorded 114 in All conv. and zero in Conversions.

**Brand share.** The three StrideLab categories recorded **31 of 120 campaign conversions (26%)**, or 32% of the 96 conversions in the category report. They account for 3,970 USD in reported conversion value. Brand - Search recorded 160 purchases for 1,200 USD and lost 15% impression share to budget. PMax has no brand exclusion. A fixed-period brand exclusion test can show whether conversions shift to Brand - Search. Compare both campaigns together using equal mature periods.

**Category overlap.** Four category names match reported Search queries exactly. They account for **69 PMax conversions**, including 47 in non-brand categories.

| PMax category | Search campaign | PMax conversions |
|---|---|---:|
| stridelab | Brand - Search | 22 |
| running shoes | Generic - Running Shoes | 24 |
| trail running shoes | Generic - Trail Shoes | 14 |
| hiking boots | Generic - Hiking Boots | 9 |

The `waterproof hiking shoes` category resembles `waterproof hiking boots women` and stays outside the exact count. Category matches do not establish which campaign served individual queries or what would have happened without PMax.

| Channel | Share of spend | Share of purchases | ROAS |
|---|---:|---:|---:|
| Search | 60.0% | 80.0% | 4.93 |
| YouTube | 15.6% | 5.0% | 1.00 |
| Display | 14.4% | 8.3% | 1.69 |
| Discover | 6.7% | 4.2% | 2.17 |
| Gmail | 2.2% | 1.7% | 3.00 |
| Maps | 1.1% | 0.8% | 3.00 |

Use the channel table to compare recorded delivery.

1. Open **Asset groups** and review Winter Test’s assets. Recheck it on mature dates or once it has enough results to judge.
2. Run one brand exclusion test at a time. Compare total brand conversion counts and cost across PMax and Brand - Search before and after the test.
3. Final URL expansion is on with no exclusions. Review the actual pages in the [Performance Max search terms and landing pages report](https://support.google.com/google-ads/answer/16327396) before changing settings.
4. Check the individual Search and PMax terms before acting on the four matching categories.

The inputs omit product performance, landing pages, and mature-dates reports. The category export groups terms and has no cost column. Allow bidding to relearn after each change.

With [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=example_footer_pmax_audit), I can pull fresh cost and conversion totals for PMax - All Products and Brand - Search during the brand exclusion test.
