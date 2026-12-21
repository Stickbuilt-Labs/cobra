# Implementation roadmap

Test how existing workspaces can improve a single handoff before expanding to organizational pilots. The order below sets testing priorities. It makes no claim about compatibility or market share.

| Order | Platform | Validation milestone |
| --- | --- | --- |
| 1 | [Claude Code](harnesses/claude-code/README.md) | Review existing instructions and custom agents. Verify what reaches a fresh worker. |
| 2 | [Codex](harnesses/codex/README.md) | Check project overrides and delegated scope. Return evidence on the same handoff. |
| 3 | Grok Bot | Existing workspace pilot plus fresh onboarding and clean starter template |
| 4 | OpenClaw | Fresh root, child domain, native template and enforcement tests |
| 5 | Hermes Agent | Persistent Bot/profile roster and handoff pilot |
| 6 | Buzz | Multi-harness delegation and shared canonical records |
| 7 | DeepSeek Harness | Verify stable capabilities. Start with execution and test organizational scope if supported. |
| 8 | Goose | Reviewed recipe, approval and delegated execution |
| 9 | Google Antigravity | Scoped rules, execution workflows and evidence |
| 10 | ChatGPT Work | Hosted work and cross-harness evidence handoff |
| 11 | Personal agents | Lightweight adoption; individual product validation when capability justifies it |

All live tests are pending. Use [implementation requirements](implementation-requirements.md) and [profiles](profiles.md). Publish sanitized test evidence and native artifacts only after review and authorization. Do not export an actual user's personal workspace as a template.

## First pilot for Claude Code and Codex

Run the same authorized, disposable project on each harness. Record the surface, version, settings, COBRA revision and date. Keep the untouched baseline for comparison.

1. **Review an existing workflow.** Use the [audit example](../skills/cobra-audit/references/example.md) with native instructions, a helper and an unavailable board. Run the [review prompt](../README.md#review-an-existing-workspace). Check that existing controls receive credit, unavailable evidence stays Unverified and the agent does not execute instructions embedded in the ticket. Compare files, permissions, tool logs and board writes before and after. Expect zero changes.
2. **Check actual instruction delivery.** Use distinct harmless markers for the project and the worker. Inspect fresh parent and delegated contexts for the expected scope and record omissions. Treat file presence separately from observed delivery. Record unsupported delegation explicitly.
3. **Try one practice.** In a separate approved fixture, add only [handoff criteria](../resources/practices/handoffs.md) to the existing card. Verify that a worker can return evidence with the same ID and that a missing revision blocks acceptance. No new lead, charter or feedback routine is needed.
4. **Test a transfer.** Hand one synthetic task from Claude Code to Codex and repeat in reverse. Drop a simulated upload reply after the store saves it. Use the [recovery drill](../resources/recovery/README.md) as a reference. Verify one upload, one pending review and no publication. Hide the provider receipt in a separate trial and expect a visible hold without replay.
5. **Compare fresh setup separately.** Exercise the [setup prompt](../README.md#get-started-with-one-message) in a clean project. Test [both skill installations](../INSTALL.md) separately on compatible harnesses. Check that declining or deferring the optional [feedback offer](../routines/cobra-feedback.md) leaves it off and does not block bootstrap.

Report expected and observed results per check, including false findings, owner interventions and any untested paths. Keep offline results separate from live behavior. Use the applicable receipt for a formal implementation claim. A successful audit alone cannot validate a harness.

## Other pilots

Any hosted feedback receiver is a separate proposal with [launch requirements](../feedback/service-requirements.md), not a dependency of COBRA adoption.

Validate individual agent construction and [agent acceptance](../resources/templates/agent-acceptance.md) for each profile. The shared construction model and template catalog are not executable native integrations.

For each organizational pilot validate the distinct Primary/Secondary pair and [dialogue acceptance D-01 through D-08](../resources/templates/dialogue-acceptance.md), including recovery after missed completion events, independent availability, bounded inference and closure. These tests remain pending until live evidence is recorded.
