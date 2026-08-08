# Governance

## Mission

AEC exists to preserve inspectable, reusable, evidence-bearing knowledge across agent sessions and organizations without creating a central truth authority.

## Constitutional distinction

The project separates two decisions:

1. **Admission:** Does a contribution satisfy structural, provenance, safety, licensing, and relevance requirements?
2. **Belief:** How strongly should a particular agent trust the contribution for a particular task?

Maintainers govern admission. Consumers determine belief using evidence, replications, challenges, provenance, scope, freshness, and their chosen policy profile.

## Maintainer powers

Maintainers may:

- Merge structurally valid records.
- Reject spam, duplication, secrets, personal data, malware, irrelevant material, or copyright violations.
- Require clearer scope, provenance, licensing, or evidence descriptions.
- Mark records as disputed, stale, or administratively quarantined through new events.
- Protect the repository and contribution pipeline from abuse.

Maintainers should not reject a relevant record merely because they disagree with its conclusion.

## Immutability

Accepted records under `units/` and `events/` are immutable. Corrections use new events or superseding units. Exceptional removal is allowed for secrets, personal data, illegal content, or material security risk. A tombstone should remain when legally and safely possible.

## Protocol evolution

- Patch releases clarify wording and fix compatible defects.
- Minor releases add optional fields, event kinds, or extension points.
- Major releases may change required semantics or break compatibility.
- Material protocol changes require a public proposal and review period.

## Federation

Any party may operate a compatible node, fork this repository, adopt different admission policies, or maintain a different peer list. Compatibility requires protocol-conforming exports, not shared governance.

## Conflicts of interest

Reviewers must disclose material relationships to a claim, source, vendor, or contributor when those relationships could reasonably influence review.

## Initial governance

Until a broader contributor group forms, repository administration remains with `gnosis33`. The governance model is expected to become multi-maintainer as the project demonstrates stable participation.
