# Tool execution benchmark v1

Use this optional exercise to check [tool execution](../../conventions/context.md#tool-execution-efficiency) before comparing harnesses. Run from the repository root with Python 3.10+ and its standard library.

```sh
python3 -B resources/efficiency/benchmark.py --repeats 10 > /tmp/tool-trials.json
python3 -B -m unittest discover -s resources/efficiency
```

[The fixture](fixture.json) has three synthetic records, a fixed request and an independent answer key. The runner alternates four conditions in seeded random order within each repetition. It crosses serial and parallel reads with full and compact responses. Each read waits an artificial 10 ms. Cache reuse is disabled. The output contains per-attempt measurements and medians. No model, live connector or paid account is involved. Differences demonstrate the mechanics only.

- Tool wall time spans the first dispatch through completion. Summed durations include overlap. Elapsed time also includes local processing and scoring.
- Response bytes count the individual compactly encoded UTF-8 JSON bodies before local filtering, excluding transport envelopes. Answer bytes cover the final array. Neither number measures tokens.
- All assignees must match. Name ordering is immaterial. Request order, status and explicit empty lists matter. An omitted field is unknown. A failed read requires a reported gap and counts as incomplete.

## Compare actual harnesses

1. Pin the fixture and harness revisions. Expose only the records via a temporary read-only test tool. Give the model only the prompt and available tool definitions. Keep the expected answer outside its context. Save the returned JSON array separately and score it with `python3 -B resources/efficiency/benchmark.py --score answer.json`. A nonzero exit means the result needs review.
2. Hold model, permissions, instructions, tool versions and generation settings fixed within each comparison. Test the four conditions with at least ten attempts each where practical. Randomize order, separate cold and warm trials and mark uncontrolled caching unknown. Record native batching or local filtering as separate variants. Verify actual overlap using timestamps. Mark unsupported conditions as such.
3. For each attempt record condition, run ID, elapsed and tool wall time, calls, retries, errors, response bytes, bytes passed to the model, model invocations, reported input and output tokens, cached and reasoning subsets, cost, acceptance and human corrections. Use null for missing values. Preserve failures. Keep raw prompts and private records out of shared reports.
4. Compare acceptance rate, medians and slow attempts alongside total settled cost divided by accepted results. Leave cost per result unknown for incomplete billing or zero successes. Report byte boundaries and any unmatched settings. Repeat with the same acceptance test on the second harness before attributing a difference to a particular change.

For additional failure and reuse exercises see [conformance scenarios](../../conventions/conformance.md#optional-tool-execution-checks).

## Optional team comparison

The tool benchmark measures reads only. For [worker comparisons](../../conventions/context.md#choosing-a-team-size), rotate one, two and four workers on independent and tightly coupled examples. Grade without route labels. If one worker takes 60 seconds and two take 40 seconds to reach the same target, elapsed speedup is 1.5×. Two workers each active for 40 seconds consume 80 worker-seconds. If only the solo route passes, report the team failure and leave comparable speedup unavailable.

Research background includes [Anthropic’s team trials](https://www.anthropic.com/institute/scaling-agents) and [collective failure experiments](https://www.anthropic.com/research/multi-agent-governance). Validate each harness separately.
