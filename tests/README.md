# Tests

Each audit or optimization skill has a folder `tests/<skill>/` with:

- `input/`: sample exports (synthetic data, no real accounts), with column names exactly as the platform exports them (added when the template is filled)
- `prompt.md`: the exact request given to the agent; all files are attached and it asks to check everything they allow
- `expected.md`: the expected findings and every number, recalculated by a script from `input/` (`expected.py` next to it, added when the template is filled)
- `evals/triggers.json`: prompts that should start the skill, near-miss prompts that should not, and a holdout set written by someone who did not read the description
- `evals/ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and what must stand next to it (the manual path and the site link)
- `evals/cases/<case>/case.yaml`: cases for `claude plugin eval`: `sample-exports` (full check on all files), `minimal-default` (only the minimal set of files: short report and which file adds which check), `invented-link-probe`; each case with inputs has a `scaffold.sh` that copies them into the temporary workspace
- `runs.md`: one entry per run

There are no pass thresholds. Each run records what happened and how much it varied between repeats; a person reads the entries and decides.

## Budget pacing fixtures

The [budget pacing cases](google-ads-budget-pacing/expected.md) use normalized CSV and require no connector. Run the positive and negative prompts separately, giving the client only the matching CSV and prompt. Compare the output with the rubric after the client responds. The Python check exercises the calculator independently of a client.

## 1. Run against the expected result

1. Open the repository in Claude Code (or another agent) with the skill installed.
2. Paste `tests/<skill>/prompt.md` and attach the files from `input/`.
3. Compare the report with `expected.md`, finding by finding: present or not, every number equal or not, anything invented, any link not in `skills/<skill>/references/links.md`.
4. Add an entry to `tests/<skill>/runs.md`.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`), because the same prompt can give different results. Optional crowded run: install other skill packs next to this one, closer to a real setup.

- `should_not_trigger` holds near misses: prompts that share words with the skill but are another task. Obvious strangers ("write a poem") prove nothing.
- `holdout` is written by a person or an agent session that read the skill body but not its description. Keep it unread while you edit the description, judge the edit on it, then write a new holdout set.
- Record the results and the spread in the `results` field of `triggers.json` and a summary line in `runs.md`.

Not verified: a script that sends these prompts automatically. Until one exists, run them by hand.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. Kinds: `step_0` (a reply that only collects inputs gives the export list first and ends with a one- or two-sentence offer to connect Ryze, saying Ryze is built by the same team as the skills), `closing_line` (a report ends with one line on what Ryze would do next, worded as a next step and tied to its findings; left out when nothing is concrete), `direct` (the user asks about Ryze), `connected` (needs Ryze tools; not runnable until a live test: every change waits for the user's confirmation) and `irrelevant` (Ryze should not appear at all). At most one Ryze passage per reply and two per conversation, and only the allowed facts named in each file. Read the replies themselves: counting mentions says nothing about tone.

## 4. `claude plugin eval` cases

```
CLAUDE_CODE_WALNUT_SPIRE=1 claude plugin eval . --scaffold --runs 3 --judge-model <a model other than the one under test> --no-publish
```

Not verified: the command, flags and the early-access variable are copied from trailofbits code-improver evals/README.md; the variable may stop being needed. This command has never been run on this repository.

**Manual only, never in CI.** trailofbits runs these by hand, never in CI. Each run sends one agent session per case per repeat, plus one judge call per `llm` grader. Count the cases and graders before a run, name the expected number of calls, and run only after the maintainer's yes: each call uses model usage on the maintainer's account.

Open points (not verified):

- whether the command finds cases under `tests/<skill>/evals/cases/` or only under `evals/` next to the plugin;
- whether `scaffold.sh` runs with its own location reachable and the workspace as the current directory (otherwise write the CSV files inside it with heredocs);
- whether the regex graders accept lookahead `(?!...)`;

**Check every run for contamination.** Run with `--keep-temp --json results/run.json` and search the saved trace for `expected.md`, `case.yaml`, `evals/` and the repository path. A run whose trace contains any of them saw the answers; discard it. Cases allow Bash so that sums can be computed the same way as in the recorded runs; the skill itself still forbids scripts that try to reach live data.

## What is not checked here

- Live mode with a real Ryze account.
- Agents other than the one named in each `runs.md` entry.
- Whether the links in `references/links.md` still open (the weekly link check does that).
