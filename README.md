<!-- mcp-name: io.github.KEithwy1030/opuas-mcp -->
[![KEithwy1030/opuas-mcp MCP server](https://glama.ai/mcp/servers/KEithwy1030/opuas-mcp/badges/score.svg)](https://glama.ai/mcp/servers/KEithwy1030/opuas-mcp)

# OpuAs MCP Server (`opuas-mcp`)

[![M8ven Score](https://m8ven.ai/badge/mcp/keithwy1030-opuas-mcp-j7xqn7?v=680a71245ab01d5aa77f36b3c9b08dac)](https://m8ven.ai/mcp/keithwy1030-opuas-mcp-j7xqn7?s=readme)

Football data MCP server for Claude Desktop, Cursor, and other MCP clients: **live win probability curves, shot-level xG (with `spatial_3d` trajectories) and pass networks** for 10 competitions. **Free 1,000 requests/day, no credit card** — the sample and capabilities tools work with no key at all.

## Quick Setup (Zero Key Needed for Sample & Capabilities)

Add to your `claude_desktop_config.json` or Cursor/Antigravity MCP settings:

```json
{
  "mcpServers": {
    "opuas-football": {
      "command": "python",
      "args": ["-m", "opuas_mcp.server"],
      "env": {
        "OPUAS_API_KEY": "opuas_trial_optional_for_protected_tools"
      }
    }
  }
}
```

Get a free API key (**1,000 requests/day, no card**; optional 7-day deep trial at 5,000/day) at https://opuas.kaimoweb.cloud/go/github_mcp. Questions: **hannah@kaimoweb.cloud**

## Exposed Tools
1. `opuas_get_sample_match` *(Public)* — Full live-assembled match bundle (overview, probability curve, xG shots, pass network, lineups)
2. `opuas_get_capabilities` *(Public)* — Active league coverage, table row counts, and data modules
3. `opuas_get_live_feed` *(API Key)* — Live/prematch/finished match feed with 0.0-1.0 probabilities
4. `opuas_get_match_probabilities` *(API Key)* — Single-match probabilities, Poisson lambdas, xG, and formations
5. `opuas_get_match_xg_3d` *(API Key)* — Shot-level xG and `spatial_3d` trajectory/goal-mouth/GK coordinates
6. `opuas_lookup_entity_map` *(API Key)* — Cross-source league/team ID mapping (EN/ZH names, league codes, team kits)

## Data guides & comparisons

- [Football Data API overview](https://opuas.kaimoweb.cloud/football-data-api?utm_source=github_mcp) — coverage, pricing (Free 1,000/day, no card), endpoints
- [Live Win Probability API](https://opuas.kaimoweb.cloud/live-win-probability-api?utm_source=github_mcp) — minute-by-minute home/draw/away curve, backtestable history
- [xG API](https://opuas.kaimoweb.cloud/xg-api?utm_source=github_mcp) — every shot with xG, xGOT and coordinates
- [Pass Network API](https://opuas.kaimoweb.cloud/pass-network-api?utm_source=github_mcp) — player nodes + weighted pass edges per match
- [Historical football data buyout](https://opuas.kaimoweb.cloud/historical-football-data?utm_source=github_mcp) — one-time 2018-2026 archive (SQLite/Parquet), no subscription
- [Football data API for AI agents](https://opuas.kaimoweb.cloud/guides/football-data-api-for-ai-agents?utm_source=github_mcp) — MCP + REST setup
- [Honest comparisons](https://opuas.kaimoweb.cloud/compare/?utm_source=github_mcp) — including where other APIs are broader or cheaper

Also listed on [Glama](https://glama.ai/mcp/servers/KEithwy1030/opuas-mcp) and [LobeHub](https://lobehub.com/mcp/keithwy1030-opuas-mcp).

[![MCP Badge](https://lobehub.com/badge/mcp/keithwy1030-opuas-mcp)](https://lobehub.com/mcp/keithwy1030-opuas-mcp)

