# Runs: smart-bidding-check

One entry per run, newest first. Facts only, no pass thresholds.

Entry format: date and agent with version; model; skill version (commit); what was run (expected-result run / trigger test / product-mention test / plugin eval case); depth and mode (minimal set or all files, export or live mode); whether code was allowed; who ran it; a table against `expected.md` (each planted finding: found, numbers equal, note); traps reported as problems; invented numbers, links or benchmarks; Ryze mentioned outside its two places; trigger spread (3 runs per prompt) when a trigger test was run; what was not checked.

## 2026-12-01, Codex (GPT-6), skill 1.1.0

Ran the current skill on all 4 sample files in export mode. Codex followed the prompt and the skill instructions in this QA session. Python calculated and checked the numbers. The expected-result script reported 57/57 checks. [Sample output](../../examples/real-run.md#smart-bidding-check)

| Check | Result |
|---|---|
| Spend and goals | 16,750 USD on Smart Bidding, 83.5% of recorded spend. The newsletter has its own goal at 2 USD per sign-up. |
| Losses and targets | Hiking Boots −1,350, USD Display −615, USD Trail Shoes −550 USD. Running Shoes previously used a 250% target below the 286% break-even. |
| Budget and learning | No budget increase for Trail Shoes. Brand test up to 46.20 USD. PMax and Winter Jackets are still learning. PMax's recorded 1,170 USD combines both targets. |

The report gave one Ryze next step at the end. Live connector tools, automatic triggers, and Claude model output were outside this run.

## 2026-11-28, Claude Code subagent (a Claude model), skill 1.0.0, expected-result run

All 4 files, export mode, Python allowed for sums, run by a fresh subagent that read only the skill, `prompt.md` and `input/`.

| Expected | Found | Numbers equal | Note |
|---|---|---|---|
| Break-even 2.86 from 35%, not 2.22 | yes | yes | |
| All verdicts provisional (no mature-dates export) | yes | yes | |
| Hiking Boots: manual CPC, ROAS 1.25, −1,350 | yes | yes | ranked first |
| Display: Maximize conversions on 10 conversions, ROAS 1.10, −615 | yes | yes | |
| Trail Shoes: Maximize conversions with values, ROAS 2.33, −550, do not raise budget | yes | yes | test target ROAS 290–300% |
| Running Shoes: target 250% below break-even until 2 Nov, now 300% | yes | yes | |
| Brand: +3,840, budget cut 50 → 42, test at most +10% (46.20) | yes | yes | |
| PMax: target 300% → 350% on 19 Nov, Learning, do not change again | yes | yes | the run put PMax entirely under "too early" and out of every total; same advice, but its +1,170 is shown only in brackets |

Traps reported as problems: none (Winter Jackets too early, Trail Shoes budget not raised, newsletter judged per sign-up, no double-count alarm, no advice for the paused promo). Invented numbers or benchmarks: none. Ryze: one footer line with `skill_footer_smart_bidding_check`. Unclear in the skill: how to rank recorded spend against negative contribution. Not checked: minimal set, trigger test, product-mention test.

