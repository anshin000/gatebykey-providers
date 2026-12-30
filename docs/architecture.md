# Decision 1 — Provider records as data

**Owner** GateByKey maintainers. **Scope** Text chat and checkout destinations.

A community contributor can propose a supported destination without access to the private gateway or an operator’s credentials. Reviewable records describe a wire protocol and endpoint. The connector independently limits accepted routes. A record has no access to the environment, filesystem, HTTP client, vault, other records’ credentials, model selection or billing state.

| Protocol | Accepted transport | Authentication and validation owner |
| --- | --- | --- |
| `chat-v1` | HTTPS POST, JSON chat completions | Trusted adapter, bearer header constructed locally |
| `stripe-checkout-v1` | HTTPS POST, checkout sessions | Trusted adapter, exact order, idempotency key and checkout URL validation on VDS |
| `betatransfer-checkout-v1` | HTTPS POST, merchant-approved endpoints | Trusted adapter, ordered form and local signature |
| `onecapital-order-v1` | HTTPS POST, order | Payment Gate only |
| `nowpayments-invoice-v1` | HTTPS POST, invoice | Payment Gate only |

The authority for an operation stays with the account policy. Credentials, callbacks, limits and payment confirmation live outside this repository. A checkout URL does not prove settlement. A new protocol requires a separate implementation and tests. Published profiles do not enable a newly listed provider for existing accounts.

## Artifacts and trust

The builder sorts records by ID. The release format is compact ASCII JSON with sorted object keys and one trailing line feed, bounded to 65,536 bytes and 128 entries. `catalog.sha256` identifies the exact bytes. CI regenerates and compares the artifacts. The VDS release contains its reviewed snapshot. In a separate opt-in path a VDS owner can import a signed snapshot for a new compatible chat service and a fresh grant.

External signatures are raw 64-byte Ed25519 signatures over the ASCII domain `GateByKey/providers/v1`, one zero byte and the exact catalog bytes. Supply a separate verified public key and an independently approved SHA-256. Do not trust a key shipped with an unreviewed download. A detached signature does not establish freshness. Pin the intended version by digest. Signed updates cannot modify existing grants.

## Verify the bundled catalog

[GateByKey VDS](https://github.com/anshin000/gatebykey-vds) includes a reviewed copy of `catalog.json` in [provider_data.py](https://github.com/anshin000/gatebykey-vds/blob/main/gate_connector/provider_data.py). The connector reads that copy locally. Updating this repository leaves existing nodes and grants unchanged.

To reproduce the **Providers 0.1.0-rc.2 / VDS 0.3.0-rc.2** comparison, use a fresh working directory on a development machine. Review both tagged sources before running them. After cloning, the check uses Python 3.11+ and works offline.

```sh
git clone --branch v0.1.0-rc.2 --depth 1 https://github.com/anshin000/gatebykey-providers.git
git clone --branch v0.3.0-rc.2 --depth 1 https://github.com/anshin000/gatebykey-vds.git
python3 -IB gatebykey-vds/tools/pin_catalog.py gatebykey-providers/catalog.json \
  --sha256 c4b359953753d71ea61cbcf8fa4679273ac9a03b21101e303dcb54fbe17bbcc2
```

Look for `Checked catalog` followed by that digest. The [comparison tool](https://github.com/anshin000/gatebykey-vds/blob/v0.3.0-rc.2/tools/pin_catalog.py) checks the schema and the exact embedded bytes. This command leaves the snapshot unchanged. Two different release pairs may legitimately differ.

This example checks consistency. For deployment, obtain the expected digest independently and follow the [VDS verification guide](https://github.com/anshin000/gatebykey-vds/blob/main/OPERATIONS.md#verify-the-release). To configure an account, [create a local grant](https://github.com/anshin000/gatebykey-vds/blob/main/docs/providers.md#create-a-local-grant).

## Mistral AI text chat

**Decision 2** · The GateByKey maintainers use the existing `chat-v1` adapter for the experimental [Mistral AI record](../llm/mistral/provider.json). API Gate and VDS maintainers own runtime review.

- [Mistral’s chat examples](https://docs.mistral.ai/inference/conversations/chat-completion) show a bearer-authenticated `POST` to `https://api.mistral.ai/v1/chat/completions`. The trusted adapter sets the header using the credential for this account.
- Use `model`, text `messages` and `max_tokens` as described in the [chat API reference](https://docs.mistral.ai/api/endpoint/chat). The account owner chooses the allowed models and limits.
- Expect a single assistant message with string `choices[0].message.content` and integer `usage.prompt_tokens` and `usage.completion_tokens`. Streaming, content arrays, tools and agent endpoints are outside this profile.

The [offline tests](../tests/test_mistral.py) check the destination and reject extra headers, an agent route and a reserved host. Live model compatibility still needs verification. Enabling this profile requires a reviewed catalog and a separate account grant.

## Sources for reviewers

Review [OpenAI chat](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/), [ArliAI text](https://www.arliai.com/docs/api/text), [DeepSeek](https://api-docs.deepseek.com/), [MiniMax](https://platform.minimax.io/docs/guides/text-generation), [Z.ai](https://docs.z.ai/guides/overview/quick-start) and [Stripe Checkout](https://docs.stripe.com/api/checkout/sessions/create). Use merchant-specific documentation to confirm payment account configuration. The [OWASP SSRF prevention guide](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) explains why approved destinations, redirects and network controls need separate checks.
