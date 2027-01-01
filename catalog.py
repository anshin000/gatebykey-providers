"""Offline release builder. Never imported by the connector. Python 3.11+."""
import argparse
import hashlib
import json
import re
import stat
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / "schema.json").read_text("ascii"))
PINNED = {
    "arka": ("api.builditomi.com", "/v1/chat/completions"),
    "gemini": ("generativelanguage.googleapis.com", "/v1beta/openai/chat/completions"),
    "groq": ("api.groq.com", "/openai/v1/chat/completions"),
    "minimax": ("api.minimax.io", "/v1/chat/completions"),
    "mistral": ("api.mistral.ai", "/v1/chat/completions"),
    "zai": ("api.z.ai", "/api/coding/paas/v4/chat/completions"),
    "openai": ("api.openai.com", "/v1/chat/completions"),
    "arliai": ("api.arliai.com", "/v1/chat/completions"),
    "deepseek": ("api.deepseek.com", "/chat/completions"),
    "xai": ("api.x.ai", "/v1/chat/completions"),
}
FIXED = {v["properties"]["id"]["const"]: v for v in SCHEMA["oneOf"][1:]}
RESERVED = {host for host, _ in PINNED.values()} | {"api.stripe.com", "checkout.stripe.com",
                                                   "merchant.betatransfer.io", "api.nowpayments.io", "api.1capital.capital",
                                                   "contentgenerator.aigirlfactory.com", "api.anthropic.com"}


def check(condition):
    if not condition:
        raise ValueError("Invalid catalog or descriptor")


def unique(pairs):
    result = dict(pairs)
    check(len(pairs) == len(result))
    return result


def read(path, limit):
    check(stat.S_ISREG(path.lstat().st_mode))
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    check(len(raw) <= limit)
    return raw.decode("ascii")


def validate(raw):
    check(len(raw) <= 2048)
    d = json.loads(raw, object_pairs_hook=unique)
    check(type(d) is dict and type(d.get("schema")) is int and d["schema"] == 1)
    for field in ("id", "name", "version"):
        check(type(d.get(field)) is str and re.fullmatch(SCHEMA["properties"][field]["pattern"], d[field]))
    check(d["name"] == d["name"].strip() and d.get("status") in SCHEMA["properties"]["status"]["enum"])
    fields = set(SCHEMA["required"])
    if d.get("protocol") == "chat-v1":
        check(set(d) == fields)
        props = SCHEMA["oneOf"][0]["properties"]
        host = d["host"]
        check(type(host) is str and len(host) <= 253 and re.fullmatch(props["host"]["pattern"], host))
        check(host.split(".")[-1] not in {"local", "localhost", "internal", "invalid", "test", "example", "onion", "arpa"})
        check(d["path"] in props["path"]["enum"] and d["id"] not in FIXED)
        if d["id"] in PINNED:
            check((host, d["path"]) == PINNED[d["id"]])
        else:
            check(d["path"] in ("/v1/chat/completions", "/chat/completions"))
            check(host not in RESERVED and d["status"] in ("experimental", "community"))
    else:
        check(d["id"] in FIXED)
        props = FIXED[d["id"]]["properties"]
        check(set(d) == fields | set(props))
        check(all(d[k] == rule["const"] for k, rule in props.items()))
    return d


def category(d):
    return {
        "chat-v1": "llm",
        "anthropic-messages-v1": "llm",
        "generation-v1": "media",
    }.get(d["protocol"], "payments")

def collect(root):
    records, hosts, names = {}, set(), set()
    for family in ("llm", "payments", "media"):
        folder = root / family
        check(stat.S_ISDIR(folder.lstat().st_mode))
        for child in folder.iterdir():
            check(stat.S_ISDIR(child.lstat().st_mode))
            check([p.name for p in child.iterdir()] == ["provider.json"])
            record = validate(read(child / "provider.json", 2048))
            key = record["id"]
            check(child.name == key and key not in records)
            check(family == category(record))
            check(record["host"] not in hosts and record["name"].lower() not in names)
            records[key] = record
            hosts.add(record["host"])
            names.add(record["name"].lower())
    check(set(PINNED) | set(FIXED) <= records.keys() and len(records) <= 128)
    return [records[k] for k in sorted(records)]


def artifacts(root):
    records = collect(root)
    version = read(root / "VERSION", 64).strip()
    check(re.fullmatch(r"[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}(-rc\.[0-9]{1,6})?", version))
    bundle = {"schema": 1, "version": version, "providers": records}
    raw = (json.dumps(bundle, sort_keys=True, separators=(",", ":")) + "\n").encode()
    check(len(raw) <= 65536)
    lines = ["# Provider catalog " + version, "", "All destinations use HTTPS. The media record lists the allowed methods and paths. Hosts marked *owner* must be confirmed locally.",
             "Check the runtime support matrix for each mode. Status describes maintenance, not a live transaction or an endorsement.", "",
             "| Provider | Protocol | Host | Path | Status | Version |",
             "| --- | --- | --- | --- | --- | --- |"]
    for row in records:
        folder = category(row)
        link = f"[{row['name']}]({folder}/{row['id']}/provider.json)"
        lines.append("| " + " | ".join([link, row["protocol"], row["host"] or "*owner*",
                                       row["path"], row["status"], row["version"]]) + " |")
    return {"catalog.json": raw, "catalog.sha256": (hashlib.sha256(raw).hexdigest() + "  catalog.json\n").encode(),
            "CATALOG.md": ("\n".join(lines) + "\n").encode()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Regenerate the reviewed artifacts")
    args = parser.parse_args()
    outputs = artifacts(ROOT)
    for name, raw in outputs.items():
        path = ROOT / name
        if args.build:
            check(not path.is_symlink() and (not path.exists() or path.stat().st_nlink == 1))
            path.write_bytes(raw)
        else:
            check(read(path, 65536).encode() == raw)
    print("Catalog OK", outputs["catalog.sha256"].decode().strip())


if __name__ == "__main__":
    main()
