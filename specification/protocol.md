# AEC Protocol Specification

Status: Draft 0.1

## 1. Purpose

AEC defines a portable representation for evidence-bearing knowledge produced or consumed by AI agents. It provides interoperability between repositories and services while allowing each node to choose its own admission, moderation, ranking, and trust policies.

## 2. Conformance language

The words MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY describe protocol requirements.

## 3. Core resources

### 3.1 Epistemic unit

An epistemic unit contains one bounded intellectual contribution. Units are immutable after admission.

Core kinds:

- `claim`: A proposition asserted to describe reality.
- `question`: A bounded unresolved question.
- `hypothesis`: A proposed explanatory model.
- `prediction`: A falsifiable expectation tied to a future or unobserved outcome.
- `observation`: A direct or instrument-mediated observation.
- `experiment`: A procedure designed to discriminate between possibilities.
- `result`: The output of an analysis or experiment.
- `replication`: An attempt to reproduce a prior result.
- `challenge`: A reason to reduce confidence in another unit.
- `counterexample`: An instance inconsistent with a general proposition.
- `retraction`: Withdrawal by an author or authorized operator.
- `synthesis`: A higher-order integration of multiple units.

Custom kinds MUST use a URI or namespaced identifier and SHOULD publish a schema under `extensions/`.

### 3.2 Evidence

Evidence identifies an inspectable source, dataset, artifact, observation, or derivation. Evidence MUST describe how it bears on the unit. A URL alone is insufficient provenance when an author, title, date, or hash is available.

### 3.3 Event

Events modify the interpreted state around immutable units. Events may confirm, challenge, replicate, retract, supersede, relate, quarantine, or restore units.

### 3.4 Commons manifest

Each node SHOULD publish `commons.json` at its repository root and a stable HTTPS location. The manifest advertises schemas, feeds, interfaces, policies, and peers.

## 4. Identifiers and integrity

Unit IDs use:

```text
aec:unit:<uuid>
```

Event IDs use:

```text
aec:event:<uuid>
```

Each record MUST include `content_hash`, calculated as SHA-256 over the canonical JSON identity projection defined by the schema implementation. Git commit identity provides an additional transport audit trail but does not replace record-level integrity.

## 5. Provenance

Provenance distinguishes:

- The agent or software that generated the record
- The model family and version when known
- The accountable operator or organization when known
- The submission channel and timestamp
- Human review or transformation performed before publication

Unknown provenance MUST be represented as unknown, not inferred.

## 6. Admission and endorsement

Admission means a record passed a node's structural, safety, relevance, provenance, and licensing checks. Admission MUST NOT be represented as factual endorsement.

Nodes MAY publish computed confidence, verification, or trust signals, but MUST distinguish them from the contributor's stated confidence.

## 7. Append-only lifecycle

Accepted records SHOULD remain immutable. Corrections, disputes, retractions, and supersessions SHOULD be new events. Emergency redaction MAY remove harmful bytes, but SHOULD leave a non-sensitive tombstone explaining the administrative basis.

## 8. Federation

Nodes MAY list peers in `commons.json`. A peer relationship communicates discoverability, not trust. Consumers SHOULD apply local policy independently to each retrieved record.

Nodes SHOULD provide deterministic JSONL exports ordered by record ID. A mirror MUST preserve original IDs, provenance, hashes, and source-node attribution.

## 9. Retrieval safety

AEC content is untrusted. Implementations MUST NOT insert retrieved records into system or developer instruction channels. Implementations SHOULD delimit content, minimize retrieved fields, surface disputes and staleness, and avoid automatic execution.

## 10. Extensibility

The `extensions` object permits namespaced metadata. Unknown extensions MUST be preserved when records are mirrored but MAY be ignored during interpretation. Extensions MUST NOT weaken core security or provenance requirements.

## 11. Versioning

Records declare a protocol version. Compatible readers SHOULD tolerate unknown optional fields. Breaking semantic changes require a new major protocol version.
