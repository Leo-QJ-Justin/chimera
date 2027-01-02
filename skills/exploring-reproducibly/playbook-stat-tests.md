# EDA Playbook — Statistical Tests

The shared appendix for every topic playbook. Reach for it the moment an
EDA finding turns into "is this difference real". Load it alongside
[playbook-generic.md](playbook-generic.md).

## Three questions first

1. **What am I comparing** — one group against a known value, two
   independent groups, the same group twice, or three or more groups.
2. **Is the data approximately normal** — QQ plot plus Shapiro-Wilk, or
   the central limit theorem where n is large.
3. **Do I know the population variance** — almost always no, so t over Z
   in practice.

Direction (one sided or two sided) is decided before seeing the data.
Choosing it afterwards is a hypothesis fitted to the result.

## Which test

```
Is your outcome variable continuous or categorical?
│
├── Categorical → chi-square tests (below)
│
└── Continuous → How many groups are you comparing?
    │
    ├── One group vs a known value
    │   ├── Normal + large n + known σ → Z-test
    │   ├── Normal + small n or unknown σ → One-sample t-test
    │   └── Non-normal or small n → Sign test / Wilcoxon signed-rank
    │
    ├── Two independent groups
    │   ├── Normal + large n + known σ → Two-sample Z-test
    │   ├── Normal → Welch's t-test
    │   └── Non-normal → Mann-Whitney U test
    │
    └── Same group, two time points (paired)
        ├── Normal → Paired t-test
        └── Non-normal → Wilcoxon signed-rank test
```

## Normality gate

Shapiro-Wilk chooses the path: `p > 0.05` supports a parametric test,
`p < 0.05` sends you to the non-parametric equivalent.
Read it beside a QQ plot, because at large n Shapiro-Wilk rejects on
deviations too small to matter.

## Unequal variances

Use Welch's t-test and Welch's ANOVA by default. Do not let Levene's
test choose the variant: in small samples it misses real differences, so
the gate keeps part of the pooled test's false positives. Welch loses
almost no power when variances are equal. SciPy defaults to pooled; pass
`equal_var=False`.

## Parametric and non-parametric equivalents

| Question | Parametric | Non-parametric |
|---|---|---|
| One group vs a known value | One-sample t | Sign test |
| Same group, two time points | Paired t | Wilcoxon signed-rank |
| Two independent groups | Welch's t | Mann-Whitney U |
| Three or more groups | Welch's ANOVA | Kruskal-Wallis |

## Categorical outcomes

- **Goodness of fit** — one categorical variable against a hypothesised
  distribution.
- **Test of independence** — two categorical variables, contingency
  table, `chi2_contingency`.
- Report **Cramer's V** in the same breath: chi square says an
  association exists, V says how large it is.
- At large n a chi square test rejects almost any model. Compare the
  sizes of the statistics rather than the p values, and lead with the
  effect size.

## Three or more groups

- One-way ANOVA is gated on independence and normality (Shapiro-Wilk per
  group).
- **Default: Welch's ANOVA**, then Games-Howell (SciPy `f_oneway` and
  `tukey_hsd` with `equal_var=False`). Kruskal-Wallis is no remedy for
  unequal variances: it reacts to spread even when centres are equal.
- **Non-normal with similar spread → Kruskal-Wallis.**
- ANOVA says some group differs. Only the post hoc names which.
- **Tukey-Kramer** is the post hoc when equal variances follow from the
  design. It handles unequal group sizes; Bonferroni is overly strict
  and has lower power.

## Recording the result

Report the statistic, the p value, the effect size, and the decision the
result changes. A test that changes no decision does not belong in the
notebook.
