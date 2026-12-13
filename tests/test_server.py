"""Unit tests for the OpuAs MCP server tools (no network, no API key needed)."""

import asyncio
import os
import unittest
from unittest.mock import patch

from opuas_mcp import server


class ToolRoutingTests(unittest.TestCase):
    """Each declared tool must call the right endpoint with the right auth."""

    def setUp(self):
        self.calls = []

        def fake_get_json(path, params=None, require_key=False):
            self.calls.append((path, params, require_key))
            return {"ok": True}

        patcher = patch.object(server, "_get_json", side_effect=fake_get_json)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_sample_match_is_public(self):
        self.assertEqual(server.opuas_get_sample_match(), {"ok": True})
        self.assertEqual(self.calls, [("/api/sample", None, False)])

    def test_capabilities_is_public(self):
        server.opuas_get_capabilities()
        self.assertEqual(self.calls, [("/api/data-capabilities", None, False)])

    def test_live_feed_requires_key_and_passes_filters(self):
        server.opuas_get_live_feed(status="live", league="EPL", limit=5)
        self.assertEqual(
            self.calls,
            [("/api/v1/matches/live-feed",
              {"status": "live", "league": "EPL", "query": None, "limit": 5},
              True)],
        )

    def test_probabilities_escapes_match_id(self):
        server.opuas_get_match_probabilities("abc/def")
        self.assertEqual(
            self.calls, [("/api/v1/matches/abc%2Fdef/probabilities", None, True)]
        )

    def test_xg_3d_escapes_match_id(self):
        server.opuas_get_match_xg_3d(" 123 ")
        self.assertEqual(self.calls, [("/api/matches/123/xg", None, True)])

    def test_entity_map_defaults(self):
        server.opuas_lookup_entity_map()
        self.assertEqual(
            self.calls,
            [("/api/v1/entity-map",
              {"type": "all", "league": None, "query": None, "limit": 50},
              True)],
        )


class GetJsonTests(unittest.TestCase):
    def test_missing_key_short_circuits_without_network(self):
        with patch.dict(os.environ, {}, clear=True):
            result = server._get_json("/api/v1/matches/live-feed", require_key=True)
        self.assertFalse(result["ok"])
        self.assertEqual(result["code"], "OPUAS_API_KEY_MISSING")

    def test_key_header_and_none_params(self):
        seen = {}

        class FakeResponse:
            status_code = 200
            text = "{}"

            def json(self):
                return {"ok": True}

        class FakeClient:
            def __init__(self, timeout=None):
                seen["timeout"] = timeout

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def get(self, url, params=None, headers=None):
                seen.update(url=url, params=params, headers=headers)
                return FakeResponse()

        with patch.dict(os.environ, {"OPUAS_API_KEY": "test-key"}), \
                patch.object(server.httpx, "Client", FakeClient):
            result = server._get_json(
                "/api/sample", params={"a": 1, "b": None}, require_key=False
            )
        self.assertEqual(result, {"ok": True})
        self.assertEqual(seen["params"], {"a": 1})
        self.assertEqual(seen["headers"]["X-API-Key"], "test-key")
        self.assertTrue(seen["url"].endswith("/api/sample"))


class AnnotationTests(unittest.TestCase):
    def test_all_six_tools_are_read_only(self):
        tools = asyncio.run(server.mcp.list_tools())
        self.assertEqual(len(tools), 6)
        for tool in tools:
            self.assertIsNotNone(tool.annotations, tool.name)
            self.assertTrue(tool.annotations.readOnlyHint, tool.name)
            self.assertFalse(tool.annotations.destructiveHint, tool.name)


if __name__ == "__main__":
    unittest.main()
