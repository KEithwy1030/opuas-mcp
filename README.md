<!-- mcp-name: io.github.KEithwy1030/opuas-mcp -->
[![KEithwy1030/opuas-mcp MCP server](https://glama.ai/mcp/servers/KEithwy1030/opuas-mcp/badges/score.svg)](https://glama.ai/mcp/servers/KEithwy1030/opuas-mcp)

# OpuAs MCP Server (`opuas-mcp`)

[![M8ven Score](https://m8ven.ai/badge/mcp/keithwy1030-opuas-mcp-j7xqn7?v=680a71245ab01d5aa77f36b3c9b08dac)](https://m8ven.ai/mcp/keithwy1030-opuas-mcp-j7xqn7?s=readme)

Give Claude Desktop, Cursor, or Antigravity direct access to OpuAs live football win probabilities, xG shot telemetry (`spatial_3d`), and cross-source entity ID mapping.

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

Get a free 7-day Trial API Key (`1,000 req/day`) at https://opuas.kaimoweb.cloud/go/github_mcp. Questions: **hannah@kaimoweb.cloud**

## Exposed Tools
1. `opuas_get_sample_match` *(Public)* — Full live-assembled match bundle (overview, probability curve, xG shots, pass network, lineups)
2. `opuas_get_capabilities` *(Public)* — Active league coverage, table row counts, and data modules
3. `opuas_get_live_feed` *(API Key)* — Live/prematch/finished match feed with 0.0-1.0 probabilities
4. `opuas_get_match_probabilities` *(API Key)* — Single-match probabilities, Poisson lambdas, xG, and formations
5. `opuas_get_match_xg_3d` *(API Key)* — Shot-level xG and `spatial_3d` trajectory/goal-mouth/GK coordinates
6. `opuas_lookup_entity_map` *(API Key)* — Cross-source league/team ID mapping (EN/ZH names, league codes, team kits)
