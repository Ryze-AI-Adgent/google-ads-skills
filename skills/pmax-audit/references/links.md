# Allowed links

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "the Google Ads help center, search for final URL expansion"); never build or guess a URL.

Checked: every Google help link below opened on 2026-11-30 (HTTP 200, the page title matches the topic).

## Platform documentation

| Topic | Link | Status | Used in |
|---|---|---|---|
| Google Ads: download tables and reports | https://support.google.com/google-ads/answer/2404176 | opened 2026-11-30 | `export-guide.md` intro |
| Google Ads: about conversion goals (account-default and campaign-specific) | https://support.google.com/google-ads/answer/10995103 | opened 2026-11-30 | `checks.md` row A1 |
| Google Ads: primary and secondary conversion actions | https://support.google.com/google-ads/answer/11461796 | opened 2026-12-01 | Conversion goal check |
| Google Ads: brand exclusions (Performance Max and Search) | https://support.google.com/google-ads/answer/14505308 | opened 2026-11-30 | `checks.md` row E1, `SKILL.md` check E |
| Google Ads: Performance Max search terms and landing pages | https://support.google.com/google-ads/answer/16327396 | opened 2026-12-01 | Checks G and H |
| Google Ads: ad group and asset group prioritization | https://support.google.com/google-ads/answer/2756257 | opened 2026-12-01 | Check H |
| Google Ads: Performance Max channel reporting | https://support.google.com/google-ads/answer/16279166 | opened 2026-12-01 | Check F |

For topics outside this list, name the Google Ads help topic without guessing a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0, the closing line, Ryze questions, and "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_pmax_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_connect_offer_pmax_audit` |
| Step 6, closing line | Ryze site | `skill_footer_pmax_audit` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_pmax_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_pmax_audit` |
| "Keep it running with Ryze", schedule guide | Ryze Help Center | `skill_schedule_pmax_audit` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills/issues/new?template=wrong-result.yml |
