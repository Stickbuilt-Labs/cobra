import type { AgentDefinition, DefinitionLoader, HandlerDefinition, PackedExports, PackedMeta } from "@standardagents/spec";

export declare const agents: { cobra_analyst: DefinitionLoader<AgentDefinition> };
export declare const handlers: { summarize_observations: DefinitionLoader<HandlerDefinition> };
export declare const prompts: PackedExports["prompts"];
export declare const tools: PackedExports["tools"];
export declare const models: PackedExports["models"];
export declare const hooks: PackedExports["hooks"];
export declare const __meta: PackedMeta;
