# Econ PaperDoctor

An economics adaptation of [PaperDoctor](https://github.com/QinghongLin/paperdoctor) (Lin et al.), an evidence-grounded paper review agent. It checks a paper's claims against its replication package, model, empirical design, literature and references, then builds one interactive report.

Upstream states an MIT licence in its README but ships no LICENSE file. The tools in `tools/` (other than `replication_index.py`) and the report builder are unchanged copies; the skills are rewritten for economics. Check with the upstream authors before redistributing.

## What changed from upstream

| Area | Upstream (ML papers) | This version (economics) |
|---|---|---|
| Claims | explicit/implicit ML claims | adds `econ_tag` (estimate, causal, magnitude, mechanism, external validity, data, model...) and hunts causal wording, unbenchmarked magnitudes, abstract-vs-table number mismatches |
| `read-code` | model/optimizer/hyperparameters in Python | **replication package**: sample, variable construction, FE, clustering, weights, estimator, hard-coded table numbers; Stata/R/Python/MATLAB index via `tools/replication_index.py` |
| `read-exp` | fair-comparison / ablation review | **identification referee checklists** for DiD (staggered TWFE), IV, RD, RCT, synthetic control, shift-share, matching, structural, time series; inference and p-hacking; replication plan with data-access and software feasibility |
| `read-theory` | derivations | model reconstruction, equilibrium, comparative statics, welfare, link to the empirical test |
| `read-prior` | arXiv search | NBER / RePEc / SSRN / journals; working-paper vs published version; estimand mismatch |
| `read-bib` | reference exists | adds WP-vs-published year, dangling citations |
| `read-txt`, `read-vis` | generic | econ conventions, regression-table and event-study figure norms |
| `run-exp` | conda + Python | Stata/R/Python; compares estimate, SE and N; blocked on licence or restricted data |

The four `evidence_type` values (`experiment`, `related_work`, `theoretical`, `code`) and the `check_*.json` filenames are unchanged, so `merge_reports.py` and `build_review.py` work as before.

## Workflow

```text
prepare-paper                         → metadata/
 Phase 1 (parallel): read-claim · read-txt · read-vis · read-bib
 Phase 2 (after read-claim): read-code · read-theory · read-prior · read-exp
 Phase 3 (needs your approval): run-exp
 Report: vis-preview → display/paperdoctor.html
```

Layout per paper: `papers/<paper_dir>/{paper.pdf, <replication_package>/, metadata/, reports/, display/}`.

## Quick start

```bash
pip install -r requirements.txt
export MATHPIX_APP_ID=... MATHPIX_APP_KEY=...      # or MINERU_API_TOKEN for the fallback

# in Claude Code, from this directory
/prepare-paper papers/my_paper
/read-claim papers/my_paper
/read-code papers/my_paper   /read-theory papers/my_paper
/read-prior papers/my_paper  /read-exp papers/my_paper
/vis-preview papers/my_paper
```

Run the replication indexer directly:

```bash
python tools/replication_index.py papers/my_paper/package --output papers/my_paper/metadata/code/index.json
```

## Limits

- `replication_index.py` is a line scanner, not a parser. It finds estimation lines, options and sample operations; the skill must open the files before judging. Macros (`$controls`) are not expanded.
- Mathpix can mangle regression tables. Check `metadata/paper/full.md` after parsing.
- The review is evidence for a human, not a verdict. Identification judgements are `warning`s unless a flaw is definite.
- Stata is a paid licence; `run-exp` marks Stata-only rows `blocked` when it is absent.
