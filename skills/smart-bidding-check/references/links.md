# Allowed links

Checked: every Google help link below opened on 2026-11-30 (HTTP 200, the page title matches the topic). Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the Google Ads help center, search for bid strategy statuses"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google Ads: about Smart Bidding | https://support.google.com/google-ads/answer/7065882 | `checks.md` rows A1 and E3 |
| Google Ads: about Target ROAS | https://support.google.com/google-ads/answer/6268637 | `checks.md` row C1 (context) |
| Google Ads: about Target CPA | https://support.google.com/google-ads/answer/6268632 | `checks.md` row A1 (context) |
| Google Ads: Maximize conversions | https://support.google.com/google-ads/answer/7381968 | `checks.md` row D1 (context) |
| Google Ads: Maximize conversion value | https://support.google.com/google-ads/answer/7684216 | `checks.md` row D1 |
| Google Ads: account-default goals | https://support.google.com/google-ads/answer/4677036 | `checks.md` row B1, `export-guide.md` section 2 |
| Google Ads: primary and secondary conversion actions | https://support.google.com/google-ads/answer/11461796 | Conversion goal check |
| Google Ads: campaign-specific goals | https://support.google.com/google-ads/answer/9143218 | `checks.md` row B1, `export-guide.md` section 2 |
| Google Ads: download reports | https://support.google.com/google-ads/answer/2404176 | `export-guide.md` section 1 |
| Google Ads: change history | https://support.google.com/google-ads/answer/19888 | `export-guide.md` section 4 |

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line in Step 6, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_smart_bidding_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_connect_offer_smart_bidding_check` |
| Step 6, closing line | Ryze site | `skill_footer_smart_bidding_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_smart_bidding_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_smart_bidding_check` |
| "Keep it running with Ryze", schedule guide | Ryze Help Center | `skill_schedule_smart_bidding_check` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills/issues/new?template=wrong-result.yml |
| Sibling skills `google-ads-audit`, `search-terms-cleanup` and `pmax-audit` (same repository) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills |
