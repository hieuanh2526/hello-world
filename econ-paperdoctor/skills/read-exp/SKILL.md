---
name: read-exp
description: Referee the empirical design of an economics paper — identification, inference, robustness, data — and produce a prioritized replication plan. Targets claims with evidence_type "experiment". Output feeds run-exp.
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
argument-hint: [paper_dir]
allowed-tools: Read, Grep, Glob
---

# Review Empirical Design (Economics)

Do what a careful referee does with the empirical sections, then plan which tables to reproduce.

## Workflow

```text
- [ ] Step 1: Load claims, paper, data-access note
- [ ] Step 2: Review identification and inference (per econ_tag / design)
- [ ] Step 3: Plan replication
- [ ] Step 4: Save report
```

## Step 1: Load

- `{paper_dir}/reports/check_claim.json`, claims with `evidence_type` including `"experiment"`. Copy `id`, `source`, `quote`, `claim`, `evidence_type` unchanged.
- `{paper_dir}/metadata/paper/full.md`
- Package README and `{paper_dir}/metadata/data_access.md` if present.

## Step 2: Review identification and inference

First name the design for each claim: **RCT, DiD / event study, staggered adoption, IV, RD, synthetic control / SDID, shift-share, matching / selection-on-observables, structural, time-series (VAR/local projections), descriptive.** Then apply the matching checklist. Flag only what is actually missing or wrong; do not recite the checklist.

**All designs**
- Is the estimand stated (ATT, LATE, ITT, elasticity)? Does the interpretation in the text match it?
- Standard errors: clustered at the level of treatment assignment or of the dependence? Few clusters (< ~30-50) with no wild-cluster bootstrap? Spatial or serial correlation ignored?
- Multiple outcomes/subgroups/specifications with no correction or pre-specification (p-hacking risk). Look at stars near 5%, one-sided significance, "marginally significant".
- Sample selection, attrition, survivorship; sample changes across columns.
- Bad controls (post-treatment variables), mechanical correlation, outcome in logs with many zeros (`log(1+y)` not scale-invariant), generated regressors.
- Economic magnitude: effect relative to the outcome mean and SD; implausibly large effects.
- Specification search: columns that differ by many choices at once.

**DiD / event study**
- Parallel trends: pre-period coefficients shown, jointly tested, with power? Anticipation?
- **Staggered treatment with plain TWFE**: negative weights / forbidden comparisons (Goodman-Bacon). Is a robust estimator used (Callaway–Sant'Anna, Sun–Abraham, de Chaisemartin–D'Haultfoeuille, Borusyak–Jaravel–Spiess)?
- Treatment timing correlated with outcomes (policy endogeneity); composition changes; spillovers/SUTVA.

**IV**
- Relevance: first-stage F (effective F; Olea–Pflueger) reported; weak-IV-robust inference (Anderson–Rubin).
- Exclusion restriction argued, not just asserted; reduced form shown; overidentification test if > 1 instrument (and its limits).
- Monotonicity and complier interpretation; shift-share: exposure shares exogenous or shocks exogenous (Goldsmith-Pinkham et al. / Borusyak et al.), correct SEs (Adão–Kolesár–Morales).

**RD**
- Manipulation test (McCrary / Cattaneo–Jansson–Ma); covariate balance at cutoff; bandwidth choice (MSE-optimal, robust bias-corrected), polynomial order ≤ 2; donut and placebo cutoffs; fuzzy RD first stage; local interpretation.

**RCT**
- Randomization and balance table, attrition, compliance, pre-registration and deviations, multiple hypothesis testing, spillovers, Hawthorne effects, power.

**Synthetic control / SDID**
- Pre-fit quality, donor pool, placebo-in-space/time inference, sensitivity to donors.

**Selection on observables / matching**
- Unconfoundedness argued; overlap shown; sensitivity (Oster δ, Cinelli–Hazlett); coefficient stability when adding controls.

**Structural / calibration**
- Which moments identify which parameters; model fit untargeted; sensitivity of counterfactuals to calibrated values; elasticities vs literature.

**Time series / macro**
- Identification of shocks (narrative, high-frequency, Cholesky ordering), lag selection, stationarity, local-projection vs VAR choice, small-sample inference, structural breaks, real-time data.

**Data**
- Measurement error, coverage, unit of observation, merge rates, top-coding, deflators, restricted-data feasibility.

Each issue:

```json
{
  "id": 21,
  "source": "results",
  "quote": "Table 3, col. 2 — TWFE with staggered state adoption\n\nWe estimate the effect of the reform using a two-way fixed effects specification",
  "claim": "The reform raises employment by 4.1%",
  "evidence_type": ["experiment"],
  "status": "warning",
  "reason": "Staggered adoption (2008–2015) with plain TWFE can put negative weights on some treated cohorts; no event study or robust estimator reported.",
  "suggest": "Add an event-study plot and re-estimate with Callaway–Sant'Anna or Sun–Abraham; report TWFE weights."
}
```

`pass` / `warning` / `error`. `error` only for a definite flaw: wrong SE level for the stated design, a post-treatment control, an estimate the table contradicts. Everything debatable is `warning`.

## Step 3: Plan replication

For each reproducible empirical claim (main tables first):

- `priority`: high (headline table/figure) / medium / low
- `feasibility`: `ready` (public data + code) / `blocked` (restricted data, missing code, paid license, > 1 GB, long runtime)
- `mode`: `eval` (run the existing code) / `train` (re-estimate from raw data) / `other`
- `command`: exact command (e.g. `stata-mp -b do code/master.do`, `Rscript code/03_main.R`)
- `goal`: coefficient(s) and SE(s) from the paper, with table/column
- `data`: `provided` / `downloadable` / `restricted` (DUA, RDC, IRB)
- `software`: Stata (license needed?), R, Python, MATLAB, with versions in README

## Step 4: Save report

Output: `{paper_dir}/reports/check_exp.json`

```json
{
  "summary": {"total_claims": 30, "design_issues": 6, "experiments": 8, "high": 3, "medium": 3, "low": 2, "ready": 2, "blocked": 6},
  "results": [ ... ],
  "plan": [
    {"id": 4, "source": "results", "quote": "Table 2, col. 3", "claim": "...", "evidence_type": ["experiment"],
     "priority": "high", "feasibility": "ready", "mode": "eval",
     "command": "Rscript code/02_main.R", "goal": {"beta_treat": 0.041, "se": 0.012}}
  ]
}
```

## Coverage rule

Every `experiment` claim MUST appear in `results` or `plan`. Not worth a full review → `results` with `status: "pass"` and a one-line reason.

## Tips

- Stata licence: if only Stata is available and it is not installed, mark `blocked` with reason `needs Stata`; do not rewrite the code in another language unprompted.
- Ranked priorities: headline coefficients in the abstract > first-stage/pre-trend evidence > robustness tables > appendix.
- Missing standard errors, or N that changes silently across columns, is a `warning`.
