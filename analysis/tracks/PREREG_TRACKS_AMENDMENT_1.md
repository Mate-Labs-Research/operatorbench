# PREREG_TRACKS amendment 1: model APIs and retention (3 December 2026)

Made after the draw and before any pack was built or any model run on these families. Amends section 9.7, second
bullet.

## Change

Held-out packs reach models only through the providers' developer APIs (Anthropic API, OpenAI API, Google Vertex AI),
whose terms exclude training on API inputs and outputs. Two of them keep API traffic for a limited time for abuse
monitoring under their standard terms (Anthropic and OpenAI: up to 30 days). Mate asks each provider for zero data
retention on the accounts used; until a provider grants it, evaluation runs under that provider's standard API terms,
and the paper states which terms applied to each model. Packs are never uploaded to a consumer chat app.

## Reason

Section 9.7 said "APIs whose terms exclude retention and training". Standard developer API terms exclude training but
allow short retention for abuse monitoring, so the original sentence could not be met on the accounts Mate uses today.
The same terms already applied to the routine and hardened real-store splits.
