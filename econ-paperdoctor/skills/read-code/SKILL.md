---
name: read-code
description: Check that the replication package (Stata/R/Python/MATLAB) does what the economics paper says — sample, variable construction, specification, fixed effects, clustering, weights. Verifies claims with evidence_type "code".
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
argument-hint: [paper_dir]
allowed-tools: Read, Grep, Glob, Bash(python *)
---

# Verify Claims Against the Replication Package

Check each claim with `evidence_type` containing `"code"` in `check_claim.json` against the package. Typical disagreements in economics are not architectures or learning rates but **sample, units, clustering, controls and weights**.

## Workflow

```text
- [ ] Step 1: Load claims
- [ ] Step 2: Read the replication index and README
- [ ] Step 3: Verify each code claim
- [ ] Step 4: Run the economics checklist (even for claims not extracted)
- [ ] Step 5: Save report
```

## Step 1: Load claims

Read `{paper_dir}/reports/check_claim.json`; keep claims whose `evidence_type` includes `"code"`. Copy `id`, `source`, `quote`, `claim`, `evidence_type` unchanged into the output.

## Step 2: Read the index and README

```
Read {paper_dir}/metadata/code/index.json      # from tools/replication_index.py
```

Find estimation lines (`estimations[].file:line`, `cmd`, `cluster`, `fe_or_absorb`, `iv`, `weights`), data inputs, sample restrictions, winsorizing, seeds. Read the package README for run order (`master.do`), software versions, runtime, and the data availability statement. Then open the actual files around each line; the index is a locator, not a verdict.

If there is no package, return each code claim as `warning` with `quote: "-:0 — no replication package provided"`.

## Step 3: Verify each code claim

For each claim produce:

```json
{
  "id": 7,
  "source": "empirical_strategy",
  "quote": "code/03_main.do:57 — reghdfe lnwage treat##post, absorb(firm year) vce(cluster state)\n\nStandard errors are clustered at the firm level",
  "claim": "Standard errors are clustered at the firm level in the main DiD",
  "evidence_type": ["code"],
  "status": "error",
  "reason": "The code clusters at state, not firm. With treatment assigned at state level, state is the right choice, so the paper text is wrong.",
  "suggest": "Correct the text and table notes to say clustered at the state level, and report firm-level clustering as a robustness check."
}
```

| Field | Purpose |
|---|---|
| `quote` | Must start with `path/to/file:LINE` (or `:LINE-LINE`) then ` — note`. Add the paper sentence on a new line. If the thing is missing, use `file:0 — not present`. The HTML report uses the `path:LINE` prefix to open the code viewer. |
| `reason` | Why it is a problem (warning/error only) |
| `suggest` | One concrete fix |

`pass` = code matches. `warning` = related but differs in detail, or cannot be checked from the package. `error` = code contradicts the claim or implements something else.

## Step 4: Economics checklist

Beyond the extracted claims, grep for these and add a claim-less finding (use `id` as a string like `"x-01"`) when you find a mismatch:

| Check | Where to look |
|---|---|
| **Sample** | `keep if`, `drop if`, `filter(`: years, ages, industries, outlier removal. Compare to the paper's data section and N in each table. |
| **Variable construction** | Deflators and base year, logs vs `asinh` vs `log(1+x)`, per-capita scaling, top-coding, winsorizing percentiles (paper says 1/99, code says 5/95). |
| **Specification** | Controls and FE actually in each column vs the "controls" rows; interactions; sample splits; lag structure. |
| **Standard errors** | `cluster(...)` / `vce(...)` level vs text; robust vs default; few-cluster issues (< 30-50) with no wild bootstrap. |
| **Weights** | Weighted in code, unweighted in paper (or the reverse). |
| **Estimator** | Staggered DiD done with plain TWFE while text says Callaway–Sant'Anna; `ivregress 2sls` vs `liml`; `ppmlhdfe` vs `reg` on logs. |
| **Instrument** | Instrument in code equals the one described; first-stage F reported or computed. |
| **Hard-coded numbers** | Table values typed into `.tex`/`.do` instead of exported (`esttab`, `outreg2`, `stargazer`, `modelsummary`). |
| **Seeds / bootstrap** | Seed set; number of reps equals the text. |
| **Run order** | Does `master.do` call every script; are intermediate files created by scripts that exist; absolute paths such as `C:/Users/...`. |
| **Data provenance** | Raw data present or documented; restricted data flagged. |

## Step 5: Save report

Output: `{paper_dir}/reports/check_code.json`

```json
{ "summary": {"total": 8, "pass": 5, "warning": 2, "error": 1}, "results": [ ... ] }
```

## Coverage rule

Every claim with `code` MUST appear in `results`. If a claim cannot be checked (no file), use `warning` and say what was expected.

## Tips

- Open the do-file before judging: macros (`$controls`, `` `x' ``) hide the real regressor list; expand them.
- A `reghdfe` singleton drop changes N silently. Compare N in the log (if shipped) to the table.
- Map paper words to code: "firm FE" → `absorb(firm_id)`, "county-year clustering" → `cluster(county year)`.
- Treat "paper says X, code says Y" as `error` only when you opened both and Y is unambiguous.
