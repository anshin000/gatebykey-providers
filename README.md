# GateByKey Providers

**One reviewed catalog for LLM chat and payment checkout.** Applications choose an allowed operation. The gateway or the customer’s node supplies the corresponding provider credential.

[Browse nine providers](CATALOG.md) · [Contribute a provider](CONTRIBUTING.md) · [Security](SECURITY.md) · [Customer VDS](https://github.com/anshin000/gatebykey-vds) · [GateByKey](https://gatebykey.com/)

```text
Provider JSON ── offline checks ── reviewed catalog ─┬─ API Gate / Payment Gate
                                                    └─ customer VDS
```

| Application request | Execution | Credential holder |
| --- | --- | --- |
| Standard chat | API Gate selects a configured provider account | Gateway secret store |
| Standard payment | Payment Gate prepares and authorizes a supported payment operation | Payment Gate secret store |
| Sealed chat | The relay forwards ciphertext. The VDS verifies the grant and sends the chat. | Customer VDS |
| Signed checkout | The VDS verifies the order and applies provider authentication. | Customer VDS |

The selected model provider receives the prompt. Standard gateway chat processes plaintext. In sealed chat the relay handles encrypted message bodies and sees routing metadata. A payment contains order data. Read the [trust boundaries](docs/architecture.md) before choosing a mode.

## Try it locally

Use Python 3.11 or later. These commands use the standard library and require no account, network access or credentials.

```sh
python -IB catalog.py
python -B -m unittest discover -s tests -v
```

The first command validates the directory layout, descriptors, generated catalog and checksum. The second runs positive and negative tests with synthetic data. A checksum distributed next to a file only detects drift. Verify its provenance independently.

## Add a compatible chat service

Start from [DeepSeek](llm/deepseek/provider.json). Give the service a new ID and a verified public HTTPS hostname. Choose one supported path. A record contains only data, with no headers, secrets, environment variables, scripts or executable hooks.

```json
{
  "schema": 1,
  "id": "sample-chat",
  "name": "Sample Chat",
  "version": "1.0.0",
  "status": "experimental",
  "protocol": "chat-v1",
  "host": "chat.example.org",
  "path": "/v1/chat/completions"
}
```

The sample hostname is illustrative. Never send it credentials. Run `python -IB catalog.py --build` after editing and inspect the diff. A merge creates no grants, switches no traffic and installs no plugin.

## Coverage

- OpenAI, MiniMax, ArliAI, DeepSeek and Z.ai use the text chat profile. Model availability, optional parameters, streaming and plan restrictions differ. Z.ai here means the coding endpoint.
- Stripe Checkout and BetaTransfer have gateway and VDS profiles. A merchant must approve BetaTransfer destinations separately.
- OneCapital orders and NOWPayments invoices are gateway-only. New signing formats and payment operations need trusted implementation review.
- The [catalog](CATALOG.md) describes integration surfaces. It is not a live availability monitor. No provider has been certified by these tests.

## License

[Apache License 2.0](LICENSE). Provider names belong to their respective owners.
