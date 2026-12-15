#!/usr/bin/env node
// Narrow adapter for the reviewed sample. The parent supplies process isolation
// and a hard timeout. This is not a sandbox or a complete Standard Agent runtime.
import assert from "node:assert/strict";
import { lstat, readFile, realpath } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

function exactKeys(value, keys, symbols = []) {
  assert(value !== null && typeof value === "object" && !Array.isArray(value));
  assert.deepEqual(Object.getOwnPropertyNames(value).sort(), [...keys].sort());
  assert.deepEqual(Object.getOwnPropertySymbols(value), symbols);
}

function validInput(input) {
  exactKeys(input, ["observations"]);
  assert(Array.isArray(input.observations) && input.observations.length <= 100);
  assert(input.observations.every((value) => typeof value === "number" && Number.isFinite(value)));
}

function validSummary(summary, count) {
  exactKeys(summary, ["count", "total", "min", "max"]);
  assert.equal(summary.count, count);
  assert(Number.isFinite(summary.total));
  if (count === 0) {
    assert.equal(summary.total, 0);
    assert.equal(summary.min, null);
    assert.equal(summary.max, null);
  } else {
    assert(Number.isFinite(summary.min) && Number.isFinite(summary.max));
    assert(summary.min <= summary.max);
  }
}

async function regularFile(path) {
  const stat = await lstat(path);
  assert(stat.isFile() && !stat.isSymbolicLink());
}

async function main() {
  assert.equal(Number(process.versions.node.split(".")[0]), 24);
  assert(process.argv.length <= 3);
  const adjacent = join(dirname(fileURLToPath(import.meta.url)), "example");
  const packageRoot = resolve(process.argv[2] ?? adjacent);
  const rootStat = await lstat(adjacent);
  assert(rootStat.isDirectory() && !rootStat.isSymbolicLink());
  assert.equal(await realpath(packageRoot), await realpath(adjacent));
  const packagePath = join(packageRoot, "package.json");
  const entryPath = join(packageRoot, "index.js");
  await regularFile(packagePath);
  await regularFile(entryPath);
  const metadata = JSON.parse(await readFile(packagePath, "utf8"));
  assert.equal(metadata.name, "standardagent-cobra-analyst");
  assert.equal(metadata.version, "1.0.0");
  assert.equal(metadata.type, "module");
  assert.deepEqual(metadata.dependencies, { "@standardagents/spec": "0.46.0" });
  assert.deepEqual(metadata.standardagent, { entryAgents: ["cobra_analyst"] });

  const sdkRoot = join(packageRoot, "node_modules", "@standardagents", "spec");
  const sdkStat = await lstat(sdkRoot);
  assert(sdkStat.isDirectory() && !sdkStat.isSymbolicLink());
  const sdkPath = join(sdkRoot, "dist", "index.js");
  await regularFile(sdkPath);
  const sdkMetadata = JSON.parse(await readFile(join(sdkRoot, "package.json"), "utf8"));
  assert.equal(sdkMetadata.name, "@standardagents/spec");
  assert.equal(sdkMetadata.version, "0.46.0");
  assert.equal(sdkMetadata.exports["."].import, "./dist/index.js");
  const sdk = await import(pathToFileURL(sdkPath).href);
  assert.equal(sdk.SPEC_VERSION, "0.2.0");

  let bytes = 0;
  const chunks = [];
  for await (const chunk of process.stdin) {
    bytes += chunk.length;
    assert(bytes <= 16384);
    chunks.push(chunk);
  }
  const input = JSON.parse(Buffer.concat(chunks).toString("utf8"));
  validInput(input);

  // Loading happens only after the external review gate verifies the staged
  // package and its complete dependency closure. Imports execute trusted code.
  const packed = await import(pathToFileURL(entryPath).href);
  assert.deepEqual(Object.keys(packed).sort(), ["__meta", "agents", "handlers", "hooks", "models", "prompts", "tools"]);
  exactKeys(packed.__meta, ["packageId", "version", "entryAgents", "packedAt"]);
  assert.equal(packed.__meta.packageId, metadata.name);
  assert.equal(packed.__meta.version, metadata.version);
  assert.deepEqual(packed.__meta.entryAgents, ["cobra_analyst"]);
  assert.equal(packed.__meta.packedAt, 1797206400000);
  for (const registry of ["prompts", "tools", "models", "hooks"]) exactKeys(packed[registry], []);
  exactKeys(packed.agents, ["cobra_analyst"]);
  exactKeys(packed.handlers, ["summarize_observations"]);
  assert.equal(typeof packed.agents.cobra_analyst, "function");
  assert.equal(typeof packed.handlers.summarize_observations, "function");
  const agent = await packed.agents.cobra_analyst();
  assert.deepEqual(sdk.validateAgentDefinition(agent), []);
  exactKeys(agent, ["name", "sideA", "sideB", "maxSessionTurns"]);
  assert.deepEqual(agent, {
    name: "cobra_analyst", sideA: { handler: "summarize_observations" },
    sideB: { human: true }, maxSessionTurns: 1,
  });
  const handler = await packed.handlers.summarize_observations();
  assert(sdk.isHandler(handler));
  exactKeys(handler, ["description", "execute"], [sdk.HANDLER_SYMBOL]);
  assert.equal(typeof handler.description, "string");
  assert.equal(typeof handler.execute, "function");

  let messages = 0;
  let stopped = false;
  let violation = false;
  let response;
  const guard = (check) => {
    try { check(); } catch { violation = true; throw new Error("Unsupported execution"); }
  };
  const methods = Object.freeze({
    injectMessage: async (message) => {
      guard(() => {
        exactKeys(message, ["role", "content"]);
        assert(!stopped && messages === 0);
        assert.equal(message.role, "assistant");
        assert.equal(typeof message.content, "string");
        assert(Buffer.byteLength(message.content) <= 1024);
        validSummary(JSON.parse(message.content), input.observations.length);
      });
      response = message.content;
      messages += 1;
      return Object.freeze({ id: "summary", role: "assistant", content: response, created_at: 0 });
    },
    stopSession: async (options) => {
      guard(() => {
        exactKeys(options, ["result"]);
        assert(!stopped && messages === 1);
        assert.equal(options.result, response);
      });
      stopped = true;
    },
  });
  const state = new Proxy(methods, {
    get(target, key, receiver) {
      if (!Object.hasOwn(target, key)) {
        violation = true;
        throw new Error("Unsupported state surface");
      }
      return Reflect.get(target, key, receiver);
    },
  });
  await handler.execute(state, Object.freeze({
    id: "assignment", role: "user", content: JSON.stringify(input), created_at: 0,
  }));
  assert(!violation && messages === 1 && stopped);
  process.stdout.write(JSON.stringify({ summary: JSON.parse(response), messages, stopped, turns: 1 }) + "\n");
}

try {
  await main();
} catch {
  process.stderr.write("Package worker failed.\n");
  process.exitCode = 1;
}
