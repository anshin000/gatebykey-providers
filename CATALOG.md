# Provider catalog 0.1.0-rc.3

All destinations use HTTPS. The media record lists the allowed methods and paths. Hosts marked *owner* must be confirmed locally.
Check the runtime support matrix for each mode. Status describes maintenance, not a live transaction or an endorsement.

| Provider | Protocol | Host | Path | Status | Version |
| --- | --- | --- | --- | --- | --- |
| [ArliAI](llm/arliai/provider.json) | chat-v1 | api.arliai.com | /v1/chat/completions | experimental | 1.0.0 |
| [BetaTransfer](payments/betatransfer/provider.json) | betatransfer-checkout-v1 | *owner* | /api/payment | maintained | 1.0.0 |
| [ContentGenerator](media/contentgenerator/provider.json) | generation-v1 | contentgenerator.aigirlfactory.com | /api/gf/generation-api/v1 | experimental | 1.0.0 |
| [DeepSeek](llm/deepseek/provider.json) | chat-v1 | api.deepseek.com | /chat/completions | experimental | 1.0.0 |
| [MiniMax](llm/minimax/provider.json) | chat-v1 | api.minimax.io | /v1/chat/completions | maintained | 1.0.0 |
| [NOWPayments](payments/nowpayments/provider.json) | nowpayments-invoice-v1 | api.nowpayments.io | /v1/invoice | maintained | 1.0.0 |
| [OneCapital](payments/onecapital/provider.json) | onecapital-order-v1 | api.1capital.capital | /v1/orders | maintained | 1.0.0 |
| [OpenAI](llm/openai/provider.json) | chat-v1 | api.openai.com | /v1/chat/completions | maintained | 1.0.0 |
| [Stripe](payments/stripe/provider.json) | stripe-checkout-v1 | api.stripe.com | /v1/checkout/sessions | maintained | 1.0.0 |
| [Z.ai](llm/zai/provider.json) | chat-v1 | api.z.ai | /api/coding/paas/v4/chat/completions | maintained | 1.0.0 |
