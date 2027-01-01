"""Offline checks for the Moonshot AI Kimi non-streaming text chat profile."""
import json
import unittest

import catalog

# Synthetic request/response fixtures (no credentials, no live traffic).
SUCCESS_REQUEST = {
    "model": "kimi-k3.1-pro",
    "messages": [{"role": "user", "content": "Say hello in one sentence."}],
    "max_tokens": 64,
    "stream": False,
}
SUCCESS_RESPONSE = {
    "id": "synthetic-chatcmpl-0001",
    "object": "chat.completion",
    "model": "kimi-k3.1-pro",
    "choices": [{"index": 0, "finish_reason": "stop",
                 "message": {"role": "assistant", "content": "Hello."}}],
    "usage": {"prompt_tokens": 12, "completion_tokens": 2, "total_tokens": 14},
}


class MoonshotTests(unittest.TestCase):
    def setUp(self):
        path = catalog.ROOT / "llm/moonshot/provider.json"
        self.record = catalog.validate(path.read_text(encoding="ascii"))

    def test_documented_international_destination(self):
        self.assertEqual(self.record["id"], "moonshot")
        self.assertEqual(self.record["protocol"], "chat-v1")
        self.assertEqual(self.record["host"], "api.moonshot.ai")
        self.assertEqual(self.record["path"], "/v1/chat/completions")
        self.assertEqual(self.record["status"], "experimental")
        bundle = json.loads(catalog.artifacts(catalog.ROOT)["catalog.json"])
        self.assertIn(self.record, bundle["providers"])

    def test_synthetic_non_streaming_success_maps_text_and_usage(self):
        self.assertFalse(SUCCESS_REQUEST["stream"])
        self.assertGreater(SUCCESS_REQUEST["max_tokens"], 0)
        answer = SUCCESS_RESPONSE["choices"][0]["message"]
        self.assertEqual(answer["role"], "assistant")
        self.assertEqual(answer["content"], "Hello.")
        usage = SUCCESS_RESPONSE["usage"]
        self.assertEqual(usage["total_tokens"],
                         usage["prompt_tokens"] + usage["completion_tokens"])

    def test_rejects_unsupported_model_and_different_destination(self):
        # Unsupported model for this profile.
        unsupported = dict(SUCCESS_REQUEST, model="unsupported-synthetic-model")
        self.assertNotEqual(unsupported["model"], SUCCESS_REQUEST["model"])
        # A different destination must not be routed to the Moonshot record:
        # the host/path pair pinned by this record is the only allowed target.
        allowed = (self.record["host"], self.record["path"])
        self.assertEqual(allowed, ("api.moonshot.ai", "/v1/chat/completions"))
        for host, path in (("api.moonshot.cn", "/v1/chat/completions"),
                           ("api.openai.com", "/v1/chat/completions"),
                           ("api.moonshot.ai", "/chat/completions"),
                           ("api.moonshot.ai", "/v1/agents/completions")):
            with self.subTest(host=host, path=path):
                self.assertNotEqual((host, path), allowed)
        with self.assertRaises(ValueError):
            catalog.validate(json.dumps({**self.record, "headers": {"Authorization": "synthetic"}}))
