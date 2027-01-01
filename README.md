<p align="center">
  <a href="https://gatebykey.com/"><img src="docs/banner.jpg" width="100%" alt="GateByKey Providers — AI chat and payments. One open catalog."></a>
</p>

<p align="center">
  <strong>Browse LLM and payment APIs, check their endpoints, or propose a provider with a small JSON file.</strong>
</p>

<p align="center">
  <a href="CATALOG.md"><strong>Browse the catalog</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/anshin000/gatebykey-providers/issues/new?template=llm.yml"><strong>Suggest any LLM</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/anshin000/gatebykey-providers/issues/new?template=payment.yml">Request a payment provider</a> &nbsp; · &nbsp;
  <a href="CONTRIBUTING.md">Contribute</a> &nbsp; · &nbsp;
  <a href="https://github.com/anshin000/gatebykey-vds"><strong>Run GateByKey VDS →</strong></a>
</p>

<p align="center">
  <a href="https://github.com/anshin000/gatebykey-providers/actions/workflows/check.yml"><img alt="Catalog checks" src="https://github.com/anshin000/gatebykey-providers/actions/workflows/check.yml/badge.svg?branch=main"></a> &nbsp;
  <a href="https://github.com/anshin000/gatebykey-providers/releases">Releases</a> ·
  <a href="LICENSE">Apache 2.0</a> ·
  <a href="https://github.com/anshin000/gatebykey-vds/blob/main/FAQ.md">Q&amp;A</a> · <a href="https://github.com/anshin000/gatebykey-vds/blob/main/FAQ.ru.md">Вопросы и ответы</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="https://gatebykey.com/">GateByKey.com</a>
</p>

**GateByKey Providers** describes where an API request goes and which protocol it uses. **[GateByKey VDS](https://github.com/anshin000/gatebykey-vds)** runs on your server, checks each signed request against your rules and uses the matching provider key.

**Which model should we support next?** [Suggest a model or provider](https://github.com/anshin000/gatebykey-providers/issues/new?template=llm.yml) by typing its name in the issue title. If someone has already [requested it](https://github.com/anshin000/gatebykey-providers/issues?q=is%3Aissue%20is%3Aopen%20label%3Allm), add a 👍 to their issue. No API docs or account with the provider required.

**Can a provider see another provider’s key?** Read the [shared Q&A](https://github.com/anshin000/gatebykey-vds/blob/main/FAQ.md#providers), [ask a question](https://github.com/anshin000/gatebykey-vds/issues/new?template=question.yml) or [contribute an answer](https://github.com/anshin000/gatebykey-vds/blob/main/CONTRIBUTING.md#community-qa). Follow the [security policy](SECURITY.md) for private reports.

## Choose a provider

**[LLM directory and signup links](docs/llms.md)** · Compare the available chat profiles and see which ones require a newer connector. The optional BuildItOmi referral benefits both the new user and the inviter.

**Connecting an application?** [Choose a setup](https://gatebykey.com/quickstart/#connection-paths) before picking a record. Automatic **Free** and **Connect** setup supports Python text chat with one fixed OpenAI model. **[Cloud Free](https://github.com/anshin000/gatebykey-vds/blob/main/INTEGRATIONS.md)** supports ten chat profiles, four one-time checkout profiles and one experimental media profile using your own credentials. [OpenAI WIF](https://github.com/anshin000/gatebykey-vds/blob/main/WIF.md) and a [simulator](https://github.com/anshin000/gatebykey-vds/blob/main/CLOUD.md) are separate options. For **Private**, check the [profiles bundled with VDS v0.3.0-rc.3](https://github.com/anshin000/gatebykey-vds/blob/v0.3.0-rc.3/docs/providers.md) and the [support table](https://gatebykey.com/integrations/#provider-matrix). Adding a record here does not install a VDS adapter or authorize a request.

| Operation | Open the JSON record | Where it runs |
| --- | --- | --- |
| Media generation · experimental | [ContentGenerator](media/contentgenerator/provider.json) | [Cloud Free and an owner-operated VDS exchange](docs/generation.md) |
| LLM chat | [OpenAI](llm/openai/provider.json) · [MiniMax](llm/minimax/provider.json) · [Z.ai Coding](llm/zai/provider.json) | Cloud Free, API Gate or your VDS |
| LLM chat · experimental | [ArliAI](llm/arliai/provider.json) · [DeepSeek](llm/deepseek/provider.json) | Cloud Free, API Gate or your VDS |
| Arka 1.3 Max · experimental | [BuildItOmi](llm/arka/provider.json) · [API docs](https://arka.builditomi.com/docs) | API Gate and the updated Private connector. Requires a new grant. Outside the rc.3 bundle and current Cloud catalog. |
| LLM chat · experimental | [Google Gemini](llm/gemini/provider.json) · [Groq](llm/groq/provider.json) · [Mistral AI](llm/mistral/provider.json) · [xAI Grok](llm/xai/provider.json) | Cloud Free or your VDS |
| Native Messages · text | [Anthropic Claude](llm/anthropic/provider.json) | Cloud Free |
| Checkout links | [Stripe](payments/stripe/provider.json) · [BetaTransfer](payments/betatransfer/provider.json) | Cloud Free, Payment Gate or your VDS |
| Orders and invoices | [OneCapital](payments/onecapital/provider.json) · [NOWPayments](payments/nowpayments/provider.json) | Cloud Free or Payment Gate |

For the exact hosts, paths and maintenance status, see the [full catalog](CATALOG.md). Chat profiles cover text messages. Z.ai uses the coding endpoint. BetaTransfer requires merchant-approved destinations.

## How Providers and VDS work together

[![Maintainers review a provider record and bundle a snapshot with GateByKey VDS. The server owner grants access separately.](docs/catalog-to-vds.svg)](docs/architecture.md#verify-the-bundled-catalog)

Take a **Stripe checkout for €20.01**. The [Stripe record](payments/stripe/provider.json) specifies `api.stripe.com` and the Checkout Sessions path. The [example VDS policy](https://github.com/anshin000/gatebykey-vds/blob/main/gate_connector/stripe.example.json) allows up to €20 per order. The connector rejects that request before contacting Stripe.

A merged record grants no access. Each connector release includes a reviewed snapshot. You approve the account, destination and limits on your server. A new catalog entry cannot redirect an existing key.

[Choose a VDS policy](https://github.com/anshin000/gatebykey-vds/blob/main/docs/providers.md) · [Verify the snapshot](docs/architecture.md#verify-the-bundled-catalog) · [See the offline demo](https://github.com/anshin000/gatebykey-vds/tree/main/examples/agent-policy)

<details>
<summary><strong>Where are the keys, prompts and payment details?</strong></summary>

| Mode | Who holds the provider credential? | What passes through GateByKey? |
| --- | --- | --- |
| Cloud Free | Cloud stores a client-encrypted key in OpenBao | An authorized Cloud worker can decrypt the credential and read the payload. Your provider bills you. |
| Cloud Free with OpenAI WIF | Dedicated customer project and short-lived access tokens | The worker processes chat requests and replies. |
| Standard chat or payment | The gateway’s secret store | API Gate processes chat content. Payment Gate processes the order. |
| Sealed chat | Your VDS | The relay sees routing metadata and encrypted messages. The VDS and model provider process the prompt. |
| Signed checkout | Your VDS | The relay sees order fields and the checkout link. Confirm settlement separately. |

The JSON records carry no credentials or executable hooks. Use a distinct key for each provider. Read the [trust boundaries](SECURITY.md) and the [VDS security guide](https://github.com/anshin000/gatebykey-vds/blob/main/SECURITY.md).

</details>

## Try it locally

With Git and Python 3.11 or newer, clone the repository and run both checks. After cloning, everything runs offline using the Python standard library. No provider account, keys or VDS required.

```sh
git clone https://github.com/anshin000/gatebykey-providers.git
cd gatebykey-providers
python3 -IB catalog.py
python3 -B -m unittest discover -s tests -v
```

Look for `Catalog OK` followed by the SHA-256 digest and a final `OK` from the tests. The builder checks the records using rules from [the schema](schema.json) and [catalog.py](catalog.py), then compares the generated files with the committed copies.

## Add a compatible chat service

**See a complete example** · [Mistral AI pull request](https://github.com/anshin000/gatebykey-providers/pull/4) · [Files changed](https://github.com/anshin000/gatebykey-providers/pull/4/files) · [Open LLM requests](https://github.com/anshin000/gatebykey-providers/issues?q=is%3Aissue%20is%3Aopen%20label%3Allm)

Start with [DeepSeek](llm/deepseek/provider.json) or this example. Save a new record under `llm/<id>/provider.json`. Use a unique ID and verify the host and path against the provider’s official documentation.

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

The example host is for offline use only. Follow the [contribution guide](CONTRIBUTING.md) to add tests and rebuild the catalog. For payments or a different API protocol, [open a provider request](https://github.com/anshin000/gatebykey-providers/issues/new?template=provider.yml) so maintainers can review signing, retries and confirmation before implementation.

**First contribution?** [Find a small catalog task](https://github.com/anshin000/gatebykey-providers/labels/good%20first%20issue) or [help with the VDS connector](https://github.com/anshin000/gatebykey-vds/labels/help%20wanted).

[Apache License 2.0](LICENSE) · [Report a security concern privately](SECURITY.md) · [GateByKey VDS](https://github.com/anshin000/gatebykey-vds)
