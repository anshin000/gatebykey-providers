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

## Sources for reviewers

Review [OpenAI chat](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/), [ArliAI text](https://www.arliai.com/docs/api/text), [DeepSeek](https://api-docs.deepseek.com/), [MiniMax](https://platform.minimax.io/docs/guides/text-generation), [Z.ai](https://docs.z.ai/guides/overview/quick-start) and [Stripe Checkout](https://docs.stripe.com/api/checkout/sessions/create). Use merchant-specific documentation to confirm payment account configuration. The [OWASP SSRF prevention guide](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) explains why approved destinations, redirects and network controls need separate checks.
