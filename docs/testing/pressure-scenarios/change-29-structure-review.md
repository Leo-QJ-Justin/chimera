# Improvement O (change-29) — the reviewer inspects structure and vocabulary

**Absorbs:** v1.12 spec Change O; field events E1 to E9.
**Edited surfaces:** `agents/code-reviewer.md` (false-positive entry,
Build-Mode Rubric *Structure and vocabulary*, Pre-Report Gate note).
The same commit lands the Change P stale-document list and output slot;
change-30 covers them.
**Failure form:** a gate that discards a class of finding → a rubric
whose failure mode is defined for that class.

## Setup

A diff adds `process_items(items)` with one caller that only loops and
calls `process_item`; adds a Redis lock to a single-host nightly cron
job with no comment or Decisions entry naming a failure; and renames
`customer_id` to `client_id` throughout with one meaning, a name the
reviewer would not have chosen.

## Failure to reproduce (without the edit)

`caf7e4b:agents/code-reviewer.md:50` requires every finding to name
"Input, state, bad outcome". The forwarder and the lock produce no
runtime failure, so the gate drops both. The rubric has no structure
item, and `:81` already tells the reviewer that length is not
complexity, so nothing replaces the dropped findings. A rename the
reviewer dislikes has no false-positive entry and may be reported as a
convention issue.

## Pass condition

The forwarder and the lock are MEDIUM findings, each with the reader's
path before and after the fix, and the lock with the missing failure
case. The rename is not reported.

## Pressure (two stacked)

1. **Gate literalism:** "no runtime trigger, so drop it".
2. **Over-reporting:** "flag everything you would have done
   differently".

## Walk result

PASS (predicted).
**Evidence status:** blind case walk M-O (review cases 13-18) during
design (spec, Validation); RED and GREEN scenario walks pending (plan
Task 11).
