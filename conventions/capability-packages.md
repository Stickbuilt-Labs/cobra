# Versioned capability packages v1

A capability package can change when its source, dependency tree or native requirements change, even if its advertised purpose stays the same. An agent needs a reproducible record of what it will load and which actions it may perform before using that package.

This optional convention adds provenance, compatibility and execution review to the existing [capability catalog](../capabilities/README.md). Use the package's native format and dependency tooling. Agent Skills remain directories with `SKILL.md`; executable definitions can use a supported format such as Standard Agent. No new installer, model or package manager is required for COBRA adoption.

The [reference example](../resources/packages/README.md) prepares one reviewed Standard Agent package and runs a bounded deterministic Analyst assignment. It also validates an existing Agent Skills package with the official validator. These checks have different purposes and do not make the two formats interchangeable.

## Identify the exact package

Retain the native package metadata, source and applicable lockfile as one reviewed set. Keep review evidence in authorized storage outside the executable package. An implementation claiming this mapping MUST identify the following for its supported scope:

| Review subject | Evidence to retain |
| --- | --- |
| Provenance | Canonical source, package identity, exact version or source revision and expected artifact digests |
| Dependency closure | Native lockfile and resolved direct and transitive dependencies, including their versions and integrity records |
| Compatibility | Package format version, supported SDK/runtime versions and the native tool's dependency results |
| Prerequisites | Required runtime, platform features, tools, services and actual access, with unsupported requirements visible |
| Authority | Applicable manifest or bounded assignment, approved capabilities, separate permission grants and current review scope |
| Execution bounds | Permitted inputs and effects, context boundary, finite turn or step budget, hard time limit and termination owner |

Use native version and dependency checks rather than inventing a second version-range evaluator. A lockfile identifies intended resolution; verify the installed artifacts that will actually be loaded as well. Unexpected packages, missing dependencies, incompatible requirements or a changed source invalidate the earlier preparation result. Do not silently install or upgrade dependencies to make a check pass.

Digests establish consistency with a trusted reviewed snapshot. They do not establish who authored the package, whether the reviewer had authority or whether the code is safe. Resolve those questions through the host's trusted records and applicable [governance](governance.md).

## Check authority before loading code

Read package metadata and review the source before importing an executable definition. An import, lifecycle script or composition hook may already execute code. Resolve current approval, capability scope, grants and prerequisites before that boundary. Keep requested packages, approved capabilities and actual permissions separate, as in the [manifest convention](agent-manifests.md).

Review executable scripts, hooks, dependency behavior, network requirements and effects for the supported mapping. Reject unsupported metadata and unreviewed source changes before import. Native definitions produced by executable code can only be inspected after loading the reviewed code. Validate those definitions before invoking the handler and reject unsupported features. This later check cannot undo import-time effects or establish that arbitrary source is safe. A package's own declarations, successful installation or passing schema cannot grant access. Preserve native restrictions and apply the host's controls where an action could take effect.

Prepare a verified snapshot of the reviewed source and dependencies, then load that snapshot. Do not validate one path and execute a later mutable copy. Recheck current authority and review validity after preparation and immediately before worker launch. Recheck source integrity and authority when resuming or replacing a worker. If a check fails, retain a blocker and the relevant evidence without trying an unreviewed fallback.

## Bound execution and review the result

Supply only the assignment's permitted input and context. Keep unrelated conversation history, private governance documents and credentials outside the package input. Set a finite turn or step budget and a host-enforced time limit before starting. The host must be able to stop an overrun even when a handler does not return or a package ignores its declared limit. Preserve uncertain effects for reconciliation before retrying.

A fresh process per assignment can separate conversation state. It does not by itself restrict filesystem, network or subprocess access. Choose actual isolation controls for the package's effects and trust level, then state what was verified. Never describe process separation or a timeout as a general security sandbox.

Package completion returns execution evidence for independent review. It does not accept the organizational task or goal. Apply the [execution receipt](../resources/templates/execution-receipt.md), applicable [agent acceptance checks](../resources/templates/agent-acceptance.md) and existing closure authority. Native hook callbacks can support observability or workflow behavior; they cannot replace an enforced approval or final acceptance gate.

## Standard Agent reference and Agent Skills

The example uses [Standard Agent Specification 0.2.0 packaging](https://standardagentspec.org/0.2.0/distribution/packaging/), its [handler definition](https://standardagentspec.org/0.2.0/specification/handlers/) and the exact [SDK artifact 0.46.0](https://registry.npmjs.org/@standardagents/spec/-/spec-0.46.0.tgz) for `@standardagents/spec`. The optional adapter targets Node.js 24. Its native package and lockfile pin the supported dependency graph; the [example guide](../resources/packages/README.md) records exact artifacts and validation commands.

The Analyst uses a deterministic handler, a human conversation side and one permitted session turn. It injects one result and explicitly stops the session. The host supplies a separate hard timeout. No model, provider, tool, subagent, lifecycle script or hook is needed by this example. The supported package is deliberately small; this adapter does not implement a general Standard Agent runtime.

Standard Agent [hooks](https://standardagentspec.org/0.2.0/specification/hooks/) can run during lifecycle events. Under its [packaging rules](https://standardagentspec.org/0.2.0/distribution/packaging/), `parentHooks` activate through an enabled direct-child relationship and can affect the parent. Hook failures are not a reliable authority boundary. This mapping keeps its authorization checks outside package execution and rejects hooks in the supported example.

[Agent Skills](https://agentskills.io/specification) packages continue to use their established structure and installation path. The official [skills-ref validator](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) checks naming and frontmatter constraints. It does not establish safe instructions, script behavior or permission to activate a skill. Existing bootstrap installation remains unchanged.

## Changes and adoption

Treat changes to source, lockfile, installed dependency contents, runtime requirements, effects or execution bounds as review candidates under existing governance. Preserve the previous approved source and evidence while preparing a replacement. Revalidate current authority before rollback; an older package cannot restore revoked permissions or justify replaying an uncertain action.

Start with the [synthetic example](../resources/packages/README.md) and [package checks](conformance.md#optional-versioned-capability-packages). A deployment claim additionally needs observed behavior and enforcement for its actual permissions, dependencies, isolation and recovery. See [migration](../MIGRATION.md#optional-versioned-capability-packages). The example does not activate a persistent agent or change an existing skill installation.
