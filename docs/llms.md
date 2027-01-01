# LLM providers and signup links

Choose a provider, then [check the setup for your mode](https://gatebykey.com/quickstart/#connection-paths). The table covers text chat. The automatic Free and Connect installers use one OpenAI model. Private requires a local grant for each destination. Cloud workers can use your provider credentials.

| Provider | API or account | Private | Cloud |
| --- | --- | --- | --- |
| [Anthropic Claude](../llm/anthropic/provider.json) | [Console](https://platform.claude.com/) | — | Messages |
| [Arka 1.3 Max](../llm/arka/provider.json) | [BuildItOmi](https://arka.builditomi.com/docs) · [Optional invite](#builditomi-invite) | Experimental in the updated connector after rc.3 | — |
| [ArliAI](../llm/arliai/provider.json) | [ArliAI](https://www.arliai.com/) | Experimental | Chat |
| [DeepSeek](../llm/deepseek/provider.json) | [API guide](https://api-docs.deepseek.com/) | Experimental | Chat |
| [Google Gemini](../llm/gemini/provider.json) | [AI Studio](https://aistudio.google.com/) | Experimental | Chat |
| [Groq](../llm/groq/provider.json) | [Console](https://console.groq.com/) | Experimental | Chat |
| [MiniMax](../llm/minimax/provider.json) | [API guide](https://platform.minimax.io/docs/guides/quickstart) | Chat | Chat |
| [Mistral AI](../llm/mistral/provider.json) | [Console](https://console.mistral.ai/) | Experimental | Chat |
| [OpenAI](../llm/openai/provider.json) | [Platform](https://platform.openai.com/) | Chat | Chat |
| [xAI Grok](../llm/xai/provider.json) | [API guide](https://docs.x.ai/) | Experimental | Chat |
| [Z.ai Coding](../llm/zai/provider.json) | [Developer platform](https://z.ai/model-api) | Coding endpoint | Coding endpoint |

## BuildItOmi invite

**Referral disclosure.** If you use [our invitation to BuildItOmi](https://auth.builditomi.com/signup?ref=RUGX3E8K), you and the inviter each receive one month of Plus after you complete your first task or API request. The invitation says no card is required. Check the current offer at signup. You can also [sign up directly](https://auth.builditomi.com/signup).

The reward is a Plus membership. Check the provider's API allowance and pricing separately. Either signup route uses the same GateByKey profile. No referral code travels in API requests.

## Arka text chat

Use the model ID `arka-1.3-max` with a dedicated BuildItOmi credential. Allow only the model and response length your project needs. The profile uses Bearer authentication and sends `max_tokens` to `https://api.builditomi.com/v1/chat/completions`. Keep the account signup URL out of your routing configuration.

See the [API reference](https://arka.builditomi.com/docs), [public model list](https://api.builditomi.com/v1/models) and [provider submission](https://github.com/anshin000/gatebykey-providers/issues/20). This profile covers non-streaming text chat. Image and audio input require separate end-to-end support.
