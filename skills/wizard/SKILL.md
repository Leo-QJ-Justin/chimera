---
name: wizard
description: Use when a step needs your human partner's hands - a dashboard click, a token to generate, a CI secret, a one-off migration - and you cannot do it yourself
---

# Wizard

## Overview

A **wizard** is a bash script that walks your human partner through a
manual procedure one stage at a time. It opens each URL, says what to
click and copy, captures the values, writes them where they belong
(`.env`, GitHub secrets and variables), and confirms before anything
irreversible. [template.sh](template.sh) carries the whole user
experience: progress, confirmation gates, URL opening on every platform,
hidden secret entry, idempotent `.env` writes and a closing summary. You
scope the procedure and write its stages; never edit the library above
the `STAGES` marker.

Write one only for steps you cannot do yourself. A command you can run,
you run, on your partner's yes where it changes shared settings (`gh
secret set` reads the value from a file already on disk through stdin,
never from the command line or the chat).

## Where it fits

wizard (get access) → `## Preconditions` (prove it live) → process
notebook (observe how it behaves). When a precondition fails and only
your partner can fix it (an expired token, a missing dashboard setting),
offer a wizard before renewing, reordering or splitting.

| Use | Path | Lifetime |
|---|---|---|
| One-off: this setup, this migration | `plans/wizard-<slug>.sh` (git-ignored) | deleted after the run |
| Repeatable: a colleague will need it | `scripts/setup-<thing>.sh` | committed, linked from the README |

## 1. Scope the procedure

Read the repository before asking: `.env`, `.env.example`, the README,
compose files, framework config, and `.github/workflows/*`, where every
`secrets.*` or `vars.*` reference is a value the wizard must produce. For
a migration, read the current state, the target state and the
irreversible actions between them. Where `.env` is not git-ignored, add
it to `.gitignore` as its own commit on the current branch and tell
your partner, before any
stage writes to it.

A repeatable wizard is run by each person for their own machine: it
writes `.env`, you add its key names to `.env.example` when you write
it, and it calls
`set_secret` or `set_var` only when its job is to configure CI, since
each run overwrites the shared value.

Show your partner the stages in order and the values each produces;
they may add, drop or reorder.

**Done when** every stage is named in order, and for each value you
know where your partner gets it, where it is written (`.env`, a secret,
both, or nowhere) and whether it is secret.

## 2. Map each stage

Write the exact path for each stage: the URL, what to do there, where
the value appears, which variable it fills ("Dashboard → Developers →
API keys → Reveal test key → copy"). Where you do not know the current
screen or command, say so and check the provider's docs or ask; never
invent a step.

**Done when** a stranger could follow every stage.

## 3. Write the wizard

Copy `template.sh` to the path from the table and replace the example
stage with one `stage` per step, in dependency order. Use the helpers:
`stage`, `say` and `step`, `open_url`, `ask` and `ask_secret`,
`write_env`, `set_secret` and `set_var`, `pause` and `confirm`. Set
`TOTAL_STAGES` to the number of stages. Every stage stays inside
`run_wizard`, so bash reads the whole file before the first prompt.

Open the URL before asking for its value. Use `ask_secret` for anything
secret, `write_env` for every value that persists, `set_secret` only
for values CI reads, and `confirm` before every irreversible action and before each
`set_secret` or `set_var`, which overwrite a value others share.
Keep each stage to one task, since each clears the screen.

## 4. Check and hand over

- `bash -n <script>`, and `shellcheck` where installed; `chmod +x`.
- Never run it yourself: it opens a browser and waits for your partner.
  Trace it instead: every value from step 1 is captured and lands where
  step 1 said, and every `set_secret` name matches a `secrets.*`
  reference in CI.
- Give your partner the command, run from the repository root, where
  `.env` lives: `bash plans/wizard-<slug>.sh`. After the run, load the
  new values the way the project does (its env loader, or `set -a;
  . ./.env; set +a`) and rerun the plan's `## Preconditions`; a one-off
  wizard is then deleted. A repeatable one is committed with its
  README link instead.
