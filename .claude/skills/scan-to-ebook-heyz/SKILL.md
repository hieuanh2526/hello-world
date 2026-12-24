---
name: scan-to-ebook-heyz
description: Unified academic scan-to-Markdown and scan-to-ebook production pipeline combining HEYZ01 (spread splitting, batch OCR/MarkItDown ingestion, LLCT/MEGA/MONO/PAPER profiles, independent academic verification) with scan-to-ebook v1.1.0 (portable JSON schemas, guarded state machine, Facsimile & Reconstructed PDF masters, integrity audits, and Heyzine interaction maps).
version: 2.0.0
---
# Scan-to-Ebook HEYZ v2.0.0 — Unified Production & Verification Skill

## Purpose
Convert photographed pages, two-page book spreads, and scanned PDFs into a source-faithful academic production system that produces:
1. **Verified Markdown & evidence package** (`pages/*.md`, `evidence/`, `source_manifest.json`, `findings.json`) with academic profile rules (`LLCT`, `MEGA`, `MONO`, `PAPER`).
2. **Facsimile Master PDF** (`*_MASTER_FACSIMILE_v2.0.pdf`) preserving source appearance and geometry (EXIF-safe).
3. **Reconstructed Text Master PDF** (`*_MASTER_RECONSTRUCTED_TEXT_v2.0.pdf`) and/or **EPUB/HTML/Heyzine** delivery artifacts derived from the canonical **Semantic Page Model**.

## Non-negotiable principles
1. **Source fidelity first:** The captured scan/photo remains the evidentiary authority. OCR and LLM output assist transcription but never silently replace source evidence.
2. **No silent edits:** Preserve spelling, punctuation, diacritics, quotations, historical terminology, editorial marks, equations, and citation formats.
3. **Explicit uncertainty:** Mark unreadable/ambiguous passages as `[UNCLEAR: source image insufficient]` (or `⟦UNCERTAIN: ...⟧` in HEYZ01 draft Markdown) with page/region coordinates. Missing pages stay `MISSING`.
4. **No self-attestation:** Automated structural validators (`validate_json.py`, `validate_markdown_package.py`, `pdf_integrity_audit.py`, `manifest_integrity_audit.py`) check structure only and **never** grant academic/visual certification (`certification: NOT_GRANTED`).

---

## Academic Profiles (`references/PROFILES.md`)
Select one profile before Phase 00:
- **LLCT** — Vietnamese Political Theory textbooks: preserve diacritics, numbered sections, official definitions, quotations, edition-specific labels, and footnotes.
- **MEGA** — Marx-Engels primary texts: preserve original language, historical spelling, editorial brackets, variants, and apparatus; never infer equivalence across MEGA², MEW, MECW, and Vietnamese collected works.
- **MONO** — Academic monographs: preserve chapter hierarchy, front matter, index, bibliography, cross-page notes, tables, and linked figures.
- **PAPER** — Journal articles/preprints: preserve multi-column order, abstract, affiliations, DOI, JEL, equations (LaTeX only when faithfully transcribed), proofs, and tables.

---

## Canonical Two-Tier Architecture

```text
SOURCE ASSETS (photos / scanned PDF / 2-page spreads)
   ↓
[Tier 1 — Ingestion & Transcription (from HEYZ01)]
   ├─ Phase 00: Source Intake, SHA-256 Lock & Profile Selection
   ├─ Phase 01: Normalization / Spread Splitting (split_spreads.py)
   └─ Phase 02: Native Extraction / Vision OCR Batch (batch.py) + Visual Review
   ↓
[Canonical Representation]
   └─ Phase 03: SEMANTIC PAGE MODEL (JSON Schema Draft 2020-12)
      ├── Mode F: FACSIMILE MASTER (build_facsimile_master.py, EXIF-safe)
      ├── Mode R: RECONSTRUCTED TEXT MASTER (boundary-locked PDF)
      └── Mode M: VERIFIED MARKDOWN PACKAGE (pages/*.md + evidence/)
   ↓
[Tier 2 — Integrity, Assembly & Publishing (from scan-to-ebook v1.1.0)]
   ├─ Phase 05: Page-Level QA (Q1 Boundary, Q2 Structure, Q3 Text, Q4 Render)
   ├─ Phase 06: Transactional Batch Assembly (merge_pdf_batches.py)
   ├─ Phase 07: Structural Audits (pdf_integrity_audit.py, manifest_integrity_audit.py, validate_markdown_package.py)
   ├─ Phase 08–11: Ebook Navigation & Heyzine Interaction Map (page role ≠ priority)
   └─ Phase 12–13: Account-Side Overlay, Tap Audit & Release Manifest
```

---

## Page Identity & State Machine

Every logical page uses 4 distinct identifiers (never assume printed page equals PDF page):
- `source_page_id` — immutable page ID (e.g. `SRC-P0067`)
- `sequence_index` — 1-based logical sequence
- `printed_page_label` — source-visible label (`ix`, `67`, `Plate A`, or `null`)
- `physical_pdf_page` — 1-based output PDF page when assigned

**Production State Machine (`scripts/state_machine.py`):**
- Happy path: `INGESTED → NORMALIZED → READ → TRANSCRIBED → RECONSTRUCTED → QA_PASS → MERGED → MASTER_VERIFIED`
- Exceptions: `REVIEW`, `BLOCKED`, `MISSING`, `CONFLICT`
- **Hard guard (fixed in v2.0.0):** Neither `RECONSTRUCTED` nor `REVIEW` can jump directly to `MERGED` or `MASTER_VERIFIED`; every page must pass `QA_PASS` first. `MISSING` resolves only to `INGESTED`.

---

## Key CLI Utilities (`scripts/`)

| Stage | Script | Purpose |
| :--- | :--- | :--- |
| Spread split | `scripts/split_spreads.py` | Split 2-page PDF spreads into `*_L.png` / `*_R.png` + `segmentation.json` (generic by default; pass `--preset mln131-2026` for MLN131 2026). |
| Batch OCR/MD | `scripts/batch.py` | Native PDF text via MarkItDown; scanned/image pages via `markitdown-ocr` + Vision model (requires `--allow-remote-ocr` and `--max-ocr-pages`). Resume-safe with SHA-256 checkpoints. |
| Facsimile PDF | `scripts/build_facsimile_master.py` | Combine PDFs and images into `*_MASTER_FACSIMILE.pdf` with EXIF transpose and preserved metadata/outlines. |
| Records | `scripts/new_page_record.py`, `scripts/new_semantic_page_model.py` | Generate v1.1/v2.0 JSON skeletons. |
| State guard | `scripts/transition_page_state.py` | Atomically validate and apply state transitions with audit history. |
| Batch merge | `scripts/merge_pdf_batches.py` | Transactional PDF merge importing bookmarks/outlines and verifying post-merge page count. |
| Audits | `scripts/validate_json.py`, `scripts/manifest_integrity_audit.py`, `scripts/pdf_integrity_audit.py`, `scripts/validate_markdown_package.py` | Schema validation, logical continuity, duplicate page signatures/geometry, and Markdown hash preflight (`certification: NOT_GRANTED`). |

---

## Quality Gates
- **Gate A — Source Fidelity:** Unresolved page/source ambiguity = no PASS.
- **Gate B — Semantic Model:** Schema-valid JSON preserving uncertainty.
- **Gate C — Reconstructed Searchability:** Selectable/searchable text where required.
- **Gate D — Master Continuity:** Complete ordered sequence, no missing/duplicate pages.
- **Gate E — PDF Integrity:** Page count, duplicate signatures, geometry/rotation, outlines checked.
- **Gate F — Ebook Navigation:** TOC, bookmarks, and deep links functional.
- **Gate G — Heyzine P0:** Live P0 interactions tested on target device classes.
- **Gate H — Independent Review & Release:** Independent reviewer attestation (`independent_review.json`) completed; release manifest and SHA-256 checksums frozen.

## Verification & Release Rules
- Read `references/PROFILES.md` and `references/PROTOCOL.md` before starting academic conversions.
- For the MLN131 2026 benchmark, verify source SHA-256 against `references/MLN131_2026.json`, run `scripts/split_spreads.py SOURCE crops --preset mln131-2026`, exclude `0007_L.png` (printed p.10) from Chapter 1, and inspect crops visually before OCR.
- Never send confidential documents to remote OCR APIs without explicit user authorization.
- Never claim live OCR, Heyzine tap QA, or academic certification unless actually performed and attested.
