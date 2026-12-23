# Review a versioned capability package

This optional example checks a native package and its installed dependencies before loading executable definitions. It then runs one small Analyst assignment in a fresh process. Start with the [capability package convention](../../conventions/capability-packages.md).

The package summarizes supplied numbers. It uses Standard Agent Specification packaging and the actual upstream SDK. Its review packet stays outside the native package and links the tested contents to the existing [Analyst manifest](../manifest/examples/analyst.json). It does not replace Agent Skills, install capabilities into an agent or change the current [bootstrap installation](../../INSTALL.md).

## Run the example

The reference adapter requires a POSIX host, Python 3.10 or later, Node.js 24 and npm. The checked installation used npm 11.21.3. No model, provider account or credential is required.

Review the [package metadata](example/package.json) and [lockfile](example/package-lock.json), then prepare the optional local dependencies. The native install uses the exact lock and disables lifecycle scripts. It is an explicit setup step; the checker never installs packages.

```sh
python -m pip install -r resources/packages/requirements.txt
npm ci --prefix resources/packages/example --ignore-scripts --audit=false --fund=false
python -B resources/packages/preflight.py --at 2026-12-14T12:00:00Z
python -B resources/packages/preflight.py --at 2026-12-14T12:00:00Z --run resources/packages/examples/observations.json
python -B -m unittest discover -s resources/packages -v
```

The review fixture covers December 14, 2026 UTC. `--at` supplies a fixed clock only to reproduce this synthetic case. Omit it when checking current time. A real host must authenticate the review, establish current authority and use a trusted clock; changing a timestamp or recomputing a hash cannot create approval.

The sample `[4, 8, 12]` produces count `3`, total `24`, minimum `4` and maximum `12`. The receipt records `execution: "completed"`, `acceptance: "pending_review"` and `activation: "not_performed"`. Successful arithmetic does not close an organizational goal.

## Native package and version pins

| Item | Version and role |
| --- | --- |
| Local native package | `standardagent-cobra-analyst@1.0.0` |
| Standard Agent Specification | `0.2.0`, the external definition and packaging contract |
| Upstream SDK | `@standardagents/spec@0.46.0`, an exact direct dependency |
| Transitive dependency | `zod@4.6.7`, resolved exactly in npm lockfile version 3 |
| Native process | Node.js 24, required by the optional reference adapter |
| Existing Agent Skill | `verification-before-completion`, pinned by source revision and file hash without modifying it |

The [package entry point](example/index.js) exports lazy definition registries and native `__meta`. Its single agent has a deterministic handler on side A, a human-backed side B and `maxSessionTurns: 1`. The handler emits one summary and calls `state.stopSession`. Empty model, tool and hook registries keep the example scoped to local computation. [Type declarations](example/index.d.ts) make the JavaScript package consumable with the upstream SDK's types.

These are separate version axes: package `1.0.0`, specification `0.2.0` and SDK `0.46.0` are not interchangeable. The SDK's declared Zod range remains native npm metadata; the lock selects the actual version. The checker uses `npm ls --all --json --offline` on the staged installed closure to verify compatibility instead of implementing npm range resolution itself.

The package layout follows the [Standard Agent packaging contract](https://standardagentspec.org/0.2.0/distribution/packaging/). Its deterministic turn uses the [handler contract](https://standardagentspec.org/0.2.0/specification/handlers/). This reference does not implement every feature of a Standard Agent runtime.

## What the review covers

The [synthetic review](examples/review.json) models trusted input supplied by a host. It is not a signed authorization credential. The [preflight checker](preflight.py) verifies:

1. The original manifest and its declared lifecycle, approved capability and separate permission reference.
2. Every source file, the lockfile, the adapter and every file in each installed dependency against the reviewed hashes.
3. Native package identity, entry points, exact supported dependency graph, registry provenance, integrity metadata and required versions.
4. The existing skill's exact bytes and pinned source revision.
5. Explicit review scope, validity, runtime requirements and finite execution limits.

The source provenance says `local_reviewed_snapshot` with the repository's starting revision. The new package is a local candidate with its own file hashes, not a claim that its files existed in that starting revision or a published registry release. The two registry dependencies retain their real resolved URLs and integrity strings. `npm ci` verifies registry artifact integrity during setup; preflight subsequently checks installed bytes against the reviewed snapshot. Neither mechanism identifies who approved the package.

Hashes cover raw bytes per file. A dependency tree hash covers the sorted path-to-file-hash map, serialized as UTF-8 JSON with sorted keys and compact separators. The manifest uses the same JSON normalization. `inventory(...)` computes an unapproved candidate inventory for inspection. Recomputing it after a change requires a new trusted review before execution.

The supported closure is deliberately narrow: this package, the pinned SDK and its Zod dependency. New dependencies, cycles, entry points, executable install hooks, native features or capability requirements require a reviewed mapping extension. A request in `requested_capability_packages` never substitutes for `approved_capability_refs` or `approved_permission_refs`.

Unknown source files, symlinks, special files, unexpected installed packages and unsupported lifecycle features reject. Native checking uses distinct empty npm configuration files, an isolated cache and a minimal environment. It does not inherit `NODE_OPTIONS`, credentials or a package manager configuration from the caller. Unsupported or missing prerequisites produce explicit failure instead of installing or silently replacing them.

## Execution and review boundaries

Preflight captures bytes once and checks their hashes. It copies those checked bytes into a temporary snapshot before native dependency inspection or executable imports. The worker runs from that snapshot, so a later edit to the original files cannot substitute different code for that invocation.

The [worker](worker.mjs) validates native definitions with the actual SDK and exposes only the two state operations needed by this handler: `injectMessage` and `stopSession`. The host supplies only the assignment's observations. Private manifests, review records, earlier conversation and caller environment variables are not passed to the worker. Each assignment starts another process with fresh module state.

The sample permits at most 100 finite numbers, one message and one turn. The parent additionally enforces a two-second worker deadline and a 16 KiB total output limit. It terminates the process group on failure or overrun. The parent independently recomputes the expected summary before returning an execution receipt. Native dependency inspection has its own bounded wait before execution starts.

Fresh processes and restricted adapter methods demonstrate context separation. They are not an operating-system security sandbox for arbitrary packages. Reviewed JavaScript and its dependencies still execute as host code. A real deployment needs suitable isolation, resource controls, current credential enforcement and evidence for its actual threat model.

Authorization belongs before imports and composition. Native hooks may execute when relationships are enabled, and [hook failures can be nonfatal](https://standardagentspec.org/0.2.0/specification/hooks/). This example has no native hooks; its pre-execution review gate and post-execution result check are explicit host controls. Final organizational acceptance remains separate.

## Upstream validation evidence

| Check performed | Result |
| --- | --- |
| SDK `0.46.0` definition validation | The agent and branded handler passed; four invalid agent definitions were rejected. |
| TypeScript `5.9.3` with actual SDK types | Strict JavaScript checking and the native declarations passed. |
| npm `11.21.3` installation | The lock installed SDK `0.46.0` and Zod `4.6.7` with scripts disabled. |
| npm native packaging | A three-file archive containing `index.js`, `index.d.ts` and `package.json` was produced with scripts disabled. Nothing was published. |
| Official `skills-ref` `0.1.0` | The existing, unchanged `verification-before-completion` skill passed format and naming checks. |

[check_upstream.mjs](check_upstream.mjs) repeats the native SDK checks for the already reviewed local example. It imports executable code, so use it only after reviewing that source and its installed dependencies. It is not a safe scanner for arbitrary downloaded packages.

```sh
node resources/packages/check_upstream.mjs
```

The Agent Skills check used [the official reference validator at revision `83021e2`](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref). That validator checks the [existing skill format](https://agentskills.io/specification), not permissions or executable behavior. No `SKILL.md` content or installer command changes are required for this optional package workflow.

**An npm archive omits `package-lock.json`.** The reviewed runnable snapshot must carry the separate lockfile and dependency closure. A bare archive installation does not reproduce these transitive pins. Preserve all reviewed inputs when moving the example or evaluating a replacement.

## Limits and adoption

The [tests](test_packages.py) cover source and dependency tampering, version conflicts, unsupported requirements, unapproved access, expiry, execution limits, fresh state and separate acceptance. They also verify that rejecting a package does not import its top-level code.

All identities, approvals and assignments are synthetic. These checks establish behavior in this optional adapter and configuration compatibility with the named SDK. They do not prove publisher identity, supply-chain safety, arbitrary-code isolation, actual business authorization, hosted-runtime portability or a live organizational deployment. The host must authenticate current decisions and recheck applicable authority at execution boundaries.

The default command performs review only. `--run` explicitly requests the bounded synthetic execution. Exit 0 means the requested check passed, exit 1 means a controlled package/review/execution check failed and exit 2 means input could not be read or parsed. Diagnostics omit supplied source values.

See the [migration guidance](../../MIGRATION.md#optional-versioned-capability-packages) and [package conformance scenarios](../../conventions/conformance.md#optional-versioned-capability-packages) before making a deployment claim. Ordinary COBRA adoption and the existing Agent Skills bootstrap remain independent of this reference package.
