import { defineAgent, defineHandler } from "@standardagents/spec";

/** @typedef {{count: number, total: number, min: number|null, max: number|null}} Summary */

/**
 * Summarize only the explicitly supplied numeric observations.
 * @param {unknown} input
 * @returns {Summary}
 */
function summarize(input) {
  if (
    input === null || typeof input !== "object" || Array.isArray(input) ||
    Object.keys(input).length !== 1 || !("observations" in input) ||
    !Array.isArray(input.observations) || input.observations.length > 100 ||
    !input.observations.every((value) => typeof value === "number" && Number.isFinite(value))
  ) {
    throw new Error("Invalid observations");
  }
  const observations = input.observations;
  let total = 0;
  for (const value of observations) {
    total += value;
    if (!Number.isFinite(total)) throw new Error("Summary exceeds numeric bounds");
  }
  return {
    count: observations.length,
    total,
    min: observations.length ? Math.min(...observations) : null,
    max: observations.length ? Math.max(...observations) : null,
  };
}

/** @type {import("@standardagents/spec").PackedExports["agents"]} */
export const agents = Object.freeze({
  cobra_analyst: async () => defineAgent({
    name: "cobra_analyst",
    sideA: { handler: "summarize_observations" },
    sideB: { human: true },
    maxSessionTurns: 1,
  }),
});

/** @type {import("@standardagents/spec").PackedExports["handlers"]} */
export const handlers = Object.freeze({
  summarize_observations: async () => defineHandler({
    description: "Return count, total, minimum and maximum for supplied numeric observations.",
    execute: async (state, message) => {
      if (message.role !== "user" || typeof message.content !== "string") {
        throw new Error("Invalid assignment message");
      }
      const result = JSON.stringify(summarize(JSON.parse(message.content)));
      await state.injectMessage({ role: "assistant", content: result });
      await state.stopSession({ result });
    },
  }),
});

/** @type {import("@standardagents/spec").PackedExports["prompts"]} */
export const prompts = Object.freeze({});
/** @type {import("@standardagents/spec").PackedExports["tools"]} */
export const tools = Object.freeze({});
/** @type {import("@standardagents/spec").PackedExports["models"]} */
export const models = Object.freeze({});
/** @type {import("@standardagents/spec").PackedExports["hooks"]} */
export const hooks = Object.freeze({});

/** @type {import("@standardagents/spec").PackedMeta} */
export const __meta = Object.freeze({
  packageId: "standardagent-cobra-analyst",
  version: "1.0.0",
  entryAgents: ["cobra_analyst"],
  packedAt: 1797206400000,
});
