#!/usr/bin/env python3
"""Split two-page scanned PDF spreads into left/right single-page PNG crops.

Generic by default (processes all pages unless --start/--end are given and leaves
printed_page_candidate as None unless --label-start or --preset is provided).
"""
import argparse
import hashlib
import json
from pathlib import Path

PRESETS = {
    "mln131-2026": {
        "start": 7,
        "end": 25,
        "label_fn": lambda pdf_page, side: 2 * pdf_page - 4 + (side == "R") if 7 <= pdf_page <= 25 else None,
    }
}


def compute_candidate_label(pdf_page: int, side: str, start: int, preset: str | None = None, label_start: int | None = None):
    if preset:
        return PRESETS[preset]["label_fn"](pdf_page, side)
    if label_start is not None:
        return label_start + (pdf_page - start) * 2 + (1 if side == "R" else 0)
    return None


def split(
    source: Path,
    output: Path,
    start: int | None = None,
    end: int | None = None,
    gutter: float = 0.5,
    dpi: int = 300,
    preset: str | None = None,
    label_start: int | None = None,
) -> list[dict]:
    import fitz

    if not 0.35 <= gutter <= 0.65:
        raise ValueError("Invalid gutter; expected 0.35..0.65")
    if preset is not None and preset not in PRESETS:
        raise ValueError(f"Unknown preset: {preset}")

    if preset:
        if start is None:
            start = PRESETS[preset]["start"]
        if end is None:
            end = PRESETS[preset]["end"]

    output.mkdir(parents=True, exist_ok=False)
    records = []
    with fitz.open(source) as doc:
        eff_start = 1 if start is None else start
        eff_end = len(doc) if end is None else end
        if not 1 <= eff_start <= eff_end <= len(doc):
            raise ValueError(f"Invalid page range {eff_start}..{eff_end} for {len(doc)}-page PDF")
        for i in range(eff_start, eff_end + 1):
            p = doc[i - 1]
            r = p.rect
            x = r.x0 + r.width * gutter
            for side, clip in [("L", fitz.Rect(r.x0, r.y0, x, r.y1)), ("R", fitz.Rect(x, r.y0, r.x1, r.y1))]:
                name = f"{i:04}_{side}.png"
                target = output / name
                p.get_pixmap(dpi=dpi, clip=clip, alpha=False).save(target)
                records.append({
                    "pdf_page": i,
                    "side": side,
                    "printed_page_candidate": compute_candidate_label(i, side, eff_start, preset=preset, label_start=label_start),
                    "file": name,
                    "clip": list(clip),
                    "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                    "status": "REVIEW_REQUIRED",
                })
    (output / "segmentation.json").write_text(
        json.dumps(
            {
                "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
                "preset": preset,
                "gutter": gutter,
                "dpi": dpi,
                "pages": records,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    return records


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--start", type=int, default=None, help="1-based start PDF page (default: 1 or preset start)")
    p.add_argument("--end", type=int, default=None, help="1-based end PDF page (default: last page or preset end)")
    p.add_argument("--gutter", type=float, default=0.5)
    p.add_argument("--dpi", type=int, default=300)
    p.add_argument("--preset", choices=sorted(PRESETS), default=None, help="Optional edition preset (e.g. mln131-2026)")
    p.add_argument("--label-start", type=int, default=None, help="Optional starting printed page number for left side of --start")
    a = p.parse_args()
    split(a.source, a.output, start=a.start, end=a.end, gutter=a.gutter, dpi=a.dpi, preset=a.preset, label_start=a.label_start)


if __name__ == "__main__":
    main()
