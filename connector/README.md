# Ryze AI connector

Connect Claude to live Google Ads data at `https://connector.get-ryze.ai/mcp`. Ryze also connects to Meta Ads and other platforms. One connector can access up to 20 workspaces you select. The tools depend on which accounts you connect. [Ryze integrations](https://help.get-ryze.ai/integrations/overview?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=connector_readme_integrations)

## Connect

In Claude Code, add this repository's marketplace as described in the [main README](../README.md#install). Then run:

```text
/plugin install ryze-connector@google-ads-skills
```

In Claude.ai or Desktop, use **Customize → Connectors → Add custom connector** and enter the server URL. Connect Google Ads in Ryze and start a new chat. If you connect another platform later, reconnect and start a new chat to load its tools. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=connector_readme_claude)

## Permissions

Set write and delete tools to **Needs approval**. The skills require you to confirm each exact change in chat. The account audit can pause an eligible keyword or apply a budget test. Search terms cleanup can add the exact negatives of one ad group. Smart Bidding can apply a budget test. Performance Max only reads. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-ads-skills&utm_content=connector_readme_permissions)

To remove the connector in Claude Code, run `/plugin uninstall ryze-connector@google-ads-skills`.
