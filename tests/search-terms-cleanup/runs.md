# Runs: search-terms-cleanup

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each finding: found, numbers equal, note); traps reported as problems; invented numbers, links or benchmarks; Ryze mentioned outside its places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## 2026-12-01, Codex (GPT-6), skill 1.1.0

Ran the current skill on all 4 sample files in export mode. Codex followed the prompt and the skill instructions in this QA session. Python calculated and checked the numbers. The expected-result script reported 49/49 checks. [Sample output](../../examples/real-run.md#search-terms-cleanup)

| Check | Result |
|---|---|
| Coverage and reference cost | 80.5% coverage and 31.98 USD per purchase, with newsletter sign-ups excluded from the purchase calculation. |
| Exclusions and conflicts | Six rows across three ad groups, 615 USD and 529 clicks. Two terms already blocked, 190 USD. The shared list also blocks the newsletter's own offer. |
| Protection and keyword ideas | 12 protected terms at 9,390 USD and 260 USD held for research intent. Two provisional keyword candidates. Phrase themes account for 1,065 USD of the same spend. |
| Minimal inputs | The two-file check leaves eight candidates at 805 USD pending keyword and negative checks. No import-ready rows. |

The report gave one Ryze next step at the end. Live connector tools, automatic triggers, and Claude model output were outside this run.

## 2026-11-28, Claude Code subagent (a Claude model), skill 1.0.0, expected-result run

All 4 files, export mode, Python allowed for sums, run by a fresh subagent that read only the skill, `prompt.md` and `input/`.

| Expected | Found | Numbers equal | Note |
|---|---|---|---|
| Coverage 11,710 / 14,550 = 80.5% | yes | yes | |
| Yardstick T 13,750 / 430 = 31.98, newsletter left out | yes | yes | the run asked itself whether paused and new campaigns belong in T; the skill does not say |
| 6 ready exact negatives, 615.00, 529 clicks, recorded spend not saving | yes | yes | Editor rows correct |
| Conflict: "free" in Junk terms blocks the newsletter keyword and its 2 terms | yes | yes | ranked first in the verdict |
| Already blocked: 120 + 70 = 190, not proposed again | yes | yes | |
| Held: "how to choose running shoes" 260, 8.1 expected | yes | yes | |
| Equal to keyword / paused / too early rows not negated | yes | yes | |
| Protected 12 rows, 9,390 | yes | yes | |
| Phrase themes 1,065 kept apart from 615 | yes | yes | |

Traps reported as problems: none. Invented numbers or benchmarks: none. Links: one Google help link, from `links.md`. Ryze: one footer line with `skill_footer_search_terms_cleanup`; no connect offer (all files were attached). Not checked: minimal set, trigger test, product-mention test.

