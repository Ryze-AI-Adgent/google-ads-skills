# Google Ads Claude skills 1.2.0

- Calculate the Purchase snapshot from two local CSV exports or run the [file-only audit Quick start](../README.md#quick-start) with six synthetic Google Ads exports.
- Use [monthly budget pacing](../skills/google-ads-budget-pacing/SKILL.md) to compare spend through the last closed day with a monthly target. The [example](../tests/google-ads-budget-pacing/expected.md) shows the required daily pace and how the skill handles conflicting inputs.
- The Claude Code skill package uses `google-ads-skills@google-ads-skills`. The optional connector installs separately as `ryze-connector@google-ads-skills`.

## Update

- **Claude Code.** Run `/plugin marketplace update google-ads-skills`, then update the plugin in `/plugin`.
- **Claude.ai or Claude Desktop.** Upload each available skill ZIP under **Customize → Skills**.

[Full changelog](CHANGELOG.md)
