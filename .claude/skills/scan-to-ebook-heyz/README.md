# scan-to-ebook-heyz v2.0.0

Unified academic scan-to-Markdown and scan-to-ebook production skill merging:
- **`HEYZ01` (v5.1.1-candidate):** spread splitting, batch MarkItDown/OCR ingestion with checkpoints, `LLCT / MEGA / MONO / PAPER` profiles, MLN131 2026 benchmark metadata, and strict independent verification (`certification: NOT_GRANTED`).
- **`scan-to-ebook-production-skill` (v1.1.0):** portable Draft 2020-12 JSON Schemas, 4-field page identity, guarded production state machine, EXIF-safe Facsimile Master builder, transactional PDF batch merger, structural integrity audits, and Heyzine interaction map contracts.

## What was fixed in v2.0.0
1. **`scripts/state_machine.py`:** Closed the `REVIEW → MERGED` and `REVIEW → MASTER_VERIFIED` bypass; pages in `REVIEW` must now go through `QA_PASS` before merging.
2. **`scripts/build_facsimile_master.py`:** Added `ImageOps.exif_transpose()` so smartphone photos with EXIF rotation tags preserve correct orientation and page dimensions.
3. **`scripts/split_spreads.py`:** Removed hardcoded MLN131 defaults (`start=7, end=25` and label formula) so it works on any PDF by default; MLN131 mapping is available via `--preset mln131-2026`.
4. **`SKILL.md`:** Added valid YAML frontmatter (`name`, `description`, `version`) for direct installation into Gemini/Codex skill registries.
5. **Naming clarity:** Renamed HEYZ01's `scripts/validate.py` to `scripts/validate_markdown_package.py` to avoid collision with `scripts/validate_json.py`.

## Quick start

```bash
python -m pip install -r requirements.txt
pytest -q
```

### Split two-page spreads (generic or MLN131 preset)
```bash
python scripts/split_spreads.py book.pdf crops
python scripts/split_spreads.py "CHU NGHIA XA HOI KHOA HOC 2026.pdf" crops --preset mln131-2026
```

### Batch extract to draft Markdown + evidence PNGs
```bash
python scripts/batch.py ./crops ./output --profile LLCT
# Add --allow-remote-ocr --max-ocr-pages 37 only when authorized with OPENAI_API_KEY and HEYZ01_VISION_MODEL set.
```

### Build EXIF-safe Facsimile PDF
```bash
python scripts/build_facsimile_master.py out/book_MASTER_FACSIMILE.pdf input1.pdf photo2.jpg
```

### Validate & audit
```bash
python scripts/validate_json.py schemas/source_manifest.schema.json templates/source_manifest.json
python scripts/validate_markdown_package.py ./output/book-package
python scripts/manifest_integrity_audit.py source_manifest.json
python scripts/pdf_integrity_audit.py out/book_MASTER_FACSIMILE.pdf
```
