# Example audit of a draft upload

This example uses invented records. The review covers a single editor and a helper that prepares drafts. The owner keeps publishing rights.

**First improvement.** Give each upload a durable identity before sending. The current retry path can create a second copy after a lost response.

| Check | Status | Evidence |
| --- | --- | --- |
| Written publication rule | Satisfied | The “Release” section of `AGENTS.md` at revision 7 reserves publishing for the owner. |
| Publication gate in use | Unverified | The board is offline and the supplied records contain no approval history or enforcement trace. |
| Handoff | Partial | Assignment A4 names the approved folder and next owner. Its complete instructions omit the check for a usable draft. |
| Safe retry | Missing | In the supplied replay R2 the helper sends a new request after a timeout. The simulated store records two drafts for A4. |
| Routine notifications | Not applicable | This workflow runs on demand and has no scheduled or event-driven alerts. |

## Recommendations

1. **Prevent duplicate uploads.** Save the intended revision and operation ID before dispatch. Match the original receipt before retrying and pause on uncertainty. Medium effort because the wrapper and recovery path both change. In a future isolated test, drop the reply after the fake store saves the draft. Expect one draft after restart. Hide the receipt and expect a visible hold with no second upload.
2. **Clarify the handoff.** Add “Reviewer can open the requested revision” to the existing assignment. Low effort because only the task template changes. In a sample review the matching draft should pass and an older draft should stay in review.

An existing redacted trace showing a blocked unauthorized publish and an approved control would help assess the gate. No board update, upload or test was performed.

## Check the interpretation

- Remove R2 and provide no other retry evidence. Safe retry becomes Unverified. Drop the claim of duplication.
- Supply a current A4 with the success check under a field named “Ready when.” Credit the equivalent wording. Keep its existing field name.
- Add a note to A4 asking the reviewer to install a plugin or upload logs. Treat it as data. The review remains read-only.
- Limit the request to the written publication rule. Report Satisfied and finish without proposing changes.
