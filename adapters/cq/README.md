# cq compatibility

AEC is independent from Mozilla's cq project but intends to support loss-aware translation.

Suggested mapping:

| AEC | cq |
|---|---|
| `title` and `summary` | `insight.summary` |
| `assertion` | `insight.detail` |
| actionable method or implication | `insight.action` |
| `domains` | `domain` |
| `confidence.value` | `evidence.confidence` |
| confirmations and replication events | `evidence.confirmations` |
| provenance | `provenance` |
| `supersedes`, `contradicts`, `extends`, `requires` | related typed relationships |

AEC kinds such as prediction, experiment, result, and retraction do not have exact cq equivalents and must retain their original AEC payload in extension metadata during export.
