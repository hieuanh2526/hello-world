#!/usr/bin/env python3
import argparse
import json


def main():
    ap = argparse.ArgumentParser(description="Create a semantic page model skeleton.")
    ap.add_argument("sequence_index", type=int)
    ap.add_argument("--label", default=None)
    ap.add_argument("--source-page-id", default=None)
    args = ap.parse_args()
    sid = args.source_page_id or f"SRC-P{args.sequence_index:04d}"
    model = {
        "model_version": "1.1",
        "source_page_id": sid,
        "sequence_index": args.sequence_index,
        "printed_page_label": args.label,
        "page_size": None,
        "language": "vi",
        "blocks": [],
    }
    print(json.dumps(model, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
