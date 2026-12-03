# Google Ads audit

The biggest recorded loss is **1,350 USD in Generic - Hiking Boots**. Three campaigns lost 2,515 USD after ad spend. The paused Black Friday campaign spent another 900 USD without a purchase. That puts **3,415 USD at stake** across campaign rows. The last five days, 21-25 November, can still receive conversions. Confirm the results on mature dates before making changes.

## Tracking and goals

| Action | Source | Setting | What the exports show |
|---|---|---|---|
| Purchase | Website | Primary | The purchase action recorded in the campaigns’ Conversions column |
| Purchase - GA4 | GA4 | Secondary | Appears in All conv. only |
| Add to cart | Website | Secondary | Appears in All conv. only |
| Newsletter signup | Website | Primary | The newsletter campaign has 400 sign-ups at 2.00 USD each |
| Phone call clicks | Website | Primary | No recent conversions. Check whether calls are expected in Goals > Conversions. |

The purchase totals show no duplicate purchase action in Conversions. These exports do not verify whether the purchase tag reliably records orders. The newsletter has its own goal. Its six reported purchases are in All conv. only.

A 45% gross margin minus 6% for shipping and fulfilment, 2% for payment fees, and 2% for returns and discounts leaves **35% before ads**. Break-even ROAS is 1 ÷ 0.35 = **2.86**. The purchase campaigns recorded 560 purchases worth 59,700 USD on 19,250 USD of spend. The spend includes 900 USD from paused Black Friday and 250 USD from new Winter Jackets. The newsletter has a separate goal and is outside this cohort. Average recorded purchase value is 106.61 USD (59,700 USD ÷ 560), which gives a **37.31 USD** break-even cost per purchase. These estimates assume the reported revenue uses the same tax and refund basis as the margin.

## Where the spend went

| Campaign | Spend | Purchases | ROAS | Recorded loss | What to do |
|---|---:|---:|---:|---:|---|
| Generic - Hiking Boots | 2,400 USD | 20 | 1.25 | 1,350 USD | Check keywords and ads before testing a bid strategy. |
| Display - Remarketing | 1,000 USD | 10 | 1.10 | 615 USD | Check the audience and offer. Ten results leave little data for Smart Bidding. |
| Generic - Trail Shoes | 3,000 USD | 100 | 2.33 | 550 USD | Keep the current budget. Review the high-spend keywords and test value-based bidding after the data matures. |
| Black Friday 2025 - Old Promo | 900 USD | 0 | 0.00 | 900 USD | Already paused. Fix it before re-enabling it. |

Contribution after ads is recorded conversion value × 35% minus ad spend. The paused campaign spent about 24.1 times the break-even cost per purchase without a result. The new Winter Jackets campaign launched on 22 November. Its 250 USD is too recent to judge and stays outside the loss total.

Start with these keywords. Their costs are already in the campaign rows.

| Keyword | Cost | Clicks | Purchases | What stands out |
|---|---:|---:|---:|---|
| hiking boots | 1,600 USD | 1,250 | 12 | ROAS 1.125 and 970 USD below break-even. |
| hiking boots sale | 300 USD | 250 | 0 | 300 USD ÷ 37.31 USD = 8.04 expected purchases. Provisional pause candidate. Check tracking, the keyword, its ad, and landing page on mature dates first. |
| trail shoes | 755 USD | 670 | 15 | ROAS 1.39 and 387.50 USD below break-even. |
| running shoes | 3,500 USD | 2,900 | 80 | ROAS 2.74 and 140 USD below break-even. Quality Score is 3. |
| trail running shoes women | 45 USD | 30 | 0 | 1.21 expected purchases. Review only. |

Visible Search terms cover **80.5%** of Search spend (11,710 USD ÷ 14,550 USD). That includes 805 USD on clearly out-of-scope terms about nearby shops, jobs, repairs, shoe care, samples, or giveaways. This spend is part of the campaign totals. Use `search-terms-cleanup` to check existing negatives and prepare exact matches.

## Bidding, budgets, and ads

| Campaign | Strategy | Search impression share lost to budget / rank | Finding |
|---|---|---|---|
| Brand - Search | Maximize conversions | 15% / 1% | ROAS 12.00 and 3,840 USD after ad spend. Consider a budget test from 42 USD to no more than 46.20 USD per day after checking mature results. |
| Generic - Running Shoes | Target ROAS 300% | 5% / 60% | Recorded ROAS 3.00 and 300 USD after ads. Review Ad Rank before adding budget. |
| PMax - All Products | Target ROAS 350% | - | Recorded ROAS 3.60 and 1,170 USD after ads. Use `pmax-audit` for asset groups and brand share. |
| Generic - Trail Shoes | Maximize conversions | 30% / 12% | Losing money against break-even. Keep the current budget. |
| Free Running Plan - Newsletter | Maximize conversions | 4% / 34% | 2.00 USD per sign-up. Confirm what a sign-up is worth. |
| Black Friday 2025 - Old Promo | Manual CPC | Under 10% / 59% | Keep paused. |
| Generic - Hiking Boots | Manual CPC | 3% / 50% | Twenty purchases can support a test without a target once the keyword and ad issues are addressed. |
| Display - Remarketing | Maximize conversions | - | Ten purchases. Check the audience and offer before changing the strategy. |
| Search - Winter Jackets (new) | Maximize conversions | 8% / 40% | Too early. |

Keywords with Quality Score 1-4 account for **5,700 USD of 14,550 USD** in keyword spend (39.2%). That includes the paused Black Friday campaign’s 900 USD. Start with `running shoes` at 3,500 USD and `nike running shoes` at 1,000 USD. The responsive search ad in Running Shoes - Generic has Poor ad strength and recorded 5,000 USD of spend. Running Shoes - Competitors has an Average ad at 1,000 USD. Hiking Boots - Sale spent 300 USD with an expanded text ad and no enabled responsive search ad.

## What to do first

1. Re-export 27 October to 20 November for the campaign, keyword, and search term checks. Confirm the purchase tag and revenue settings.
2. In Search keywords, review `hiking boots sale` and the Sale ad group's ad and landing page. Consider a pause only if the signal holds on mature dates and Purchase tracking works.
3. Review Display targeting and the offer. Keep the current Trail Shoes budget and review `trail shoes` before testing value-based bidding.
4. In Running Shoes, review the ads and landing pages that serve the low-Quality Score keywords. The 60% impression share lost to rank makes this the first reach issue to investigate.
5. Check whether Brand - Search still qualifies on mature dates with working tracking. A future test would cap the budget at 46.20 USD per day. Wait two weeks plus the conversion lag to judge any such test.

The exports cover the Search keyword spend but omit some search terms. The Recommendations export and a mature-dates export were unavailable. There is no bid strategy status report in this audit. Use `smart-bidding-check` for recent changes and learning status.
