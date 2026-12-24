#!/usr/bin/env python3
import argparse
import json


def main():
    ap = argparse.ArgumentParser(description="Create a scan-to-ebook v1.1 page record skeleton.")
    ap.add_argument("sequence_index", type=int)
    ap.add_argument("--label", default=None, help="Printed page label, e.g. ix, 67, Plate A")
    ap.add_argument("--source-page-id", default=None)
    ap.add_argument("--source-asset-id", default=None)
    args = ap.parse_args()
    sid = args.source_page_id or f"SRC-P{args.sequence_index:04d}"
    record = {
        "source_page_id": sid,
        "sequence_index": args.sequence_index,
        "printed_page_label": args.label,
        "physical_pdf_page": None,
        "source_asset_id": args.source_asset_id,
        "source_locator": None,
        "status": "INGESTED",
        "qa_status": "PENDING",
        "first_words": "",
        "last_words": "",
        "has_footnotes": False,
        "footnote_count": 0,
        "semantic_model_ref": None,
        "uncertainties": [],
        "qa_notes": [],
        "state_history": [],
    }
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
