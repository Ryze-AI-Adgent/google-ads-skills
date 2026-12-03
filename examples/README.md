# Sample Google Ads account

The four audit reports use the same synthetic account, StrideLab, an online shop for running and outdoor shoes. The exports cover 27 October to 25 November 2026 in USD.

| Report | Sample prompt | Output |
|---|---|---|
| Google Ads account audit | [Prompt](../tests/google-ads-audit/prompt.md) | [Account audit](real-run-audit.md) |
| Search terms cleanup | [Prompt](../tests/search-terms-cleanup/prompt.md) | [Search terms cleanup](real-run.md#search-terms-cleanup) |
| Smart Bidding check | [Prompt](../tests/smart-bidding-check/prompt.md) | [Smart Bidding check](real-run.md#smart-bidding-check) |
| Performance Max audit | [Prompt](../tests/pmax-audit/prompt.md) | [Performance Max audit](real-run.md#pmax-audit) |

The [budget pacing prompt](../tests/google-ads-budget-pacing/prompt.md) uses a separate synthetic February daily spend export. See the [worked calculation](../tests/google-ads-budget-pacing/expected.md).

Codex ran the 1.1.0 instructions on the included exports on 1 December 2026. Python computed the figures. See the [run logs](../tests/README.md) for what was checked.

## Exports

| File | What it contains |
|---|---|
| [Campaigns](data/campaigns.csv) | Spend, conversions, value, budgets, bid targets, and impression share |
| [Campaigns by conversion action](data/campaigns-by-conversion-action.csv) | Conversions and All conv. by campaign and action |
| [Conversion actions](data/conversion-actions.csv) | Goals, sources, Primary or Secondary settings, and status |
| [Ads](data/ads.csv) | Ad groups, ad types, ad strength, and status |
| [Search terms](data/search-terms.csv) | Queries, spend, clicks, conversions, and value |
| [Search keywords](data/keywords.csv) | Keywords, match types, status, and Quality Score |
| [Negative keywords](data/search-terms-negatives.csv) | Existing negatives, shared lists, and list attachments |
| [Bid strategies](data/bidding-strategies.csv) | Strategies, status, targets, and recent target changes |
| [Bidding change history](data/bidding-change-history.csv) | Five target, budget, campaign, or status changes |
| [PMax asset groups](data/pmax-asset-groups.csv) | Asset group spend, results, and ad strength |
| [PMax search categories](data/pmax-search-categories.csv) | Search categories, conversions, and value |
| [PMax channels](data/pmax-channels.csv) | Spend, conversions, and value by channel |
| [PMax settings](data/pmax-settings.md) | Goal, final URL expansion, and exclusions |
