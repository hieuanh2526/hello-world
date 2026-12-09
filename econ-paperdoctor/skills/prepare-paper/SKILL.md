---
name: prepare-paper
description: Organize an economics paper PDF (working paper or journal draft) and its replication package into clean reading artifacts. Use this before any other read-* skills.
author: PaperDoctor Research
license: MIT
argument-hint: paper.pdf
allowed-tools: Read, Bash(python *), Bash(kill *)
---

# Prepare Paper

 Use this workflow to organize a paper PDF and code into clean reading artifacts.
 
## Overall Flow

```text
  +---------------------------+    +---------------------------+    +---------------------------+
  | Step 1: Parse PDF         |    | Step 2: Render Pages     |    | Step 3: Index Codebase   |
  | api_mathpix.py            |    | render page PNGs         |    | build code index         |
  +---------------------------+    +---------------------------+    +---------------------------+
               \                           |                           /
                \                          |                          /
                 \_________________________|_________________________/
                                            |
                                            v
                           +---------------------------+
                           | Step 4: Organize Paper   |
                           | full.md / refs / sections|
                           +---------------------------+
```

Parallel rule:
- Step 1, Step 2, and Step 3 run in **parallel**.
- Step 4 runs only after all three parallel steps finish.
- Treat Step 4 as the synchronization point after the parallel phase.

## Four Steps

### Step 1: Parse the PDF with Mathpix

**Prefer `api_mathpix.py` (Mathpix API) first** — it produces high-quality markdown with LaTeX math and downloads images locally.

Primary command (try first):

```bash
python tools/api_mathpix.py papers/<paper_dir>/<paper_file>.pdf
```

This uploads the PDF, waits for processing, downloads markdown + images to `papers/<paper_dir>/metadata/<pdf_stem>/mathpix/`. Regression tables are the most important content in an econ paper: after parsing, open the markdown and confirm tables kept their rows, standard-error parentheses, stars and the 'Notes' rows. If they were mangled, say so and re-run with MinerU before continuing.

Fallback (only if Mathpix API fails — account disabled, network error, etc.):

```bash
python tools/api_mineru.py -p papers/<paper_dir>/<paper_file>.pdf -o papers/<paper_dir>/metadata
```

### Step 2: Render page images

Command:

```bash
python tools/pdf_render.py papers/<paper_dir>/<paper_file>.pdf
```

### Step 3: Index the replication package

Econ packages are mostly Stata (`.do`), R, MATLAB or Python, and tree-sitter has no Stata grammar, so use the line-based indexer. It records estimation commands (with cluster / FE / IV / weight options), data inputs, sample restrictions, winsorizing, seeds and packages, each with `file:line`.

```bash
python tools/replication_index.py papers/<paper_dir>/<package_dir> --output papers/<paper_dir>/metadata/code/index.json
```

If the package is mostly Python/ML, `tools/code_analyzer.py` (tree-sitter) can be used instead or in addition. If there is no package (common for working papers), skip this step and say so: `read-code` will then only report what cannot be verified.

### Step 4: Organize the paper markdown

Command:

```bash
python tools/organize_paper.py --paper-file papers/<paper_dir>/<paper_file>.pdf
```

This step reads the Mathpix/MinerU output from Step 1 and writes the normalized paper text, extracted references, and per-section markdown files.

## Execution Order

Run the workflow like this:

1. Start Step 1, Step 2, and Step 3 in parallel when needed.
2. Wait for all of Step 1, Step 2, and Step 3 to finish.
3. Run Step 4.

## Common Issues

- **Always try `python tools/api_mathpix.py` first.** Only fall back to `api_mineru.py` if the Mathpix API fails.
- Downstream skills read the paper text from `{paper_dir}/metadata/paper/full.md` (written by Step 4). Econ papers have no arXiv id; ignore that field.
- Restricted-access data (confidential microdata, DUA, RDC) will not be in the package. Note in `metadata/data_access.md` which datasets are public, restricted or missing; `read-exp` uses it.
- Run `organize_paper.py` only after Mathpix/MinerU output exists.
- If Step 4 fails, first check whether markdown actually exists under `metadata/<pdf_stem>/`.
