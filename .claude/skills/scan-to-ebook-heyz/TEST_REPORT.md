# scan-to-ebook-heyz v2.0.0 — Regression Test Report

## Summary
- **Pytest-style regression suite:** **PASS — 15/15** (13 original from v1.1.0 + 2 new fix regressions: `test_review_cannot_bypass_qa_pass`, `test_facsimile_exif_orientation_transposed`).
- **Unittest suites (`test_validate.py`, `test_split_spreads.py`):** **PASS — 4/4**.
- **YAML frontmatter (`SKILL.md`):** **PASS** (`name: scan-to-ebook-heyz`, `description`, `version: 2.0.0`).
- **Skipped in sandbox:** `tests/test_batch.py` (requires optional `PyMuPDF`/`fitz`, not installed in this environment). Live remote OCR (`markitdown-ocr` + `OPENAI_API_KEY`) and full MLN131 2026 visual benchmark remain `NOT VERIFIED`.

## Verified Fixes in v2.0.0
1. `scripts/state_machine.py` — `REVIEW → MERGED` and `REVIEW → MASTER_VERIFIED` are rejected; pages must pass `QA_PASS`.
2. `scripts/build_facsimile_master.py` — EXIF Orientation=6 (`900x600` JPEG) transposes properly to portrait (`144x216 pt` at 300 DPI).
3. `scripts/split_spreads.py` — Generic mode returns `None` or `--label-start` sequence; `--preset mln131-2026` preserves PDF 7 L/R → 10/11 and PDF 25 R → 47.
