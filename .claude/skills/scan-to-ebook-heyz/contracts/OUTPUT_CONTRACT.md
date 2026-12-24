# Output Contract v1.1

A full production run may emit:

- `<BASE>_MASTER_FACSIMILE_vX.Y.pdf` — source-faithful visual master.
- `<BASE>_MASTER_RECONSTRUCTED_TEXT_vX.Y.pdf` — re-typeset searchable/selectable master.
- `<BASE>_SOURCE_MANIFEST_vX.Y.json` — source assets, page identity, provenance, state and QA.
- `<BASE>_SEMANTIC_PAGE_MODEL_vX.Y.json` — canonical structured page content.
- `<BASE>_QA_REPORT_vX.Y.md|json` — structural/render/text audit results.
- `<BASE>_RELEASE_MANIFEST_vX.Y.json` — immutable release checksums and gate status.
- `<BASE>_EBOOK_HEYZINE_READY_vX.Y.pdf` — navigation-enhanced platform input.
- `<BASE>_HEYZINE_INTERACTION_MAP_vX.Y.json` — adapter overlay contract.

A production release is not complete unless the release manifest identifies the exact inputs and output checksums.
