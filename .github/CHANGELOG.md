# Changelog

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.2.0] - 2026-12-02

- Added `google-ads-budget-pacing` for closed-day monthly spend against a target. It reports the gap to a straight-line plan and the required daily pace from one CSV.
- Added a local two-CSV Purchase snapshot and a file-only account audit Quick start and budget pacing examples with complete and conflicting inputs.
- Clarified when account authorization and additional exports are needed.

## [1.1.0] - 2026-12-01

- Added a connection step to each skill. It shows which campaign, conversion, keyword, and search term reports Claude can pull with Ryze.
- Added one next step after findings and a weekly read-only setup for each skill.
- Added chat confirmation for each exact write. The account audit can pause an eligible keyword or apply a budget test. Search terms cleanup can add the exact negatives of one ad group. Smart Bidding can apply a budget test. Performance Max only reads.
- Require the current keywords and negative inventories before producing Editor rows. Check mature results before applying a provisional change.
- Keep Smart Bidding test targets within known break-even limits. Point to Google's Performance Max search terms and landing pages report.
- Re-ran all four skills on the sample account. The Performance Max run counts only exact matches in the overlap total.
- Simplified installation, refreshed the comparison animation, and added the related Ryze repositories.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `google-ads-audit`: Google Ads audit for Claude from exports: tracking, wasted spend, ROAS against break-even, budgets, Quality Score and ads, ranked by money. Read only.
- `search-terms-cleanup`: Google Ads search terms cleanup for Claude: exact negative keywords per ad group, Editor rows and converting terms to add as keywords. Read only.
- `smart-bidding-check`: Google Ads Smart Bidding check for Claude: does each bid strategy fit, targets against break-even, and a starting target for a test. Read only.
- `pmax-audit`: Google Ads Performance Max audit for Claude: asset groups, brand share, channels and settings, ranked by money. Read only.

### Added
- The `google-ads-audit` skill: one read of the whole account from up to seven exports (conversion tracking and goals, spend without results, profit against break-even ROAS, lost impression share and budget, Quality Score and ads, recommendations), with short verdicts on search terms, bidding and Performance Max that point to the three narrow skills. Sample files `conversion-actions.csv` and `ads.csv`, tests in `tests/google-ads-audit/` and a worked answer in `examples/real-run-audit.md`.
- `search-terms-cleanup`, check H: converting search terms that are not keywords yet, as keyword candidates (2 or more conversions at or below the yardstick) and a "watch" list.
- `smart-bidding-check`, check H: a starting Target CPA or Target ROAS for a test, from the campaign's own last 30 mature days, never below break-even, checked against the median of 8 to 12 weeks when that export is given.
- `NOTICE` with credits for the two ideas adapted from aaron-marketing-skills (Apache-2.0); the same credit in each skill's `metadata.credits`.
- Plugin icon (`assets/icon.png`, made from the Ryze mark).

### Changed
- Skill titles are now "Google Ads <task> - Claude skill", and each description starts with the skill's name and says which sibling skill to use instead.
- README: the title is a level-one heading with the search words, the first lines name Ryze AI, Claude and the four skills, and the FAQ headings are the questions people ask AI assistants about Google Ads and Claude, word for word.
- Shorter answers about Ryze in the skills; the broken live-mode text in Step 3 of all three skills is rewritten.
- Google help links in every `references/links.md` were opened on 2026-11-30 and are marked as checked.
- Links to the conversion tracking skills point to the repository's current name.
- Shared thresholds now match across the skills: a Target CPA or Target ROAS needs 30 or more conversions in `google-ads-audit` too; after a budget test every skill waits 2 weeks plus the conversion lag; for a lag given as a range, the immature days use its upper end. `smart-bidding-check` says "conversion lag" like the other skills, and its budget check uses lost impression share only for Search campaigns.
- `pmax-audit`: overlap with Search counts only categories equal to a Search term or keyword (partial matches are listed apart, not counted), brand share uses brand variants the user names, a landing pages export (file 10) feeds the final URL check, and the brand share rule has a worked example.
- README rewritten in plain English and made shorter: one install section for Claude Code and Claude.ai, the skill-and-Ryze animation right above the comparison table, short trust and limits sections, and an FAQ with the questions people actually ask (install, data, wrong results, changes to campaigns).
- The validator's known-bad test repositories are written in CI by `.github/fixtures/make_fixtures.py` instead of being kept as about 700 files.
- Owner notes removed from `.github/`.

### Removed
- Three eval cases that were never run and tested a reply the skills no longer give.
- `.github/PUBLISHING-CHECKLIST.md` (maintainers' publishing notes).

## [1.0.0] - 2026-11-28

Short descriptions for the Claude.ai archives:
- search-terms-cleanup: Finds Google Ads search terms that waste money and proposes exact negatives per ad group, from your exports. Read only.
- smart-bidding-check: Checks whether each Google Ads Smart Bidding strategy fits its campaign: data, goals, targets and status. Read only.
- pmax-audit: Audits Performance Max from exports: asset groups, brand share, channels and settings, ranked by money. Read only.

### Added
- The `search-terms-cleanup` skill: ranks search terms by intent, protects converting, brand and offer terms, and returns a short list of exact negatives per ad group with Google Ads Editor rows.
- The `smart-bidding-check` skill: one verdict per campaign on its bid strategy, conversion volume, goals, target against break-even ROAS and strategy status, with test-first actions.
- The `pmax-audit` skill: Performance Max goals, ROAS against break-even, asset groups, brand share in search categories, channels and final URL expansion.
- One invented shoe shop account for all three skills in `examples/data/`, with expected results and scripts that recompute the numbers in `tests/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector for Google Ads data without exports.
