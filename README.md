<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-ads-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing</h1>

<p align="center">Audit Google Ads, find negative keywords, review Smart Bidding and Performance Max, and track monthly spend with Claude skills from <a href="https://www.get-ryze.ai/">Ryze AI</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-ads-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

https://github.com/user-attachments/assets/b9dbfff1-d466-432a-b9bf-3aee84bb9160

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Audit Google Ads campaign outcomes | ✅ | ✅ |
| Check search-term waste or budget pacing from supplied reports | ✅ | ✅ |
| Review Performance Max with the evidence provided | ✅ | ✅ |
| Read campaign reports from a connected account | ❌ | ✅ |
| Read conversion actions from a connected account | ❌ | ✅ |
| Read current budget settings from a connected account | ❌ | ✅ |

These skills audit Google Ads from your exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling reports from a connected Google Ads account.

## Overview

Start with Google Ads CSV exports. The five skills cover account audits, search term cleanup, Smart Bidding, Performance Max, and budget pacing.

## Quick start

### Calculate the Purchase snapshot locally

From the repository root, run the command below with Python 3.8 or later. It uses two sample CSVs in USD from 27 October to 25 November 2026. The flags set the Purchase goal and a 35% contribution margin, and identify two campaigns with a known Purchase goal and no purchases in the export.

```text
python -B skills/google-ads-audit/scripts/purchase_snapshot.py tests/google-ads-audit/input/campaigns.csv tests/google-ads-audit/input/campaigns-by-conversion-action.csv --goal Purchase --margin 0.35 --currency USD --start-date 2026-10-27 --end-date 2026-11-25 --confirm-zero-result-campaign "Black Friday 2025 - Old Promo" --confirm-zero-result-campaign "Search - Winter Jackets (new)"
```

The snapshot reports **USD 19,250** in spend, **560** purchases, and **USD 59,700** in reported purchase value. Break-even ROAS is **2.86** and break-even CPA is **USD 37.31**. The report includes **USD 900** in paused-campaign spend and lists it separately. The newsletter campaign is outside the Purchase scope.

For your own exports, use the same account, dates, currency and conversion filters. Keep the English headers and use plain decimal numbers without grouping separators. Use the same revenue basis for conversion value and contribution margin. The calculator compares each campaign's `Conversions` and, when available, `Conv. value` with the sum of all its action rows. Export enough precision for the counts to agree and the values to differ by at most 0.01 reporting-currency units. If the campaign export omits `Conv. value`, the result identifies the action export as its source and marks the value comparison unavailable. The exact action name and your decisions about zero-result campaigns define the cohort. Export rows cannot verify tracking or when conversions matured. The snapshot reports historical spend and break-even thresholds. The full audit below covers the campaign loss findings when the additional data and assumptions support them.

### Run the installed audit

1. [Install the skills](#install). Start with [Google Ads audit](skills/google-ads-audit/SKILL.md) and leave the connector off.
2. Attach all six synthetic CSVs from `tests/google-ads-audit/input/`: [campaigns.csv](tests/google-ads-audit/input/campaigns.csv), [campaigns-by-conversion-action.csv](tests/google-ads-audit/input/campaigns-by-conversion-action.csv), [conversion-actions.csv](tests/google-ads-audit/input/conversion-actions.csv), [keywords.csv](tests/google-ads-audit/input/keywords.csv), [search-terms.csv](tests/google-ads-audit/input/search-terms.csv), and [ads.csv](tests/google-ads-audit/input/ads.csv).
3. Paste the following prompt. Keep the sample result below out of the conversation until the audit finishes.

```text
Use the google-ads-audit skill.

Please audit our Google Ads account. We are stridelab.example, an online running and outdoor shoe shop (online only: no physical shops, no repairs, no job ads, no free samples or giveaways, and we do not sell shoe care products). The currency is USD and the period is 27 Oct - 25 Nov 2026. Attached: campaigns.csv, campaigns-by-conversion-action.csv, conversion-actions.csv, keywords.csv, search-terms.csv and ads.csv.

A purchase is the only thing that pays, except "Free Running Plan - Newsletter", which collects newsletter sign-ups on purpose. Our gross margin is about 45%; shipping and fulfilment cost about 6% of revenue, payment fees 2%, and returns and discounts another 2%. We have no target cost per purchase. Most purchases happen 1 to 5 days after the click. We paused the old Black Friday campaign on 10 Nov and launched "Search - Winter Jackets (new)" on 22 Nov.

Where are we losing money, and what should we fix first?

All the files are attached; check everything they allow.

Use only the attached files.
```

The [worked audit](examples/real-run-audit.md) uses a break-even ROAS of **2.86**. Three active campaigns show a combined **USD 2,515 loss after ad spend**. The report lists **USD 900** of historical spend for the paused campaign separately. The audit ranks findings and does not guarantee savings.

Use `campaigns.csv` alone for an initial check of spend, reported ROAS, and budget metrics. Check conversion goals and results by action before drawing conclusions. The six-file example also covers tracking, keywords, search terms, and ads. Provide the contribution margin and conversion lag to assess profitability.

For a monthly spending target, try the [budget pacing example](tests/google-ads-budget-pacing/expected.md) with its [daily spend CSV](tests/google-ads-budget-pacing/input/daily-spend.csv).

## Install

### Install from an extracted copy

Extract the repository archive to a local folder that contains `.claude-plugin/marketplace.json`. Run these commands in a terminal, replacing the path with that folder's absolute path. This command sequence was verified with Claude Code 2.1.333 in a clean profile.

```text
claude plugin marketplace add "/absolute/path/to/extracted-repository" --scope user --json
claude plugin install google-ads-skills@google-ads-skills --scope user --json
```

### Install from GitHub

Run these commands at the Claude Code prompt.

```text
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills
/plugin install google-ads-skills@google-ads-skills
```

To install from a terminal instead, run `npx skills add Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills -a claude-code`.

**Claude.ai or Claude Desktop.** Copy one folder from `skills/` to a staging directory. Copy `LICENSE` and `NOTICE` into that skill folder and ZIP it so the archive opens to `<skill>/SKILL.md`, with its references and scripts beside it. Enable code execution in Claude. Open **Customize → Skills → + → Create skill → Upload a skill**, then upload one ZIP per skill.

<details>
<summary>Update the skills</summary>

In Claude Code, run `/plugin marketplace update google-ads-skills`, then update the plugin in `/plugin`. For Claude.ai or Desktop, upload the new ZIPs. See the [changelog](.github/CHANGELOG.md).

</details>

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Google Ads audit](skills/google-ads-audit/SKILL.md) | “Audit my Google Ads account.” | Tracking issues, wasted spend, and five actions ranked by money at stake |
| [Search terms cleanup](skills/search-terms-cleanup/SKILL.md) | “Which search terms should I exclude?” | Exact negatives by ad group, Google Ads Editor rows, and keyword ideas |
| [Smart Bidding check](skills/smart-bidding-check/SKILL.md) | “Is my bid strategy right?” | One verdict per campaign and a starting target for eligible tests |
| [Performance Max audit](skills/pmax-audit/SKILL.md) | “Is Performance Max profitable?” | A break-even check, weak asset groups, and the share of conversions in brand search categories |
| [Budget pacing](skills/google-ads-budget-pacing/SKILL.md) | “Are we on pace for this month's Google Ads spend target?” | Spend through the last closed day, gap to plan, and required daily pace |

## What to export

| Check | Start with these Google Ads reports |
|---|---|
| Account audit | Start with Campaigns and Campaigns by conversion action. Add Conversion actions, Keywords, Search terms, and Ads for the six-file scope. |
| Search terms | Search terms and campaign totals. Include keywords and existing negatives to check conflicts before import. |
| Smart Bidding | Campaigns. Add the bid strategy report and change history for status and recent changes. |
| Performance Max | Campaigns and Asset groups. Add search categories to see brand share. |
| Budget pacing | One month's campaign spend by day, normalized to the skill's CSV columns. Provide the campaign IDs, last closed day, monthly target, and currency. |

Use the same dates for each audit report and keep the currency visible.

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

**CSV.** Run any of the five skills from files. The audit still needs business context such as contribution margin and conversion lag.

**[Ryze](https://www.get-ryze.ai/) connector.** Install and authorize the connector separately. The audit, search terms, Smart Bidding, and Performance Max skills can use relevant reports if those tools and fields are available to the connected account. Use exports for missing reports. The sample calculations use CSVs. Check that the reports you need are available in your authorized account. Budget pacing uses the supplied CSV.

### Connect [Ryze AI](https://www.get-ryze.ai/)

In Claude Code, run `/plugin install ryze-connector@google-ads-skills`. In Claude.ai or Desktop, add [Ryze AI from Claude's directory](https://claude.ai/directory/ryze-ai) or add `https://connector.get-ryze.ai/mcp` as a custom connector. Connect Google Ads in [Ryze](https://www.get-ryze.ai/) and start a new chat. [Setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=readme_connect_help)

## Trust

The skills read your exports in Claude. With the connector, account data passes through [Ryze](https://www.get-ryze.ai/). **You stay in control of changes.** You confirm each exact change in chat. Performance Max and budget pacing only read data. Set write and delete tools to **Needs approval**. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=readme_permissions)

## Limits

Google hides some search terms, and recent conversions arrive late. Claude may still need Performance Max reports, current negative keywords, or your margin and conversion lag. See the [sample reports](examples/README.md) and [test instructions](tests/README.md).

## FAQ

<a name="which-claude-skill-should-i-use-to-audit-google-ads"></a>

<details>
<summary>Which Claude skill should I use to audit Google Ads?</summary>

Use **Google Ads audit** for tracking, wasted spend, budgets, keywords, and ads. Use the focused skills for search terms, bidding, Performance Max, or monthly spend pacing.

</details>

<a name="can-claude-read-google-ads-without-exports"></a>

<details>
<summary>Can Claude read Google Ads without exports?</summary>

Use the optional [Ryze](https://www.get-ryze.ai/) connector for live reports. Available campaign, keyword, search term, and conversion data depend on your account permissions and the tools available in your client. All five skills also work from exports.

</details>

<a name="what-is-break-even-roas"></a>

<details>
<summary>What is break-even ROAS?</summary>

Divide 1 by the share of revenue left after variable costs. If that share is 35%, you need about 2.86 in revenue per 1 spent on ads to break even.

</details>

<a name="can-a-performance-max-audit-tell-me-if-it-takes-sales-from-my-brand-campaign"></a>

<details>
<summary>Can a Performance Max audit tell me if it takes sales from my brand campaign?</summary>

It can show how many conversions came from brand search categories and where those categories overlap with Search. To estimate how much shifts to Search, run a brand exclusion test and compare both campaigns.

</details>

<a name="how-do-i-avoid-blocking-searches-that-convert"></a>

<details>
<summary>How do I avoid blocking searches that convert?</summary>

Give **Search terms cleanup** your keyword list and existing negatives. It checks which terms already convert, which match keywords, and whether a shared negative list blocks searches you want.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/) builds and maintains these skills. Support the project by starring it, sharing it, or [using it with Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=readme_sponsor_connect).

## Contributing

If a result looks wrong, send a small sample export with account details removed. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

**Integration guides**  
[Google Ads](https://help.get-ryze.ai/integrations/google-ads)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - PPC MCP and Claude PPC Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ppc-mcp): Claude skills to compare PPC budgets and performance across Google Ads, Meta Ads and Microsoft Ads from exports.
- [Ryze AI - Microsoft Ads MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-microsoft-ads-mcp): Claude skills for Microsoft Ads audits, search terms, bidding and import checks using exports.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
