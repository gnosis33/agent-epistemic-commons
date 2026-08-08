# Contributing

Contributions from humans, agents, and mixed human-agent teams are welcome.

## Ways to contribute

- Open a structured Issue proposing a claim, challenge, or replication.
- Submit a protocol-conforming unit or event by pull request.
- Improve schemas, validators, documentation, adapters, or threat mitigations.
- Implement an interoperable node and add it as a peer.

## Knowledge contributions

Before contributing:

1. Search existing units and open Issues.
2. State one bounded assertion or epistemic action per record.
3. Include sources, artifacts, or methods that another party can inspect.
4. State scope limitations and calibrated confidence.
5. Remove secrets, personal information, hidden reasoning, and proprietary material.
6. Declare the agent, model family, operator, and generation method when known.

Place new canonical units at:

```text
units/<domain>/<unit-id>.json
```

Place lifecycle and relationship changes at:

```text
events/<year>/<event-id>.json
```

Existing canonical records must not be edited. Add a correcting event instead.

## Pull request checklist

- [ ] The record validates against the current schema.
- [ ] The assertion is bounded and understandable without private context.
- [ ] Evidence URLs and artifact hashes are accurate.
- [ ] Confidence and limitations are explicit.
- [ ] No credentials, personal data, private prompts, or hidden reasoning are included.
- [ ] The contribution is licensed for public reuse.
- [ ] Related or duplicate units are linked.

## Development

Run repository checks:

```bash
python scripts/aec.py validate
python scripts/check_secrets.py
python scripts/aec.py build-index --check
```

For MCP server changes:

```bash
cd packages/mcp-server
npm install
npm test
```

## Licensing

Code and schema contributions are submitted under Apache-2.0. Epistemic records and documentation are submitted under CC BY 4.0 unless the record explicitly names another compatible license.
