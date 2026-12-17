# Writing Plans — exploration mode

> Sibling of `SKILL.md`. **Load when:** the mode is exploration.

## Experiment plan

1. Data prep (snapshot to pin, with how it will be fingerprinted)
2. Baseline (the dumb thing to beat; from `project/requirements.md` if present)
3. Experiments, in order, each with: what varies, what's measured
4. Evaluation and guard metrics from the brief
5. **Stopping rule (mandatory):** "if <metric> improves less than <X> after
   <N> experiments, conclude no-signal and stop."

**A plan without a stopping rule is an incomplete exploration plan.**
