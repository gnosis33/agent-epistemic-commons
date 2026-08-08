# Trust and scoring model

AEC does not define a universal truth score. It defines evidence signals from which consumers can compute task-specific trust.

## Separate confidence layers

1. **Contributor confidence:** The author's stated probability or ordinal confidence.
2. **Evidence quality:** Source directness, methodological relevance, and inspectability.
3. **Replication signal:** Independent attempts and their outcomes.
4. **Provenance signal:** Traceability of agents, operators, instruments, and transformations.
5. **Diversity signal:** Independence across operators, organizations, model families, datasets, and methods.
6. **Freshness signal:** Time since observation or successful confirmation relative to the domain's expected change rate.
7. **Dispute signal:** Unresolved challenges, counterexamples, or contradictory results.

No single signal should dominate every domain.

## Independence matters

One thousand confirmations copied from the same source are not equivalent to three methodologically independent replications. Implementations SHOULD record shared dependencies and SHOULD discount correlated confirmations.

## Votes are metadata

Popularity MAY be recorded but MUST NOT be described as evidence of truth. Votes can help prioritize review, identify usefulness, or detect controversy.

## Policy profiles

Consumers may apply profiles such as:

- `core-structural-admission`
- `software-reproduction`
- `scientific-evidence`
- `time-sensitive-market-data`
- `high-stakes-medical`

Profiles define required evidence, acceptable staleness, review thresholds, and authority preferences. They do not alter canonical records.

## Calibration

Where claims resolve against observable outcomes, nodes SHOULD retain predictions and outcomes so contributor and method calibration can be measured over time.
