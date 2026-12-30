# Security policy

Report suspected credential exposure privately using GitHub’s private vulnerability reporting feature if available, or contact the operator who supplied the deployment. Share a version, synthetic reproducer and expected denial. Never paste secrets into a public issue.

## Review boundary

Treat the checkout and all pull requests as untrusted. Run contributor tools in a disposable environment without credentials. The connector consumes a bounded data artifact. It does not import this repository's Python files or auto-update its trust roots.

- Reject foreign or duplicate fields, provider IDs, executable content and redirects. A catalog cannot supply request headers, tokens, arbitrary URLs, authentication code, callback URLs or access grants.
- Pin the release identity and digest through a separate trusted channel. Review the hostname independently of the suggested record. Exact HTTPS host checks do not replace outbound firewall rules, DNS controls or certificate validation.
- A malicious provider can retain or transform what you send it. Use a distinct credential per provider. Treat reused keys and data embedded in prompts as exposed to that destination.
- An internal API key authenticates a request to the gateway. Forwarding it as a provider credential is prohibited. In standard mode the trusted gateway processes the provider credential. In sealed mode the customer node and the selected provider are trusted for the plaintext.
- BetaTransfer uses a legacy signature and an outbound query token. Disable it if your policy disallows either. Never log the full URL. Treat unknown checkout outcomes as reconciliation events.
- The app signing key, owner console, release signer and VDS operating system are trust anchors. Node compromise is outside the protection of a catalog.

For suspected exposure, revoke the grant, rotate the provider credential, suspend the affected route and reconcile pending orders before retrying.
