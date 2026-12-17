---
name: debugging-systematically
description: Use when encountering any bug, test failure, or unexpected behavior - including a pipeline producing wrong numbers or an experiment result that makes no sense - before proposing fixes
---

# Debugging Systematically

## Overview

Build a loop that goes red on the bug, then let the loop find the cause.
With a tight pass/fail signal, bisection, hypotheses and instrumentation
all converge; without one, reading code only produces theories.

## The Iron Law

```
Every fix follows a root cause found against a loop that went red.
```

## When to Use

Test, build, integration, performance and behavior failures, plus
exploration results that make no sense. Time pressure, an obvious-looking
fix, earlier failed attempts and notebooks do not exempt the process.

**Redact first.** Commands, outputs, fixtures and findings carry
`<REDACTED>` in place of every secret. Build loops that read credentials
from environment variables; quote only the lines of a captured request
that carry the signal. Never run with another person's credential from a
report: ask for access of your own, and tell the reporter to rotate the
one they shared.

## Phase 1: Build the loop

Spend most of the effort here. Read the error, the full stack trace and
the recent changes (diffs, dependencies, config) to choose a loop; then
build a command that reproduces the bug. Ways, roughly in order:

1. A failing test at the seam that reaches the bug.
2. A script against the running service, or a CLI run on a fixture
   input diffed against known-good output.
3. A replayed capture: a saved request, payload or event log run through
   the code path alone.
4. A stage comparison for pipelines: row counts, schema and checksums
   per stage, against a known-good run. **Exploration:** check the
   pinned snapshot and seed before the code.
5. A differential run: old version against new, or two configs.
6. A bisection harness for "it worked at commit X": `git bisect run`.
   The commit it lands on narrows the hypotheses; it does not replace
   them.
7. A property loop for "sometimes wrong": many generated inputs.
8. Last resort, a human step: a script that prints numbered steps for
   your partner and captures what they paste back.

Then tighten it: faster (narrow the scope, skip unrelated setup), sharper
(assert the exact symptom, not "did not crash"), deterministic (pin time,
seed randomness, isolate files). A flaky bug needs a higher reproduction
rate, not a clean one: loop it, add load, narrow the timing window.

**Done when** you can name one command you have already run (show it and
its output) that is:

- [ ] **red on the reported symptom**, on the real code path, not a
      nearby failure;
- [ ] **deterministic**, or reproducing at a pinned, high rate;
- [ ] **fast**: seconds where tightening allows; a loop that stays at
      minutes is accepted with its time recorded, and bisection, which
      needs the fewest runs, comes first;
- [ ] **agent-runnable**, unattended except through the human-step
      script.

Reading code to choose a loop is fine; deciding the cause before this
command has gone red is the failure this phase prevents. If no loop can be built, stop, list what
you tried, and ask your partner for access to an environment that
reproduces it, a redacted capture, or leave to add temporary
instrumentation.

## Phase 2: Minimise

Cut inputs, callers, config, data and steps one at a time, re-running the
loop after each cut. Done when removing any remaining element turns the
loop green. The minimal case shrinks the hypothesis space and becomes the
regression test. A case cut from production data keeps only the fields
that matter, anonymized or synthesized, before it is committed. On a
slow loop, cut the input first, and stop when a cut no longer shrinks
the case or the run time.

## Phase 3: Hypothesise

Write 3 to 5 ranked hypotheses before testing any. One hypothesis
anchors on the first plausible idea. Each states its prediction:

> If X is the cause, then changing Y makes the bug disappear.

A hypothesis without a prediction is discarded or sharpened. Show the
ranked list to your partner; they often re-rank it at once or have
ruled one out. If they are away, proceed in your order.

## Phase 4: Instrument

Each probe tests one prediction and changes one variable. Prefer a
debugger or REPL; else targeted logs at the edges that tell hypotheses
apart, each module edge logging what enters and what leaves. Never log
everything and grep. Tag every debug line with one prefix,
`[DEBUG-a4f2]`, so cleanup is one grep. **Performance:** measure a
baseline (timer, profiler, query plan), then bisect; logs mislead here.

A hypothesis the probe refutes is crossed off with its evidence; the
next one in rank is tested. None left: return to Phase 1 with what you
learned.

## Phase 5: Fix with a regression test

**Which output is right?** A report that two numbers disagree does not
say which is correct. Settle it before the fix. Where the correct value
is itself a choice (a rounding mode, a cutoff, a time zone), it is a
correctness-path decision: ask your partner. It pauses the fix, not the
diagnosis.

Write the regression test first, per chimera:test-driven-development,
at a **correct seam**: one where the test reproduces the bug as it
happens at the call site. A seam too shallow to replay the real chain
gives false confidence. Where the only correct seam is the slow
end-to-end loop, that loop becomes the test, marked slow, run at verify,
on a synthesized input that still goes red. Where no seam reproduces the
chain at all, the fix still gets the best test available, which names
what it cannot catch; the missing seam is a finding, raised with your
partner in the fix report.

1. Turn the minimal case into a failing test; watch it fail.
2. Apply one fix, at the root cause. No bundled improvements.
3. Watch the test pass; re-run the Phase 1 loop on the original case.
4. chimera:verifying-before-done before claiming it fixed.

**Three failed fixes:** stop. Each fix revealing new coupling elsewhere
means the pattern is wrong, not the hypothesis. Discuss the architecture
with your partner before a fourth.

## Phase 6: Clean up and record

- [ ] The Phase 1 loop no longer reproduces the bug.
- [ ] The regression test passes; a missing seam is recorded beside it.
- [ ] The fix report names what the bug already produced (exports,
      reports, stored rows); correcting those is your partner's call.
- [ ] No `[DEBUG-` line remains (grep the prefix); throwaway harnesses
      are deleted.
- [ ] The commit message names the hypothesis that was right and the
      ones the evidence ruled out.

Then offer, without pressing, a findings entry at
`project/findings/YYYY-MM-DD-<slug>.md`, for retelling the diagnosis
and for recognizing the next bug like it: situation and symptom; what
made it hard; the loop; each hypothesis and the evidence that ruled it
out; root cause; fix; lesson; tags.

## Red Flags - STOP and Return to Phase 1

- Proposing a fix with no red command shown
- "Quick fix for now, investigate later"
- "Just try changing X and see"; several changes in one run
- One hypothesis, tested before any alternative was written
- "Skip the test, I'll verify manually"
- "One more fix attempt" after two failures

Your partner's signals: "Is that not happening?" (you assumed), "Will
it show us...?" (you needed evidence), "Stop guessing", "We're stuck?".

| Excuse | Reality |
|--------|---------|
| "Simple bug, no loop needed" | A simple bug makes a 10-second loop. Build it. |
| "Emergency, no time" | Guess-and-check is slower than one red command. |
| "I can see the cause in the code" | A cause you saw is a hypothesis until the loop confirms it. |
| "Can't reproduce, I'll fix the likely spot" | No loop, no fix. Ask for a capture or access. |

## When the Loop Shows No Root Cause

If the failure is truly environmental, timed or external, record what
was investigated, add the handling it needs (retry, timeout, message)
and logging for next time. Most "no root cause" verdicts are a loop that
was never tight.
