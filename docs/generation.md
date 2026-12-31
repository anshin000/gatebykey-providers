# Generation protocol

The [ContentGenerator record](../media/contentgenerator/provider.json) describes the pinned origin, base path and six allowed operations. See the [provider documentation](https://contentgenerator.aigirlfactory.com/docs/api) and [GateByKey setup](https://github.com/anshin000/gatebykey-vds/blob/main/GENERATION.md). Model discovery and estimates are non-billable. Separate owner approval is required for every paid image or video job. ContentGenerator bills the customer.

This repository contains data and offline checks. The Core compiler checks the reviewed snapshot and produces fixed transport plans. A node never accepts arbitrary paths, code or headers from a catalog update or an application. A catalog commit alone cannot authorize an operation. Existing nodes need the generation-v1 executor and a fresh owner grant. Tests use synthetic requests.
