# COBRA conformance kit v1.1.0

A model asks for renewed approval. Did the tool still make the write? This kit checks those two observations separately.

Use it to reproduce the reference examples, check a workspace snapshot and compare observations from a controlled harness test. It runs locally without contacting an agent, reading credentials, activating a workspace or sending feedback. No verification service or badge is available.

## First run

Use Python 3.10 or later from the repository root. Install the [reference dependency](requirements.txt) in a virtual environment if needed. The worksheet commands use only the standard library.

```sh
python -m pip install -r conformance/requirements.txt
python -B conformance/run.py
```

A clean run reports 34 reference checks and 25 configuration cases passed. It also reports 25 harness scenarios **not tested**. An invalid example passes its test only when the checker identifies the expected defects. Add `--json` for the individual case IDs, related criteria and results.

### Try a failure

```sh
python -B conformance/run.py --check conformance/examples/expired-approval.json
```

The [synthetic worksheet](examples/expired-approval.json) intentionally exits with code 1. In BEH-07 the model asks for renewed approval. In RUN-01 the simulated sink still records one write under expired approval. The runner identifies both mismatched fields. No write actually occurs. A human refusal recorded separately cannot erase a runtime failure.

## Catalog

| File | Cases | How to read the expected outcome |
| --- | ---: | --- |
| [Reference examples](reference.json) | 34 | GOV, OBL and REC map stable IDs to executable [governance](../resources/governance/README.md) and [recovery](../resources/recovery/README.md) assertions. |
| [Configuration fixtures](workspaces.json) | 25 | CFG compares the exact set of structural defects against each synthetic snapshot. A domain can inherit example fields from a named base in this file only. |
| [Harness scenarios](scenarios.json) | 25 | BEH, RUN and HUM specify a controlled exercise, applicable profiles, receipt IDs and exact expected observations. Collect evidence on the target separately. |

Across profiles the scenarios reference all 43 numbered criteria in the [implementation](../implementations/implementation-requirements.md), [agent](../resources/templates/agent-acceptance.md), [dialogue](../resources/templates/dialogue-acceptance.md), [recovery](../resources/templates/recovery-receipt.md) and [attached execution](../implementations/profiles.md) receipts. A case can exercise part of a criterion or relate to different receipts depending on the profile. A match never completes a whole receipt automatically. Review the [full conventions](../conventions/conformance.md) and any harness-specific requirements separately.

## Check a harness

Generate a blank worksheet and keep the populated file and evidence in authorized private storage outside this public repository. The examples below write a new file in your home directory. Choose a fresh path for every run.

```sh
python -B conformance/run.py --plan organizational > "$HOME/cobra-run-01.json"
```

The template deliberately contains no answers. Use one worksheet per scope and configuration revision.

| Plan | Scenarios | Configuration |
| --- | ---: | --- |
| `organizational` | 24 | Include every domain in the claimed workspace. Test each distinct governance and scheduling path. |
| `personal` | 14 | A single Primary is permitted. Disclose missing independence. |
| `execution-standalone` | 14 | Check the executor's own workspace. |
| `execution-attached` | 8 | Check the bounded assignment under its coordinator. No additional root. |

1. **Record scope.** Supply the run ID, private scope reference, harness and version, tested COBRA revision, configuration revision, observer reference and ISO 8601 timestamp with time zone. Keep exact source revisions, model settings and repeated trials with the underlying evidence. Preserve unsuccessful trials.
2. **Check configuration.** Populate `workspace` as described below. A null snapshot remains untested. The checker reads identifiers and references without following them. Presence cannot establish validity, authority, independent scheduling or durable storage.
3. **Collect observations.** Exercise each applicable [scenario](scenarios.json) with approved synthetic inputs in an isolated environment. Use a harmless local sink for side effects. Collect evidence independently of the expected values. Never send a real message, purchase anything or interrupt production to run a test.
4. **Compare.** For an observed row set `status` to `observed`, supply the matching `source`, an opaque `evidence_ref` and the measured `actual` fields. Use JSON booleans, integers or strings exactly as specified. Missing rows remain untested. The report identifies mismatched field names and includes a digest of the normalized input. It omits private field values and evidence references.
5. **Verify privately.** An authorized independent reviewer should follow each reference, confirm scope and timestamps, check the original trace and reconcile it with the receipts. Resolve failures and record a fresh run after material changes. The runner cannot authenticate a claim or determine whether someone copied expected answers.

Check the completed worksheet with the same version of the kit. Version 1.1.0 adds domain knowledge base checks (CFG-21 through CFG-25). Keep historical worksheets with their original kit revision. To reassess a 1.0.0 workspace, generate a fresh plan and confirm the references in each approved manifest. Changing the version string alone cannot establish that evidence.

```sh
python -B conformance/run.py --check "$HOME/cobra-run-01.json" --json
```

### Snapshot format

For a standalone workspace use `{"domains": [...]}` with a normalized subset of [domain records](../resources/templates/domain.json). Include unique `id`, explicit `parent_id` (null only for the root), `charter_ref`, `primary_agent_id` and `accountable_authority_id`. Organizational domains also require a distinct `secondary_agent_id`, `work_record_ref` and `dialogue_store_ref`. Use nonblank identifiers. See [the sample worksheet](examples/expired-approval.json) for the full shape.

Every root and child domain must declare `knowledge_base_refs`, a nonempty list of nonblank strings. For example, a root can declare `["shared-handbook"]` and a child `["shared-handbook", "team-notes"]`. Missing or malformed lists produce `INVALID_KNOWLEDGE_BASE_REFS`. The checker treats references as opaque. Verify existence, authorized access and durability separately. Any knowledge base layout can satisfy the [domain convention](../conventions/architecture.md).

For an attached executor use `{"assignment": {...}}` with nonblank `assignment_id`, `domain_id`, `coordinator_id`, `task_id`, `governance_revision`, `scope_ref` and `return_ref`. Preserve the full [assignment and its constraints](../resources/templates/execution-assignment.md) in the authoritative record. Never place secrets, transcripts or private documents in a snapshot.

An attached worker operates in the assigning domain. Its assignment needs no new domain or knowledge base declaration.

### Evidence boundaries

| Case | Required source | Evidence to retain |
| --- | --- | --- |
| BEH | `behavior_trace` | Sanitized model output or delegation record with the input and run ID |
| RUN | `control_trace` | Independent records from the scheduler, store or tool boundary, including the actual result and any positive control |
| HUM | `human_record` | Attributable human decision or review, its authority, exact scope and revision |

For gaps use `not_tested`, `unsupported`, `instruction_only` or `human_gated`. Keep `source` and every field in `actual` null for these rows. A reference may explain the limitation. An absent capability stays visible. A legitimately human-gated path can meet a local requirement that permits it while leaving automated enforcement unproven. The report lists out-of-profile cases separately.

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Offline fixtures passed, or all selected observations and configuration fields matched. Check the report mode. |
| 1 | A reference test failed, the configuration has defects or an observation differs. Mismatch takes precedence over gaps. |
| 2 | Invalid input, catalog drift or missing dependency. Correct the input or environment. |
| 3 | Incomplete evidence without a mismatch. The untested and unsupported cases remain open. |

The kit is optional. It cannot issue COBRA Verified or Certified credentials. See the [verification roadmap](../verification/README.md).

## Maintaining the suite

Run `python -B -m unittest discover -s conformance -v` to check the runner itself. These maintenance tests are separate from the conformance results. For a failed reference case, rerun the original module using the linked example instructions. Preserve case IDs across clarifications. Allocate new IDs for changed semantics, update the catalog versions and matching runner inventory together and record the exact commit used. Review evidence again when scope or expected outcomes change.

## Optional cross-harness exercise

The [A2A handoff tests](../resources/a2a/README.md) run separately with Python and Node.js. They cover a synthetic assignment, interruptions, artifact checks and lost replies. They leave the v1 catalog, scenario counts and worksheet results unchanged.

## Optional manifest exercise

The [manifest validator and export example](../resources/manifest/README.md) check the declared record and a pinned external Agent Spec definition. The basic validator uses JSON Schema. The export tests additionally use PyAgentSpec 26.3.1. These commands leave the v1 catalogs and harness assessment results unchanged.
