#!/usr/bin/env python3
"""Transactional PDF merge with outline import and metadata preservation."""
import argparse
import os
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def clean_metadata(md):
    if not md:
        return {}
    out = {}
    for k, v in md.items():
        if isinstance(k, str) and k.startswith("/") and v is not None:
            out[k] = str(v)
    return out


def merge(out: Path, inputs: list[Path]) -> int:
    if not inputs:
        raise ValueError("At least one input PDF is required")
    expected = sum(len(PdfReader(str(p)).pages) for p in inputs)
    writer = PdfWriter()
    first_md = clean_metadata(PdfReader(str(inputs[0])).metadata)
    for path in inputs:
        reader = PdfReader(str(path))
        writer.append(reader, import_outline=True)
    if first_md:
        writer.add_metadata(first_md)
    writer.add_metadata({"/Producer": "scan-to-ebook-production-skill v1.1.0 / pypdf"})

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(out.suffix + ".tmp")
    with tmp.open("wb") as f:
        writer.write(f)
    actual = len(PdfReader(str(tmp)).pages)
    if actual != expected:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"Post-merge page count mismatch: expected {expected}, got {actual}")
    os.replace(tmp, out)
    return actual


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("inputs", nargs="+", type=Path)
    args = ap.parse_args()
    pages = merge(args.output, args.inputs)
    print(f"PASS merged {len(args.inputs)} files -> {args.output}; pages={pages}")


if __name__ == "__main__":
    main()
