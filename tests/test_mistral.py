"""Offline checks for the Mistral AI text chat profile."""
import json
import unittest

import catalog


class MistralTests(unittest.TestCase):
    def setUp(self):
        path = catalog.ROOT / "llm/mistral/provider.json"
        self.record = catalog.validate(path.read_text(encoding="ascii"))

    def test_catalog_includes_the_documented_chat_destination(self):
        self.assertEqual(self.record["id"], "mistral")
        self.assertEqual(self.record["protocol"], "chat-v1")
        self.assertEqual(self.record["host"], "api.mistral.ai")
        self.assertEqual(self.record["path"], "/v1/chat/completions")
        bundle = json.loads(catalog.artifacts(catalog.ROOT)["catalog.json"])
        self.assertIn(self.record, bundle["providers"])

    def test_rejects_extra_headers_and_unsupported_routes(self):
        for change in ({"headers": {"Authorization": "synthetic"}},
                       {"path": "/v1/agents/completions"},
                       {"host": "api.openai.com"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                catalog.validate(json.dumps({**self.record, **change}))
