# Dependency security

Recommended owners are the inventory maintainer for detection, the engineering owner for repairs and an authorized reviewer for acceptance. Adopt each capability separately. A scan report grants no write authority.

## Daily coverage

Reconcile the complete authorized inventory with the previous snapshot. Include new, unavailable and archived entries explicitly. Check default revisions and supported dependency inputs recursively. Keep private source local. Record the scheduled window, start, scan completion and publication receipts separately. Alert the owner on missed windows, stale advisory data, partial inventory or failed delivery. Preserve last success without representing it as current.

Report scanned, verified no inputs, unsupported, inaccessible and failed separately. Record the tool, database revision, source revision, severity and evidence time. Never substitute an empty error response for a clean scan.

## Bounded repairs

Within separately approved scope, verify current exposure and normalize aliases by target, package and affected version. Check active work and prior resolutions. Prioritize critical production exposure and proceed to lower risk according to policy. Group compatible changes on one target. Hold breaking or uncertain upgrades for review.

Share review capacity, connector limits and write ownership across routines. Reserve before dispatch and recheck before publication. Use an isolated workspace, minimal compatible versions and trusted lockfile tooling. Run required checks and compare scans on the exact proposed revision. Block regressions, incomplete evidence and changed inputs. Keep credentials and sensitive advisory details out of public output.

Link findings to the proposed change, evidence, limitations and rollback. Reconcile ambiguous publication before retry. Leave merges to the designated human. Verify the merged revision before reporting resolution. Deployment needs separate evidence.

## Resource-limited verification

An environment failure is not a passing check. Record the pinned source revision, toolchain, failing command, observed error and resource or access constraint. Do not retry an unchanged blocker or remove another worker's files to obtain capacity.

When authorized, an approved repository-native continuous integration runner may perform the missing checks. It must use the same pinned baseline and candidate inputs, expected checks and equivalent conditions, isolated execution, minimum read-only repository access, no persisted credentials or injected secrets, and synthetic fixtures. Prevent access to live systems and unapproved external data destinations. Review triggers before use; a verification branch or workflow must not deploy, grant privileges or bypass existing gates. Do not execute untrusted changes in a privileged base-branch context. Use frozen, script-disabled dependency installation where required by the repair policy. Keep source and evidence within authorized boundaries.

Record the exact revisions, workflow and job receipts, actual outcomes and remaining limitations. A hosted build does not replace an offline dependency scan or authorize publication by itself. Compare complete baseline and candidate dependency inputs against the same trusted advisory snapshot; require a clean candidate install, verified target removal and no new critical or high findings. Distinguish matching baseline failures, environmental limitations, regressions and unverified checks. Block suspected regressions and incomplete security evidence. When policy permits draft publication after passing security checks, disclose unrelated pre-existing or environmental failures and require independent review before readiness.

Use the shared reservation and review-capacity control before starting or publishing hosted work. If no approved verification path exists, report the blocker or propose a separately reviewed CI-enablement change. Do not create a speculative repair PR solely to obtain evidence required before publication. Maintain the existing attempt budget, review gates and human merge authority.

## Example

Two workflows request the last review slot. One receives it. The other waits without spending. A patch removes two advisories but fails tests. Withhold publication and record the failure. If a later run verifies a merged fix, retain its receipt separately from deployment status.

A locked install exhausts the local runner's disk. An approved CI job tests the exact baseline and candidate in separate disposable jobs with identical toolchains; each installs successfully and returns check receipts. The repair owner still compares both lockfiles with the same local advisory dataset and confirms that the target is removed without a new high or critical finding. If the baseline cannot install, the owner cannot claim parity. If the job would deploy or its evidence is unavailable, the owner defers.
