# Designing Tasks — exploration mode

> Sibling of `SKILL.md`. **Load when:** the mode is exploration (Step 2).

## Research brief

- Question: what are we trying to learn?
- Hypothesis: what do we expect and why?
- Data: which sources, which snapshot will be pinned
- Method: how we'll test the hypothesis; evaluation metric and guard
  metric, inherited from the PRD when present. A brief cites no FRs.
  Every aggregate ships with its failing or differing instances: identity,
  expected, observed, verdict, and a stated cap, from the same code
- **Decision line (mandatory): "What result would change what decision?"**
  A brief without this line is incomplete — it is the single guard between
  research and wandering.
