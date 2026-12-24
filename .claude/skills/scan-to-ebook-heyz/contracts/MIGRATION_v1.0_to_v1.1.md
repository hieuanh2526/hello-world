# Migration: v1.0.0 → v1.1.0

## Source manifest

Replace:

```json
"source_files": ["scan.pdf"],
"source_sha256": ["abc..."]
```

with:

```json
"source_assets": [{
  "asset_id": "SRC001",
  "path": "scan.pdf",
  "sha256": "abc...",
  "mime_type": "application/pdf"
}]
```

## Page records

Replace integer-only `printed_page` identity with:

- `source_page_id`: immutable source page identifier;
- `sequence_index`: physical sequence in the logical document, 1-based;
- `printed_page_label`: source-visible page label (`ix`, `1`, `67`, `Plate A`, or null);
- `physical_pdf_page`: output PDF page number, 1-based when assigned.

`printed_page` is no longer canonical.
