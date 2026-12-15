#!/usr/bin/env node
// Uses the installed upstream SDK. This checks definitions, not runtime conformance.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

try {
  assert.equal(process.argv.length, 2);
  const root = join(dirname(fileURLToPath(import.meta.url)), "example");
  const sdkMetadata = JSON.parse(await readFile(join(root, "node_modules/@standardagents/spec/package.json"), "utf8"));
  assert.equal(sdkMetadata.version, "0.46.0");
  const sdk = await import(pathToFileURL(join(root, "node_modules/@standardagents/spec/dist/index.js")).href);
  assert.equal(sdk.SPEC_VERSION, "0.2.0");
  const packed = await import(pathToFileURL(join(root, "index.js")).href);
  const agent = await packed.agents.cobra_analyst();
  const handler = await packed.handlers.summarize_observations();
  assert.deepEqual(sdk.validateAgentDefinition(agent), []);
  assert(sdk.isHandler(handler));
  const invalid = [
    { ...agent, sideB: undefined },
    { ...agent, sideA: { handler: "summarize_observations", prompt: "undeclared" } },
    { ...agent, sideA: { handler: "summarize_observations", maxSteps: 1 } },
    { ...agent, maxSessionTurns: 0 },
  ];
  for (const value of invalid) {
    assert(sdk.validateAgentDefinition(value).some((issue) => issue.severity === "error"));
    assert.throws(() => sdk.defineAgent(value));
  }
  process.stdout.write(JSON.stringify({
    sdk: "@standardagents/spec", sdk_version: sdkMetadata.version,
    specification_version: sdk.SPEC_VERSION, agent_definition: "valid",
    handler_brand: "valid", invalid_definitions_rejected: invalid.length,
  }) + "\n");
} catch {
  process.stderr.write("Upstream definition check failed.\n");
  process.exitCode = 1;
}
