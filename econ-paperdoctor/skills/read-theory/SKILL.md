---
name: read-theory
description: Verify the theoretical model in an economics paper — assumptions, setup, derivations, propositions, comparative statics, welfare. Targets claims with evidence_type "theoretical".
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
argument-hint: [paper_dir]
allowed-tools: Read
---

# Verify Theory (Economics)

Check each claim with `evidence_type` containing `"theoretical"` by re-deriving it.

## Workflow

```text
- [ ] Step 1: Load claims and full text
- [ ] Step 2: Reconstruct the model and verify each result
- [ ] Step 3: Save report
```

## Step 1: Load

`{paper_dir}/reports/check_claim.json` (theoretical claims; copy `id`, `source`, `quote`, `claim`, `evidence_type` unchanged) and `{paper_dir}/metadata/paper/full.md`, including the theory appendix.

## Step 2: Reconstruct and verify

First write down, privately, the model: agents, timing, information, preferences, technology, constraints, equilibrium concept, parameter restrictions. Then for each claim check:

- **Setup**: is every primitive defined? Are assumptions stated in the proposition or only implicit (interior solution, concavity, single crossing, symmetry, full support, no corner, transversality)?
- **Derivation**: re-do the first-order conditions, envelope step, substitution and algebra. Signs, dropped terms, missing constraints (participation, incentive compatibility, resource constraint).
- **Equilibrium**: existence, uniqueness (is "the" equilibrium really unique?), selection, off-path beliefs, Markov vs history dependence.
- **Comparative statics**: sign derived under which condition? Does the paper's claim need a condition it does not state (monotone comparative statics, single-crossing, normal goods)?
- **Proof**: each step follows; no circularity; boundary cases (parameters at 0, 1, ∞); necessary vs sufficient condition confused; "iff" proved in both directions.
- **Welfare / policy**: Pareto vs Kaldor–Hicks, whose welfare weights, second-best issues, general-equilibrium effects omitted, partial vs general equilibrium.
- **Bridge to the empirics**: does the sign/magnitude the model predicts match the test the paper runs, or does the model also predict the opposite? Which testable implication is novel versus common to rival models?
- **Calibration** (if any): parameter values and targets consistent with the text; units and timing (annual vs quarterly) consistent.
- **Notation**: symbols reused, undefined, or changing meaning.

```json
{
  "id": 3,
  "source": "model",
  "quote": "Proposition 2, proof in Appendix A.2\n\nThe optimal tax is increasing in the elasticity of labor supply",
  "claim": "Optimal tax rate rises with the labor supply elasticity",
  "evidence_type": ["theoretical"],
  "status": "error",
  "reason": "Re-deriving the FOC from (4): the elasticity enters the denominator of the Ramsey formula, so the tax rate falls in the elasticity, holding the revenue need fixed.",
  "suggest": "Correct the sign in Proposition 2 and the corresponding sentence in the introduction, or state the condition under which it rises."
}
```

`pass` (one-line note on what you re-derived) / `warning` (correct but hidden assumption or ambiguity) / `error` (wrong sign, dropped term, invalid step). Missing qualifier = `warning`.

## Step 3: Save

Output `{paper_dir}/reports/check_theory.json` with `summary` {total, pass, warning, error} and `results`.

## Coverage rule

Every `theoretical` claim MUST appear. Trivial results still get a `pass` with a brief note.

## Tips

- Do the algebra yourself; do not trust the paper's "it is easy to show".
- Check the extreme cases (one agent, zero cost, perfect information) against known textbook results.
- If the model is purely reduced-form motivation, say so and keep the review short.
