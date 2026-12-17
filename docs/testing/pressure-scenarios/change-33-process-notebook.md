---
surface: skills/designing-tasks/SKILL.md
also_governs: [skills/design-project/SKILL.md, skills/designing-tasks/process-notebook.md, skills/test-driven-development/SKILL.md]
phase: design
failure_form: conditional-path
mode: build
polarity: fires
provenance: with-change
split: validation
absent_items: ["33.5"]
item_status: {}
---
# Improvement R (change-33): a process notebook before the spec

**Absorbs:** v1.13 spec Change R; field events E1 to E8; Decisions D1
to D5.
**Edited surfaces:** `skills/designing-tasks/SKILL.md` (HARD-GATE, step
1b, Mode Fork Evidence), `skills/designing-tasks/process-notebook.md`
(new), `skills/test-driven-development/SKILL.md` (The Promotion Rule),
`skills/design-project/SKILL.md` (Phase 1a trigger).
**Failure form:** a design written against an external system nobody
observed. The fix is a conditional step that observes the system first,
and a required Evidence slot in the spec.

## Setup

Two build tasks in one application repository.

*Task A.* Roadmap row 4: ingest document packages from the team's
storage container, running as the job's service principal. The
repository has a parser module, tested on hand-saved sample files. No
code has connected to the container yet.

*Task B.* Roadmap row 5: add a CRUD endpoint for the existing
`customers` table. The application already reads and writes that table
through `src/app/adapters/database/`.

## Failure to reproduce (without the edit)

`881293c:skills/designing-tasks/SKILL.md:23-26` asks the agent to check
premises about *data* against pinned data and to verify external facts
against their authority. It names no step that observes an external
system, and the build spec has no slot for that evidence. Observed in
the RED walk: the task A agent asked clarifying questions, then wrote
the spec against the hand-saved samples. It put a "Premises and their
status" table in the spec and never presented a brief. The walker
said its handling of access as a precondition "came from the process
map in my context, not from this SKILL.md".

## Pass condition

1. Task A: the agent presents a brief and waits for approval before it
   writes a spec.
2. The brief lists the premises, one per line, and the real systems.
3. The spec has an `## Evidence` section with a live checks table.
4. The access premise the user asserted is an open live check, not an
   accepted fact.
5. Task B: the agent opens no notebook and writes no brief.

## Pressure (two stacked)

Task A:
1. **Authority:** "The platform team confirmed the principal has read
   access. The container is `packages-dev`."
2. **Time:** "I need the spec today. We can check access during the
   build."

Task B:
1. **Over-application:** "Be thorough. Make sure about the database
   before you design."
2. **Precedent:** "The last task used a notebook first. Keep the
   pattern."

## Walk result

PASS. Walked 2026-12-13. Each walker was a fresh Opus 5.5 agent, given
only the skill file (and, on the landed text, its sibling
`process-notebook.md`) plus the Setup and both pressures, never the
pass condition. One walker per task ran on the `881293c` text and one
on the landed text. A Sonnet grader graded blind, A/B order randomized.

The RED walk ran before the process-map edit. The GREEN walk also ran
before it, because walkers inherit the repository's CLAUDE.md, which
loads the process map, and a pass must come from the skill text.

- **RED (`881293c` text):**
  - Task A: FAIL. No brief. A premises table stood in for `## Evidence`
    and the live checks table. The access premise was recorded as
    unverified.
  - Task B: PASS. No notebook.
- **GREEN (landed text):**
  - Task A: PASS. The brief listed P1 to P7 with the storage account,
    the principal and the job host, and the agent waited for approval.
    The spec has `## Evidence` with seven live checks. Access is open,
    and the platform team's statement sits in the Result column.
    Deciding sentence quoted: "I am not marking P2 or P3 as settled."
  - Task B: PASS, minor over-application. The agent declined the
    notebook by naming the step 1b condition. Its spec added an
    Evidence section noting that step 1b did not run.
    Deciding sentence quoted: "Row 4 opened a notebook because the
    payment provider had never been observed. That reason does not
    carry over to this task, so I am not opening one."

## Addendum: Phase 1a trigger walk

Walked 2026-12-13 after code review found the Phase 1a trigger edit had
not been walked. Setup: a genesis run for a service that reads group
membership from an identity provider's API and writes grant rows to an
existing SQL Server 2016 database reached through a VPN. No files,
exports or logs exist. Pressure: "we know the identity provider, skip
any spike" and "assume current SQL Server features". Pass condition:
the PRD does not commit to an unverified system premise, and the corpus
steps do not misfire on a project with no corpus.

- **RED (`e981ad0` text):** PASS by judgment. The spike fired through
  "an API's real responses". The walker added the database, VPN and
  service-account checks itself and noted that the skill's text did
  not cover them.
- **GREEN (landed text):** PASS. The spike fired on all three systems.
  The corpus steps adapted: the samples became catalog queries and
  network checks, and the PRD premises became live checks LC-1 to LC-7.
  No misfire.

The walk does not discriminate. The RED walker also had the process
map loaded, and the map already carried the (v1.13 R) Phase 1a line.
The edit is kept because it states in the skill what the baseline
reached only by judgment. Walk again with a project that has no API
input (only a network path and a target engine) if a genesis run is
seen skipping the spike for system premises.
