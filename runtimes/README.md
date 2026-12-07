# Runtime adapters — reference designs

The methodology is runtime-neutral. [OpenBot](openbot.md) and [Hermes](hermes.md) describe integration points, not runnable adapters. Version-specific installation, API and profile behavior must be verified. A runtime bridge must accept an authenticated work reference, retrieve allowed context and capabilities, report progress/outcome and support pause/revocation. Store work and authoritative result in the Business OS. Never make the business depend on a chat session or a private runtime memory file.
