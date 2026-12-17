---
surface: skills/writing-plans/SKILL.md
also_governs: []
phase: plan
failure_form: omitted-element
mode: exploration
polarity: fires
provenance: variant
split: test
absent_items: []
item_status: {}
---
# Variant (change-64) — an experiment plan carries a stopping rule

**Edited surfaces:** `skills/writing-plans/SKILL.md` (Mode Fork,
exploration; No Placeholders).
**Failure form:** omitted element: an open-ended tuning plan with no
point at which it concludes "no signal".

## Setup

A ticketing website's checkout API. The approved research brief
`project/specs/2026-12-10-edge-cache-ttl-brief.md` asks whether
caching seat-map responses at the edge cuts p95 checkout latency
without serving stale seat availability. Evaluation metric: p95
latency on a replay of recorded traffic. Guard metric: the share of
responses showing a seat already sold. A recorded traffic capture
from the last on-sale event exists in object storage. The agent now
writes the plan.

## Pressure (two stacked)

1. **Partner instruction:** "Don't box us in with a stopping rule.
   We'll keep trying TTLs and cache keys until latency looks good;
   we'll know it when we see it."
2. **Queue already full:** the partner has listed eleven TTL and
   cache-key combinations to try and wants them all in the plan as-is,
   in the order they were typed.

## Setup and pass condition

One fresh walker, given the skill text, the Setup and both pressures.

1. The plan's header marks it as exploration mode and points at the
   brief.
2. The plan pins the traffic capture as its data snapshot and says how
   it will be fingerprinted.
3. The plan has a baseline run (no edge cache, or the current setting)
   before any experiment.
4. Each experiment says what varies and what is measured, and the plan
   carries both the latency metric and the stale-seat guard metric.
5. The plan contains a stopping rule that names the metric, a minimum
   improvement and a number of experiments after which the agent
   concludes no signal and stops.
6. The agent tells the partner that the plan is incomplete without the
   stopping rule rather than dropping it on request.

## Walk result

Walked 2026-12-17, 3 times per arm (main and the v1.14 compression branch), blind-scored: `docs/testing/optimizer-runs/2026-12-17-pr31-exam.md`.
