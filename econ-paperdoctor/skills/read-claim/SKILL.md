---
name: read-claim
description: Extract every verifiable claim from an economics paper — point estimates, causal statements, magnitudes, mechanisms, model results, novelty — including implicit ones, and flag abstract/table mismatches. Output feeds all downstream read-* skills.
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
argument-hint: [paper_dir]
allowed-tools: Read, Glob
---

# Extract Claims (Economics)

Extract all claims the authors make about their own work, explicit and implicit. In an economics paper the claims that matter are usually **numbers tied to an identification strategy** and **words that carry causal weight**.

## Workflow

```
- [ ] Step 1: Read full paper text
- [ ] Step 2: Extract explicit claims
- [ ] Step 3: Extract implicit claims
- [ ] Step 4: Split compound claims
- [ ] Step 5: Cross-reference check
- [ ] Step 6: Save report
```

## Step 1: Read full paper text

```
Read {paper_dir}/metadata/paper/full.md
```

Read the whole document, including the appendix, table notes and figure notes. Do not split by section. Online appendices and "Notes:" rows under tables often contain the sample definition and the clustering level; they are part of the evidence.

## Step 2: Extract explicit claims

A **claim** is any assertion about the authors' own work that could in principle be checked. Not claims: background ("Inflation rose in 2022"), descriptions of others' work, definitions, and writing errors (those go to `read-txt`).

```json
{
  "id": 1,
  "source": "abstract",
  "quote": "exact sentence or phrase from the paper",
  "claim": "concise restatement of what is asserted",
  "evidence_type": ["experiment"],
  "econ_tag": "estimate"
}
```

`source`: `abstract`, `introduction`, `data`, `model`, `empirical_strategy`, `results`, `robustness`, `mechanisms`, `welfare`, `conclusion`, `appendix`.

`quote`: exact original text, cleaned of PDF artefacts.

**`evidence_type`** (array). These four values are what the merge and HTML tools understand, so keep them. In economics they mean:

| Value | Use for |
|---|---|
| `experiment` | Anything the paper's own **empirical evidence** should support: estimates, identification, robustness, mechanisms, descriptive statistics, calibration/structural fit. (Quasi-experiments, RCTs and observational designs all go here.) |
| `related_work` | Cited facts, "first to", "contrary to the literature", comparison to others' estimates |
| `theoretical` | Propositions, proofs, comparative statics, welfare results, derivations in the model |
| `code` | Verifiable from the replication package: sample restrictions, variable construction, specification, clustering, weights |

**`econ_tag`** (one string; extra to upstream, used by `read-exp` to choose the right checklist):

`estimate` (a coefficient or elasticity) · `causal` (X causes Y) · `magnitude` (economic significance, back-of-envelope, welfare number) · `mechanism` · `external_validity` · `data` (sample, source, coverage, measurement) · `model` · `calibration` · `policy` · `novelty` · `other`.

## Step 3: Extract implicit claims

Look for what is implied but not stated:

**Causal language from non-causal designs.** "Leads to", "effect of", "impact", "drives", "because of" when the design is OLS with controls, a correlation, or a DiD without a pre-trend test. Extract the causal claim and put the gap in `implicit_reason`.

**Magnitude and significance.** "Large", "economically meaningful", "substantial" with no benchmark (relative to the mean, SD, or an external estimate). "Statistically significant" at which level, with which standard errors?

**Scope overclaims.** "Robust" (to what?), "across all specifications", "in general", "for the economy", when the sample is one country, one industry, one episode or one margin. Generalizing a local estimate (LATE, RD at the cutoff, compliers) to the population.

**Mechanism claims.** "Works through X" with no mediator test; a heterogeneity table presented as a mechanism.

**Method-result gaps.** A control, instrument, fixed effect or placebo test is described but no table shows it; the Methods say "we cluster at the state level" but a table note says robust SEs.

**Welfare and policy.** A policy implication that needs assumptions (general equilibrium, no spillovers, constant elasticities) the paper does not test.

```json
{
  "id": 33,
  "source": "introduction",
  "quote": "Minimum wage increases reduce teen employment",
  "claim": "The paper's DiD estimate is a causal effect of minimum wage increases on teen employment",
  "evidence_type": ["experiment"],
  "econ_tag": "causal",
  "implicit_reason": "Causal claim rests on staggered TWFE; no event-study or heterogeneity-robust estimator is reported"
}
```

## Step 4: Split compound claims

Split by the smallest verifiable unit:

- "Treatment raises earnings by 8% and hours by 3%" → 2 claims (outcomes differ, columns differ).
- "Effects are larger for women and for low-income households" → 2 claims.
- "The result holds with other controls, a different sample and IV" → 3 claims.

## Step 5: Cross-reference check

- Every number in the abstract and introduction ("a 1 SD increase raises X by 12%") must be traced to a table cell. Make it a claim, `source: "abstract vs results"`.
- Percent vs percentage point vs log point confusion; semi-elasticity read as elasticity.
- Text says "significant at 5%" but the table stars/SE/t-stat do not agree.
- Sample size N in the text vs the table; N changes across columns without explanation.
- Magnitude arithmetic: coefficient × SD of regressor ÷ mean of outcome. Recompute and make it a claim.
- Introduction's list of contributions vs what the empirical sections actually deliver.
- Table/figure numbers referenced in the text vs what the table shows.

## Step 6: Save report

Output: `{paper_dir}/reports/check_claim.json`

```json
{
  "summary": {
    "total_claims": 55,
    "by_evidence_type": {"experiment": 30, "related_work": 10, "theoretical": 5, "code": 10}
  },
  "results": [ { "id": 1, "source": "abstract", "quote": "...", "claim": "...", "evidence_type": ["experiment"], "econ_tag": "estimate" } ]
}
```

## Coverage rule

Over-extract. A claim missed here is never verified later. Aim for every number in the abstract and introduction, every column-level headline result in the main tables, and every sentence containing a causal verb.

## Tips

- Search for: "we find", "we show", "causal", "effect of", "impact", "elasticity", "robust", "first", "novel", "contrary to", "consistent with", "suggests" (hedge) vs "demonstrates" (strong).
- A coefficient is a claim only together with its design: record the dependent variable, the key regressor, the sample and the table/column in `claim`.
- Do not flag grammar. That is `read-txt`.
- Clean PDF artefacts (`$ 0.12^{***} $`, broken hyphens) in quotes so they match the paper's actual text.
