# Dependency security

Recommended owners are the inventory maintainer for detection, the engineering owner for repairs and an authorized reviewer for acceptance. Adopt each capability separately. A scan report grants no write authority.

## Daily coverage

Reconcile the complete authorized inventory with the previous snapshot. Include new, unavailable and archived entries explicitly. Check default revisions and supported dependency inputs recursively. Keep private source local. Record the scheduled window, start, scan completion and publication receipts separately. Alert the owner on missed windows, stale advisory data, partial inventory or failed delivery. Preserve last success without representing it as current.

Report scanned, verified no inputs, unsupported, inaccessible and failed separately. Record the tool, database revision, source revision, severity and evidence time. Never substitute an empty error response for a clean scan.

## Bounded repairs

Within separately approved scope, verify current exposure and normalize aliases by target, package and affected version. Check active work and prior resolutions. Prioritize critical production exposure and proceed to lower risk according to policy. Group compatible changes on one target. Hold breaking or uncertain upgrades for review.

Share review capacity, connector limits and write ownership across routines. Reserve before dispatch and recheck before publication. Use an isolated workspace, minimal compatible versions and trusted lockfile tooling. Run required checks and compare scans on the exact proposed revision. Block regressions, incomplete evidence and changed inputs. Keep credentials and sensitive advisory details out of public output.

Link findings to the proposed change, evidence, limitations and rollback. Reconcile ambiguous publication before retry. Leave merges to the designated human. Verify the merged revision before reporting resolution. Deployment needs separate evidence.

## Example

Two workflows request the last review slot. One receives it. The other waits without spending. A patch removes two advisories but fails tests. Withhold publication and record the failure. If a later run verifies a merged fix, retain its receipt separately from deployment status.
