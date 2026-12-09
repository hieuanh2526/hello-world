---
name: read-prior
description: Check an economics paper's novelty claims, cited facts and comparisons to other estimates against the literature (NBER, SSRN, RePEc/IDEAS, journals). Targets claims with evidence_type "related_work".
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
tags: [Literature, Novelty, Citation-Check, WebSearch]
argument-hint: [paper_dir]
user-invocable: true
allowed-tools: Read, WebSearch, WebFetch
---

# Novelty and Citation Validation (Economics)

## Workflow

```
- [ ] Step 1: Load claims
- [ ] Step 2: Search and judge each claim
- [ ] Step 3: Save report
```

## Step 1: Load

`{paper_dir}/reports/check_claim.json`, claims with `evidence_type` including `"related_work"`. Copy `id`, `source`, `quote`, `claim`, `evidence_type` unchanged. Sub-types:

- **Novelty**: "first to", "no prior evidence", "we fill this gap".
- **Cited fact / estimate**: "Card and Krueger (1994) find …", "elasticity estimates range from 0.1 to 0.5".
- **Comparison**: "our estimate is larger than X", "consistent with the literature".

## Step 2: Search and judge

Search order, max **3 searches per claim**:

1. NBER, IDEAS/RePEc, SSRN, CEPR, IZA, arXiv (econ.*) working paper series
2. Journal pages (AER, QJE, JPE, Econometrica, REStud, JEEA, AEJ, JF, JFE, RFS, Journal of Econometrics, field journals) and Google Scholar
3. Related surveys (Journal of Economic Literature, Handbook chapters, Annual Review of Economics)

For each hit, fetch the abstract or paper page and look for the specific table or result. Cite the number in `reason` ("Table 3 of X (2019) reports 0.31 on the same outcome").

Economics-specific checks:
- **Working-paper vs published version**: the claim may be true of the WP and false of the published paper (or reverse). Say which version you read.
- **Estimand mismatch**: comparing an ITT with a LATE, a local with an aggregate elasticity, Frisch with Marshallian, log points with percent.
- **Different sample/period/country** presented as "consistent with" or "contrary to" without saying so.
- **Priority**: concurrent working papers with the same design; the paper does not need to cite work posted after its own date.
- **Missing key citations**: seminal papers on the same design/setting (e.g. a staggered-DiD paper not citing the relevant econometrics literature).

| Status | Meaning |
|---|---|
| `pass` | Evidence confirms the claim |
| `warning` | Imprecise, overstated, wrong version/estimand, or key citation missing |
| `error` | Wrong, or clear prior art exists |
| `unverifiable` | Could not confirm either way |

For novelty add `novelty`: `novel` / `incremental` / `prior_art_exists`. For `warning`/`error` add a one-sentence `suggest`.

```json
{
  "id": 12,
  "source": "introduction",
  "quote": "We provide the first causal estimate of X on Y",
  "claim": "No prior causal estimate of X on Y exists",
  "evidence_type": ["related_work"],
  "status": "warning",
  "novelty": "incremental",
  "reason": "Smith and Lee (2019, NBER WP 25678) estimate the same effect using a different instrument; the paper's contribution is a new setting.",
  "suggest": "Rephrase as 'first estimate in a developing-country setting' and cite Smith and Lee (2019)."
}
```

## Step 3: Save

Output `{paper_dir}/reports/check_prior.json` with `summary` {total, pass, warning, error, unverifiable} and `results`.

## Coverage rule

Every `related_work` claim MUST appear, even if it quickly checks out (`pass` + source).

## Tips

- Only include URLs that the search actually returned. Do not invent citations or working-paper numbers.
- "First" claims deserve a harder look than cited facts. Try several phrasings of the setting.
- Do not penalize missing citations to papers dated after the submission.
