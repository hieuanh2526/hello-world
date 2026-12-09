---
name: run-exp
description: Re-run the replication package (Stata / R / Python / MATLAB) per the read-exp plan and compare estimates and standard errors against the paper's tables. Requires explicit user approval.
author: Adapted from PaperDoctor (QinghongLin/paperdoctor) for economics
license: MIT
argument-hint: [paper_dir]
dependencies: [read-exp, read-code]
allowed-tools: Read, Grep, Glob, Bash
---

# Run Experiments

**This skill requires explicit user approval before execution.** Do not start automatically after Phase 2 — present the reproduction plan summary and wait for the user to confirm.

## Prerequisites

- `{paper_dir}/reports/check_exp.json` — experiment plan from read-exp (priority, feasibility, commands)
- `{paper_dir}/reports/check_code.json` — code issues from read-code (fix before running)

## Workflow

```text
- [ ] Step 1: Create environment
- [ ] Step 2: Run experiments
```

---

## Step 1: Prepare the environment

Read the package README first (software versions, run order, runtime, data download). Then:

- **Python**: `conda create -n paperdr-{paper_stem} python=<version> -y`, install from `requirements.txt`.
- **R**: `Rscript -e 'renv::restore()'` if `renv.lock` exists, else install the packages listed in the README (`fixest`, `did`, `rdrobust`, `modelsummary`, ...).
- **Stata**: check `which stata-mp stata-se stata` first. If Stata is not installed, mark the affected rows `blocked: needs Stata` and stop; do not translate the code unless the user asks. Install required `ssc` packages only as the README lists them (`reghdfe`, `ftools`, `ivreghdfe`, `estout`, ...).
- **Restricted data**: if `data_access.md` says restricted or missing, mark `blocked` and do not substitute other data.

Fix `warning`/`error` items from `check_code.json` only in a copy; never edit the authors' files in place.

## Step 2: Run

Run in priority order (high first). Prefer running the existing scripts over re-building data. Set a time limit per script and log to `{paper_dir}/reports/run_logs/`.

For each target in `check_exp.json` compare **point estimate, standard error, N** against the paper (table/column). Update the entry:

```json
{
  "our_result": {"beta": 0.043, "se": 0.013, "N": 48210},
  "status": "pass",
  "note": "Table 2 col 3; stata-mp 17, 41 minutes"
}
```

| Status | Meaning |
|---|---|
| `pass` | Estimate within rounding of the paper (same sign, equal to the printed decimals), SE and N agree |
| `warning` | Same sign and significance but numbers differ (say by how much), N differs, or needed fixes |
| `error` | Different sign or significance, large difference, or could not run |
| `blocked` | Missing data, license, or runtime beyond budget |

## Tips

- Economics tables are normally exact; deviations beyond rounding are findings, not noise. Exceptions: bootstrap or simulation results (compare to within Monte Carlo error with the seed set).
- Record exact command, software and version, hardware and wall-clock time.
- Do not retry OOM or license failures in a loop; record the cause.
