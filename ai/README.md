# AI Layer

Provider-independent AI orchestration. API routes should call this layer through
stable service interfaces rather than importing provider SDKs directly.

## Structure
- `providers/`: provider adapters and shared contracts.
- `orchestration/`: task flow, routing, and coordination.
- `prompts/`: versioned prompt templates.
- `memory/`: conversation/context persistence interfaces.
- `safety/`: input/output policy checks and validation.
- `schemas/`: typed request and response contracts.

Provider credentials must come from environment variables or a secret manager.
