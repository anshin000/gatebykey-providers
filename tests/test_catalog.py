import json
import tempfile
import unittest
from pathlib import Path
from shutil import copytree

import catalog


class CatalogTests(unittest.TestCase):
    def test_llm_directory_covers_catalog_and_keeps_invites_out_of_runtime(self):
        guide = (catalog.ROOT / "docs/llms.md").read_text("utf-8")
        for path in (catalog.ROOT / "llm").glob("*/provider.json"):
            self.assertIn(f"(../llm/{path.parent.name}/provider.json)", guide)
        self.assertIn("Referral disclosure", guide)
        for record in catalog.collect(catalog.ROOT):
            self.assertNotIn("ref=", json.dumps(record))
            self.assertNotIn("auth.builditomi.com", json.dumps(record))

    def test_arka_destination_is_pinned_and_has_no_signup_parameters(self):
        record = catalog.validate((catalog.ROOT / "llm/arka/provider.json").read_text("ascii"))
        self.assertEqual((record["id"], record["status"], record["protocol"]),
                         ("arka", "experimental", "chat-v1"))
        self.assertEqual((record["host"], record["path"]),
                         ("api.builditomi.com", "/v1/chat/completions"))
        for change in ({"host": "other.example.org"}, {"host": "auth.builditomi.com"},
                       {"path": "/chat/completions"}, {"path": record["path"] + "?ref=example"},
                       {"id": "other"}, {"ref": "example"}, {"model": "unreviewed"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                catalog.validate(json.dumps(dict(record, **change)))

    def setUp(self):
        self.base = json.loads((catalog.ROOT / "llm/openai/provider.json").read_text())

    def test_schema_pins_and_reservations_match_builder(self):
        *pins, custom = catalog.SCHEMA["oneOf"][0]["oneOf"]
        records = [item["properties"] for item in pins]
        self.assertEqual({r["id"]["const"]: (r["host"]["const"], r["path"]["const"])
                          for r in records}, catalog.PINNED)
        props = custom["properties"]
        self.assertEqual(set(props["id"]["not"]["enum"]), catalog.PINNED.keys() | catalog.FIXED.keys())
        self.assertEqual(set(props["host"]["not"]["enum"]), catalog.RESERVED)
        self.assertEqual(set(props["status"]["enum"]), {"experimental", "community"})
        self.assertEqual(set(props["path"]["enum"]), {"/v1/chat/completions", "/chat/completions"})

    def test_reject_payment_aliases_reserved_paths_and_misleading_labels(self):
        record = dict(self.base, id="demo", name="Demo", host="demo.example.org", status="community")
        for change in ([{"id": code} for code in catalog.FIXED] +
                       [{"path": catalog.PINNED["zai"][1]}, {"status": "maintained"}, {"name": "Demo "},
                        {"host": "demo.example.org\n"}, {"host": "demo.onion"}, {"name": "Demo\n"}]):
            with self.subTest(change=change), self.assertRaises(ValueError):
                catalog.validate(json.dumps(dict(record, **change)))

    def test_artifacts_match(self):
        for name, raw in catalog.artifacts(catalog.ROOT).items():
            self.assertEqual(raw, (catalog.ROOT / name).read_bytes())

    def test_no_override_or_interpolation(self):
        for key, value in (("schema", True), ("host", "api.arliai.com"), ("path", "/other"),
                           ("path", "/v1/chat/completions?x=1"), ("headers", {}), ("code", "a"),
                           ("auth", "credential"), ("id", "stripe"), ("checkout_host", None),
                           ("version", "latest"), ("name", "[link]"), ("status", "verified")):
            with self.subTest(field=key), self.assertRaises(ValueError):
                catalog.validate(json.dumps({**self.base, key: value}))

    def test_duplicate_keys_size_and_types(self):
        for raw in ('{"schema":1,' + json.dumps(self.base)[1:], '[]', '{}', 'null', ' ' * 2049):
            with self.assertRaises(ValueError):
                catalog.validate(raw)

    def test_new_provider_without_code(self):
        record = dict(self.base, id="sandbox", name="Sandbox", host="sandbox.example.org", status="community")
        self.assertEqual(catalog.validate(json.dumps(record)), record)
        for host in ("127.0.0.1", "localhost", "a.internal", "api.stripe.com", "a:443",
                     "a.b/p", "bad@api.example.org", "a.b.local", "a.b.arpa", "api.openai.com"):
            with self.subTest(host=host), self.assertRaises(ValueError):
                catalog.validate(json.dumps(dict(record, host=host)))

    def test_checkout_is_protocol_specific(self):
        for name in ("stripe", "betatransfer"):
            record = json.loads((catalog.ROOT / "payments" / name / "provider.json").read_text())
            for key, value in (("checkout_host", "other.example.org"), ("path", "/v1/refunds"),
                               ("host", "other.example.org"), ("sign_fields", []), ("id", "bank")):
                with self.assertRaises(ValueError):
                    catalog.validate(json.dumps({**record, key: value}))

    def test_generation_set_is_closed(self):
        record = json.loads((catalog.ROOT / "media/contentgenerator/provider.json").read_text())
        self.assertEqual(catalog.validate(json.dumps(record)), record)
        for key, value in (("host", "other.example.org"), ("path", "/other"),
                           ("operations", dict(record["operations"], asset="GET /other")),
                           ("operations", {}), ("headers", {}), ("url", "https://example.org")):
            with self.subTest(field=key), self.assertRaises(ValueError):
                catalog.validate(json.dumps({**record, key:value}))

    def test_native_anthropic_destination_is_fixed(self):
        record = json.loads((catalog.ROOT / "llm/anthropic/provider.json").read_text())
        self.assertEqual(catalog.validate(json.dumps(record)), record)
        for change in (
            {"id": "other"}, {"host": "other.example.org"}, {"path": "/v1/chat/completions"},
            {"protocol": "chat-v1"}, {"headers": {}},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                catalog.validate(json.dumps(dict(record, **change)))

    def test_duplicate_provider_names_and_hosts(self):
        alpha = dict(self.base, id="alpha", name="Alpha", host="alpha.example.org",
                     status="experimental")
        beta = dict(self.base, id="beta", name="Beta", host="beta.example.org",
                    status="experimental")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for family in ("llm", "payments", "media"):
                copytree(catalog.ROOT / family, root / family)

            for record in (alpha, beta):
                folder = root / "llm" / record["id"]
                folder.mkdir()
                (folder / "provider.json").write_text(json.dumps(record), encoding="ascii")
                self.assertEqual(catalog.validate(json.dumps(record)), record)

            records = catalog.collect(root)
            self.assertIn(alpha, records)
            self.assertIn(beta, records)

            beta_path = root / "llm/beta/provider.json"
            for change in ({"name": "aLPHA"}, {"host": alpha["host"]}):
                with self.subTest(change=change):
                    duplicate = dict(beta, **change)
                    self.assertEqual(catalog.validate(json.dumps(duplicate)), duplicate)
                    beta_path.write_text(json.dumps(duplicate), encoding="ascii")
                    with self.assertRaises(ValueError):
                        catalog.collect(root)

    def test_explicit_inventory(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for family in ("llm", "payments", "media"):
                copytree(catalog.ROOT / family, root / family)
            self.assertEqual(catalog.collect(root), catalog.collect(catalog.ROOT))
            (root / "llm/openai/plugin.py").write_text("raise RuntimeError")
            with self.assertRaises(ValueError):
                catalog.collect(root)
            (root / "llm/openai/plugin.py").unlink()
            (root / "llm/openai").rename(root / "llm/unexpected")
            with self.assertRaises(ValueError):
                catalog.collect(root)
