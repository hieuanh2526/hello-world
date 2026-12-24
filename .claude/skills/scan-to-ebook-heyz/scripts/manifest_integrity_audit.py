#!/usr/bin/env python3
import argparse
import json
from collections import Counter
from pathlib import Path


def duplicates(values):
    c = Counter(v for v in values if v is not None)
    return sorted([v for v, n in c.items() if n > 1], key=str)


def audit_manifest(data: dict) -> dict:
    assets = {a["asset_id"] for a in data.get("source_assets", [])}
    pages = data.get("pages", [])
    seq = [p.get("sequence_index") for p in pages]
    ids = [p.get("source_page_id") for p in pages]
    physical = [p.get("physical_pdf_page") for p in pages if p.get("physical_pdf_page") is not None]
    missing_asset_refs = sorted({p.get("source_asset_id") for p in pages if p.get("source_asset_id") and p.get("source_asset_id") not in assets})
    expected = data.get("expected_sequence_count")
    missing_sequence = []
    if expected:
        missing_sequence = sorted(set(range(1, expected + 1)) - set(x for x in seq if isinstance(x, int)))
    return {
        "page_count_records": len(pages),
        "duplicate_source_page_ids": duplicates(ids),
        "duplicate_sequence_indexes": duplicates(seq),
        "duplicate_physical_pdf_pages": duplicates(physical),
        "missing_sequence_indexes": missing_sequence,
        "unknown_source_asset_refs": missing_asset_refs,
        "missing_state_pages": [p.get("source_page_id") for p in pages if p.get("status") == "MISSING"],
        "review_state_pages": [p.get("source_page_id") for p in pages if p.get("status") in {"REVIEW","BLOCKED","CONFLICT"}],
    }


def is_pass(result: dict) -> bool:
    blockers = [
        "duplicate_source_page_ids", "duplicate_sequence_indexes",
        "duplicate_physical_pdf_pages", "missing_sequence_indexes",
        "unknown_source_asset_refs",
    ]
    return not any(result[k] for k in blockers)


def main():
    ap = argparse.ArgumentParser(description="Audit logical continuity and referential integrity of a source manifest.")
    ap.add_argument("manifest", type=Path)
    args = ap.parse_args()
    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    result = audit_manifest(data)
    result["status"] = "PASS" if is_pass(result) else "FAIL"
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(4)


if __name__ == "__main__":
    main()
