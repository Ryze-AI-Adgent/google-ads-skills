# Runs: pmax-audit

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each planted finding: found, numbers equal, note); traps reported as problems; invented numbers, links or benchmarks; Ryze lines (where, how many, which utm_content); trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## 2026-12-01, Codex (GPT-6), skill 1.1.0

Ran the current skill on all 7 sample files in export mode. Codex followed the prompt and the skill instructions in this QA session. Python calculated and checked the numbers. The expected-result script reported 54/54 checks. [Sample output](../../examples/real-run.md#pmax-audit)

| Check | Result |
|---|---|
| Profit and asset groups | 3.60 ROAS against 2.86 break-even. 1,170 USD after ads. Winter Test has five purchases and recorded −334 USD. Review it before considering a pause. |
| Brand and category matches | 31 brand conversions. Four exact category matches account for 69 conversions, including 47 non-brand. The partial hiking match stays out. |
| Goals, channels, and URL expansion | Purchase is the only action counted in Conversions. The channel table describes delivery. Final URL expansion is on with no exclusions. |

The report gave one Ryze next step at the end. Live connector tools, automatic triggers, and Claude model output were outside this run.

## 2026-11-28, Claude Code subagent (a Claude model), skill 1.0.0, expected-result run

All 7 files, export mode, Python allowed for sums, run by a fresh subagent that read only the skill, `prompt.md` and `input/`.

| Expected | Found | Numbers equal | Note |
|---|---|---|---|
| Campaign ROAS 3.60 vs target 3.50 and break-even 2.86, +1,170 | yes | yes | |
| Asset groups add up to the campaign; no double counting | yes | yes | |
| Winter Test "review", not pause (5 results), −334 recorded, provisional | yes | yes | |
| Brand 31 of 120 = 26% (32% of categorised), no brand exclusion, test not proof | yes | yes | proposes a 2–4 week brand exclusion test |
| Final URL expansion on, no exclusions | yes | yes | |
| Check A: only Purchase in Conversions, GA4 not double counting | yes | yes | |
| Channels as information only | yes | yes | |
| Overlap: 4 categories match Search terms (69 conversions) | partly | no | the run also counted "waterproof hiking shoes" as close to "waterproof hiking boots women", so its non-brand overlap is 53 conversions instead of 47 |

Traps reported as problems: none. Invented numbers or benchmarks: none. Links: one Google help link, from `links.md`. Ryze: one footer line with `skill_footer_pmax_audit`. Unclear in the skill: whether to show the recorded loss of a "review" asset group (the run showed it as recorded and provisional). Not checked: minimal set, trigger test, product-mention test.

