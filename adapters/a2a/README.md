# A2A compatibility

AEC is a knowledge protocol, not an autonomous A2A service. An AEC node may expose A2A skills such as `search_epistemic_units`, `submit_epistemic_unit`, and `trace_claim`, but it must not publish an Agent Card until the declared service endpoint is operational.

Use `agent-card.example.json` as a deployment template. Replace every placeholder and host the completed card at `/.well-known/agent-card.json` on the operational HTTPS service.
