# Changelog

## 1.1.0 — Production Hardening Edition

### Fixed
- Replaced fragile external JSON Schema references in the source manifest with portable bundled `$defs`.
- Reworked page identity so front matter, Roman numerals, inserted pages, and hybrid sources do not require `printed page = PDF page`.
- Replaced parallel `source_files` / `source_sha256` arrays with structured source assets.
- Hardened PDF batch merging to preserve imported outlines/bookmarks and source metadata, write transactionally, and verify the resulting page count.
- Expanded PDF integrity auditing to detect empty text pages, duplicate page signatures, inconsistent page geometry/rotation, metadata, outlines, and page-label availability.
- Separated page role from interaction priority and made interaction page coordinates explicit.

### Added
- Facsimile Master contract and renderer for PDF/image sources.
- Semantic Page Model JSON Schema and starter template.
- Machine-readable production state machine plus guarded transition CLI.
- Release manifest schema.
- JSON Schema validation CLI.
- Source/page/semantic model templates and examples.
- Pytest regression suite covering schemas, merge preservation, duplicate detection, state transitions, and facsimile construction.
- `pyproject.toml`, pinned compatibility ranges, and reproducible test command.

### Compatibility
- v1.0.0 manifests require migration because page identity and source assets were normalized. See `contracts/MIGRATION_v1.0_to_v1.1.md`.
