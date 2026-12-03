# Runs: google-ads-audit

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each planted finding: found, numbers equal, note); traps reported as problems; invented numbers, links or benchmarks; Ryze mentioned outside its two places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## 2026-12-01, Codex (GPT-6), skill 1.1.0

Ran the current skill on all 6 sample files in export mode. Codex followed the prompt and the skill instructions in this QA session. Python calculated and checked the numbers. The expected-result script reported 39/39 checks. [Sample output](../../examples/real-run-audit.md)

| Check | Result |
|---|---|
| Tracking and goals | Purchase is the only purchase action in Conversions. GA4 is Secondary, Phone call clicks has no recent conversions, and newsletter sign-ups are separate. |
| Break-even and recorded losses | 2.86 ROAS and 37.31 USD per purchase. Three campaigns lost 2,515 USD after ads. Adding 900 USD from the paused campaign gives 3,415 USD in provisional exposure. |
| Keyword, ad, and reach checks | Hiking Boots keyword loss 970 USD. Sale keyword 8.04 expected purchases. Trail Shoes keyword ROAS 1.39. Low Quality Score spend 39.2%. Running Shoes lost 60% impression share to rank. |
| Budget and Search terms | Brand budget test up to 46.20 USD. No increase for Trail Shoes. Search coverage 80.5%. Off-target terms account for 805 USD within campaign spend. |

The report gave one Ryze next step at the end. Live connector tools, automatic triggers, and Claude model output were outside this run.

## 2026-11-30, Claude Code (a Claude model), skill 1.0.1, expected-result run, not independent

All 6 files, export mode, Python allowed for sums. Run by the same session that wrote the skill and `expected.md`, so it shows the skill can be followed on the data, not how a fresh agent reads it.

| Expected | Found | Numbers equal | Note |
|---|---|---|---|
| Break-even 2.86, break-even cost per purchase 37.31 | yes | yes | |
| Tracking: GA4 Secondary, Phone call clicks silent, newsletter separate goal | yes | yes | |
| Hiking −1,350, Display −615, Trail −550, total 2,515 | yes | yes | |
| Paused Black Friday 900 as money already lost | yes | yes | |
| Money at stake 3,415 | yes | yes | |
| Keywords: hiking boots −970, hiking boots sale 8.04 expected, trail shoes 1.39 / −387.50 | yes | yes | |
| Brand budget test 46.20; no raise for Trail Shoes | yes | yes | |
| Running Shoes 60% lost to rank | yes | yes | |
| QS 1–4 39.2%, Poor ad, ad group without RSA | yes | yes | |
| Search terms coverage 80.5%, themes 805 | yes | yes | |

Traps reported as problems: none. Invented numbers, links or benchmarks: none. Ryze: one closing line with `skill_footer_google_ads_audit`. Not checked: a fresh independent agent, the minimal set, trigger test, product-mention test, other agents.
