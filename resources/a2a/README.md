# Try a cross-harness handoff

A Python coordinator asks a JavaScript worker to total three inventory counts. The worker asks for the approved input, writes `50` and returns a versioned reference. The coordinator checks the saved bytes and computes the expected total independently. The Primary receives the task for review. The goal still needs a decision about the inventory.

This is an offline example of the [optional A2A mapping](../../conventions/a2a.md). Run it from the repository root with Python 3.10+ and Node.js 20+ on the path. No packages, accounts, model calls or network connections are needed for the demo and tests.

```sh
python -B resources/a2a/coordinator.py
python -B resources/a2a/coordinator.py --lose-reply --trace
python -B -m unittest discover -s resources/a2a -v
```

## Read the recovery trace

The second command prints the operation bodies and deliberately drops the completion before the coordinator records it. The diagnostic trace can see that reply. On the next turn the coordinator loads only its checkpoint and authorized records.

| Operation | Observation | Saved next action |
| --- | --- | --- |
| `SendMessage` | The server assigns a task and context, then asks for `counts@2`. | Secondary verifies the requested input. Two calls remain. |
| `SendMessage` | The worker saves `total@1`. The response is lost. | Secondary reconciles the unresolved attempt. One call remains. |
| `GetTask` | The same remote task returns `COMPLETED` and the artifact. | Primary reviews the verified output. No calls remain. |

Look for `task: "Review"`, `owner: "primary"` and `goalAccepted: false` in the final record. Compare the organizational `assignment.taskId` with `remote.taskId`. The latter is generated for each independent example. Both runs use the same canonical task `t-4` in separate temporary directories. Exit 0 means the example reached Review with the goal open.

## What crosses the boundary

- The [fixture](fixture.json) contains one preapproved assignment and input. The simulated agreement permits the Secondary to send only that assignment and those counts to `counter` for a sum. The approved business output is limited to the sum. The worker has no authority to change the organizational task or accept the goal.
- The [coordinator](coordinator.py) models two separately held copies of the decision. Each participant checks its own peer, local and shared scope, grant, revision and approval. The synthetic clock begins at 100 and execution approval expires at 120. A separate read check can permit reconciliation after execution approval expires.
- The [worker](executor.mjs) independently checks the operation bodies against its own expected assignment. The first message carries the approved projection. The second carries `assignmentId` and `counts`. The worker returns `assignmentId`, `runId`, `output` and `sha256` in a JSON artifact part. The coordinator resolves `total@1` to a fixed file. It never accepts a remote path.
- The resulting record links the assignment, remote IDs, operations, evidence or blocker and named next owner. It supplies a subset of the [execution receipt](../templates/execution-receipt.md). The receiving organization still records the harness versions, limitations, review and applicable E-01 through E-06 evidence.

The [tests](test_handoff.py) exercise both implementations and inject negative cases. For instance, a correct digest over an incorrect total fails. Losing the first response leaves no remote ID, so the coordinator escalates without sending again. Losing only the completion permits one authorized read. Additional states such as rejection and cancellation are injected observations.

## Optional upstream schema check

Use the [conformance dependency](../../conformance/requirements.txt) and a local, unmodified copy of the [published v1.0.1 schema bundle](https://github.com/a2aproject/A2A/blob/6a92aad107f7536027f1ffedf625a7a8e9023702/v1.0.1/spec/a2a.json). The [checker](check_schema.py) verifies the file digest and resolves references locally.

```sh
python -B resources/a2a/check_schema.py /path/to/a2a.json
```

The six bodies cover two send requests, two send responses, one lookup and its bare task response. The generated schema is informative. Check the [tagged protocol definition](https://github.com/a2aproject/A2A/blob/v1.0.1/specification/a2a.proto) for required fields and mutually exclusive alternatives. Payload compatibility alone cannot prove behavior or authorization.

## Limits

The programs pass operation bodies through standard input and output. They implement a narrow blocking exchange and one recovery read. The files stand in for trusted records, a shared store and a single writer per role. The example removes them on exit. It tests interruption across invocations within a run only.

No live A2A binding, tenant routing, authentication, Agent Card verification, distributed storage, concurrency control, scheduler, real approval system or harness certification is exercised. Before adoption, use the [pilot checks](../../conventions/conformance.md#optional-a2a-handoffs) and record gaps. The standard [conformance kit](../../conformance/README.md) remains independent of Node.js.
