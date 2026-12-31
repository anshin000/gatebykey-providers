# Contributing

Use synthetic examples. Never attach credentials, raw logs, live orders, screenshots of dashboards or production traffic.

## Questions and answers

We maintain one [community Q&A](https://github.com/anshin000/gatebykey-vds/blob/main/FAQ.md) across both projects. [Ask a general question](https://github.com/anshin000/gatebykey-vds/issues/new?template=question.yml) or suggest an answer in [English](https://github.com/anshin000/gatebykey-vds/edit/main/FAQ.md) or [Russian](https://github.com/anshin000/gatebykey-vds/edit/main/FAQ.ru.md). Reference the relevant record, policy or test. For a suspected vulnerability follow [SECURITY.md](SECURITY.md) privately.

## Suggest any model or provider

[Open an LLM request](https://github.com/anshin000/gatebykey-providers/issues/new?template=llm.yml) and put the name in the issue title. A specific model, a provider or both are welcome. All other details are optional. If you see a match in [open requests](https://github.com/anshin000/gatebykey-providers/issues?q=is%3Aissue%20is%3Aopen%20label%3Allm), add a 👍 or a comment about your use case.

## Where to contribute

- **This repository** covers JSON provider records, the schema, the offline builder and catalog documentation. [Pick a first issue](https://github.com/anshin000/gatebykey-providers/labels/good%20first%20issue) or [browse requests for help](https://github.com/anshin000/gatebykey-providers/labels/help%20wanted). Check the assignee and comments before starting.
- **[GateByKey VDS](https://github.com/anshin000/gatebykey-vds)** covers the self-hosted installer, local grants and the code that signs or sends requests. [Use the connector guide](https://github.com/anshin000/gatebykey-vds/blob/main/CONTRIBUTING.md#provider-contributions) for changes there. Link related issues across both projects.

## Compatible text chat

The [Mistral AI example PR](https://github.com/anshin000/gatebykey-providers/pull/4) walks through the API checks. [Compare the changed files](https://github.com/anshin000/gatebykey-providers/pull/4/files) to see the JSON, tests and generated outputs together. Start your own branch from the latest `main`.

A provider record describes an endpoint. If your model uses a host already in the catalog, check the account’s model permissions first. For a different path, authentication scheme or response format, [propose the protocol change](https://github.com/anshin000/gatebykey-providers/issues/new?template=provider.yml) before writing a record.

1. Check the provider’s official documentation for the exact hostname, endpoint and authentication. Link it in the pull request. Confirm that the provider accepts the basic messages, model and token limit fields and returns an assistant message with token counts.
2. Add exactly one `llm/<id>/provider.json`. Use a unique lowercase ID, unique public DNS hostname and initial status `experimental`. Start from the [sample](README.md#add-a-compatible-chat-service).
3. Review [schema.json](schema.json) and the additional semantic checks in [catalog.py](catalog.py). A new service may use only `/chat/completions` or `/v1/chat/completions`.
4. Add an offline test with a synthetic success and a rejection. Include the expected destination and whether a provider call is allowed. No direct SDK or package dependencies.
5. Update [VERSION](VERSION), then run the checks below. Include generated files in the same change. If another provider lands first, update your branch from `main`, choose the next catalog version and rebuild.

```sh
python -IB catalog.py --build
python -IB catalog.py
python -B -m unittest discover -s tests -v
git diff --check
```

## Payment and new protocol proposals

Use the [provider request form](https://github.com/anshin000/gatebykey-providers/issues/new?template=provider.yml). Describe amounts in minor units, currencies, retries, callbacks, idempotency, confirmation and failure recovery. A new gateway-only record requires a corresponding reviewed protocol and destination policy. A new VDS operation additionally needs local order validation and response filtering. Never add a user-controlled signing template or runnable handler here.

## Review and release

- A provider version tracks that record. A catalog version tracks the entire release. Use semantic versions and increment a record version when its meaning changes.
- Keep existing IDs and endpoints stable. Use a new ID and a new owner-approved grant for a new destination. A change to a built-in endpoint also requires a reviewed connector change.
- Maintainers check names, domains, provenance and synthetic request captures. Status changes require review. `maintained` denotes a project-maintained profile, `community` a contributor-maintained entry and `experimental` an early integration. None proves successful live payments.
- Publish only a reviewed commit and deterministic catalog. Keep signing keys outside the repository and CI. The connector must validate a release independently. See [how to verify a bundled catalog](docs/architecture.md#verify-the-bundled-catalog).
