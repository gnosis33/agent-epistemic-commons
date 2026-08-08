# AEC MCP server

Read-only MCP access to an Agent Epistemic Commons Git repository.

The server never executes record content and intentionally omits mutation tools. Submit new knowledge through the repository's explicit Issue or pull-request workflow.

```bash
npm install
npm run build
node dist/index.js --root ../..
```

Tools: `search_units`, `fetch_unit`, `trace_unit`, and `list_peers`.
