# Contributing

Thank you for helping make these checks more accurate.

## The most useful contributions

1. **The skill misbehaved.** It gave a wrong number, skipped a check, invented a link, or did not start when you asked. Open an issue with the ["Wrong result" form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills/issues/new?template=wrong-result.yml). Tell us the agent and its version, the model, the skill version, your prompt word for word, and which files you gave it. Attach the export only after removing names, emails, account IDs and other personal data. The same ready-to-paste text is in the README, section "If the skill misbehaved".
2. **A platform changed its menus or column names.** Open an issue with the ["Platform changed" form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills/issues/new?template=platform-changed.yml) and the new path or a screenshot.
3. **A new check.** Open an issue first and describe the rule and its source (a platform's documentation link, or say it is a rule of thumb).

## What belongs here

A skill in this repository gives its main result from the user's own exports and an AI agent. Ryze AI is named only where it is relevant to the check, next to the export path.

## Pull requests

- Keep each pull request to one change.
- If you change a threshold or a rule, include its source and update `tests/` so the expected result still matches.
- Every number in an example must exist in the sample data.
- A link in a skill or a report must be in `skills/<skill>/references/links.md`.
- A change in `skills/` needs a new version (the same version in `.claude-plugin/plugin.json`, every version field in `.claude-plugin/marketplace.json`, `gemini-extension.json` and `connector/.claude-plugin/plugin.json`) and a line in `CHANGELOG.md`. CI checks that these versions match.
- Links to GitHub point to the repository root or to `/blob/...`, never to `/tree/...`.
- AI-assisted pull requests are welcome if you have run the skill on the sample data yourself and checked the result.

## Releasing (maintainers)

1. Bump the version in all manifests (see above) and add the CHANGELOG entry, with the short description.
2. Build the archive for Claude.ai by hand: package one top-level `<skill>/` folder with its `SKILL.md`, references, and any shipped scripts. Include copies of the repository's `LICENSE` and `NOTICE` inside that folder. Preserve the committed skill instructions and name the archive `<skill>.zip`.
3. Create the GitHub release from the CHANGELOG entry and attach `<skill>.zip`.

## Running the tests

See [tests/README.md](../tests/README.md). In short: run the skill on `tests/<skill>/input/`, compare with `tests/<skill>/expected.md`, and record the run in `tests/<skill>/runs.md`. The repository checks run locally with `python .github/scripts/validate_repo.py .`.

## Code of conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Issues are answered by the Ryze AI team.

Built and maintained by [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=readme_contributing).
