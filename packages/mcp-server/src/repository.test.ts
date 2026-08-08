import assert from "node:assert/strict";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { CommonsRepository } from "./repository.js";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../../..");
const repository = new CommonsRepository(root);

test("search returns the seed governance claim", async () => {
  const results = await repository.search({ query: "admission endorsement" });
  assert.equal(results.length, 1);
  assert.equal(results[0].id, "aec:unit:3eec1d70-785a-4b52-8a55-f2f1f7355661");
});

test("fetch returns a complete record", async () => {
  const record = await repository.fetch("aec:unit:3eec1d70-785a-4b52-8a55-f2f1f7355661");
  assert.equal(record?.kind, "claim");
  assert.ok(Array.isArray(record?.evidence));
});

test("trace returns a graph envelope", async () => {
  const graph = await repository.trace("aec:unit:3eec1d70-785a-4b52-8a55-f2f1f7355661");
  assert.equal((graph.unit as Record<string, unknown>).kind, "claim");
  assert.ok(Array.isArray(graph.outgoing));
  assert.ok(Array.isArray(graph.incoming));
});

test("peers reads the federation manifest", async () => {
  const result = await repository.peers();
  assert.ok(Array.isArray(result.peers));
});
