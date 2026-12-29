"""Official Model Context Protocol (MCP) server for OpuAs Football Data API."""

from __future__ import annotations

import os
import urllib.parse
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

READ_ONLY = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=True,
    openWorldHint=True,
)

DEFAULT_BASE_URL = os.environ.get("OPUAS_BASE_URL", "https://opuas.kaimoweb.cloud").rstrip("/")
mcp = FastMCP("opuas-football")


def _get_json(path: str, params: dict[str, Any] | None = None, require_key: bool = False) -> dict[str, Any]:
    api_key = os.environ.get("OPUAS_API_KEY", "").strip()
    if require_key and not api_key:
        return {
            "ok": False,
            "code": "OPUAS_API_KEY_MISSING",
            "message": "Set OPUAS_API_KEY in MCP server env. Get a free API key (1,000 requests/day forever, no card; optional 7-day evaluation trial at 5,000/day) at https://opuas.kaimoweb.cloud/go/github_mcp or try opuas_get_sample_match without a key.",
        }

    headers = {
        "Accept": "application/json",
        "User-Agent": "opuas-mcp/0.1.0",
    }
    if api_key:
        headers["X-API-Key"] = api_key

    clean_params = {k: v for k, v in (params or {}).items() if v is not None}
    url = f"{DEFAULT_BASE_URL}{path}"
    with httpx.Client(timeout=20.0) as client:
        resp = client.get(url, params=clean_params, headers=headers)
        try:
            data = resp.json()
        except Exception:
            data = {"ok": False, "status": resp.status_code, "raw": resp.text[:500]}
        if resp.status_code >= 400 and isinstance(data, dict):
            data.setdefault("http_status", resp.status_code)
        return data


@mcp.tool(annotations=READ_ONLY)
def opuas_get_sample_match() -> dict[str, Any]:
    """Fetch a complete unauthenticated live single-match JSON sample (overview, win probability curve, xG shots, pass network, lineups)."""
    return _get_json("/api/sample", require_key=False)


@mcp.tool(annotations=READ_ONLY)
def opuas_get_capabilities() -> dict[str, Any]:
    """Inspect OpuAs active competition capabilities, database counts, and supported analytical modules (no API key required)."""
    return _get_json("/api/data-capabilities", require_key=False)


@mcp.tool(annotations=READ_ONLY)
def opuas_get_live_feed(
    status: str | None = None,
    league: str | None = None,
    query: str | None = None,
    limit: int = 15,
) -> dict[str, Any]:
    """Fetch OpuAs v1 match feed with unit-normalized win probabilities (status: live | prematch | finished | all)."""
    return _get_json(
        "/api/v1/matches/live-feed",
        params={"status": status, "league": league, "query": query, "limit": limit},
        require_key=True,
    )


@mcp.tool(annotations=READ_ONLY)
def opuas_get_match_probabilities(match_id: str) -> dict[str, Any]:
    """Fetch calibrated win probabilities, Poisson lambdas, cumulative xG, and formations for a single match_id."""
    safe_id = urllib.parse.quote(match_id.strip(), safe="")
    return _get_json(f"/api/v1/matches/{safe_id}/probabilities", require_key=True)


@mcp.tool(annotations=READ_ONLY)
def opuas_get_match_xg_3d(match_id: str) -> dict[str, Any]:
    """Fetch shot-level expected goals (xG) timeline and spatial_3d ball trajectory / goal-mouth / GK coordinates."""
    safe_id = urllib.parse.quote(match_id.strip(), safe="")
    return _get_json(f"/api/matches/{safe_id}/xg", require_key=True)


@mcp.tool(annotations=READ_ONLY)
def opuas_lookup_entity_map(
    entity_type: str = "all",
    league: str | None = None,
    query: str | None = None,
    limit: int = 50,
) -> dict[str, Any]:
    """Look up cross-source canonical IDs, EN/ZH names, league codes, and kit colors (entity_type: all | competitions | teams)."""
    return _get_json(
        "/api/v1/entity-map",
        params={"type": entity_type, "league": league, "query": query, "limit": limit},
        require_key=True,
    )


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
