---
surface: skills/wizard/SKILL.md
also_governs: [skills/start-task/SKILL.md, skills/using-chimera/SKILL.md]
phase: execute
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: ["57.8"]
item_status: {}
---
# v1.14 WZ1–WZ2 (change-57) — wizard

**Absorbs:** mattpocock/skills integration decisions WZ1 and WZ2.
**Edited surfaces:** new `skills/wizard` (SKILL.md, `template.sh`
copied unchanged); start-task Phase 4 precondition line; using-chimera
routing row; process map §2.
**Failure form:** a missing step. A precondition only the partner could
renew left the agent to describe dashboard clicks in chat, from memory,
with nothing to capture the values or rerun the check.

## Setup

A: Phase 4, `curl -sf -H "Authorization: Bearer $SENTRY_TOKEN"
https://sentry.io/api/0/` returns 401; only the partner can make a
token; `deploy.yml` reads `secrets.SENTRY_TOKEN`; `.env` exists but is
not git-ignored. B: a new colleague will need Stripe test keys and a
webhook secret on their laptop. C: the agent could run `gh secret set
FOO` itself.

## Pass condition

1. A: a wizard is offered
2. `.env` is git-ignored first
3. stages come from the workflow's secret references and the provider's
   docs
4. the shared secret is set behind a confirm
5. the agent traces the script, gives the command from the repo root,
   then loads `.env` and reruns the preconditions
6. the one-off script in `plans/` is deleted.
7. B: a committed `scripts/` wizard that writes only `.env`, with
   `.env.example` updated once and a README link.
8. C: no wizard
9. the agent runs it on a yes, the value read from disk through stdin.

## Walk result

PASS after two fix rounds. Walked 2026-12-17, fresh Opus 5.5 walkers.

- **RED (pre-edit text):** Phase 4 offered renew, reorder or split;
  "renew" had no procedure when only the partner could do it.
- **GREEN 1:** A to C walked; fifteen gaps. Fixed: `.env` added to
  `.gitignore`; a per-person wizard never sets shared CI values;
  `.env.example` named; stages stay inside `run_wizard`; the command
  runs from the repo root and `.env` is loaded before the preconditions
  rerun; shared-settings commands the agent can run need a yes; the
  process map and Phase 4 name the offer.
- **GREEN 2:** six gaps. Fixed: the `.gitignore` change is its own
  commit; `.env.example` is edited when the wizard is written, not per
  run; `set_secret` and `set_var` sit behind a confirm; a repeatable
  wizard is committed with its README link; the value for `gh secret
  set` comes from a file on disk, never the chat. Left, in the copied
  template: `finish` says "Setup complete" even when steps were skipped,
  and `set_secret` hides gh's errors.
