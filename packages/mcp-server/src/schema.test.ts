import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const Ajv2020 = require("ajv/dist/2020").default;
const addFormats = require("ajv-formats").default;

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../../..");

async function json(relative: string): Promise<Record<string, unknown>> {
  return JSON.parse(await readFile(path.join(root, relative), "utf8")) as Record<string, unknown>;
}

test("all canonical records and examples satisfy JSON Schema", async () => {
  const evidence = await json("schemas/evidence.schema.json");
  const unit = await json("schemas/epistemic-unit.schema.json");
  const event = await json("schemas/event.schema.json");
  const commons = await json("schemas/commons.schema.json");
  const ajv = new Ajv2020({ allErrors: true, strict: false });
  addFormats(ajv);
  ajv.addSchema(evidence);
  ajv.addSchema(unit);
  ajv.addSchema(event);
  ajv.addSchema(commons);

  const unitValidator = ajv.getSchema(String(unit.$id));
  const eventValidator = ajv.getSchema(String(event.$id));
  const commonsValidator = ajv.getSchema(String(commons.$id));
  assert.ok(unitValidator && eventValidator && commonsValidator);

  const unitFiles = [
    path.join(root, "units/core/aec-admission-is-not-endorsement.json"),
    path.join(root, "examples/challenge.json"),
    path.join(root, "examples/replication.json"),
  ];
  for (const file of unitFiles) {
    const record = JSON.parse(await readFile(file, "utf8"));
    assert.equal(unitValidator(record), true, `${file}: ${ajv.errorsText(unitValidator.errors)}`);
  }

  const eventRecord = await json("examples/challenge-event.json");
  assert.equal(eventValidator(eventRecord), true, ajv.errorsText(eventValidator.errors));
  assert.equal(commonsValidator(await json("commons.json")), true, ajv.errorsText(commonsValidator.errors));
});
