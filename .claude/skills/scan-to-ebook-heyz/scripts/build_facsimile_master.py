#!/usr/bin/env python3
"""Build a Facsimile Master from PDF and/or image source assets.

PDF pages are appended without rasterizing/re-typesetting. Image files are
EXIF-transposed when orientation metadata is present and placed on a PDF page
using their physical size inferred from embedded DPI (default 300).
"""
import argparse
import os
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from pypdf import PdfReader, PdfWriter
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp"}


def image_to_pdf_bytes(path: Path, default_dpi: float = 300.0) -> bytes:
    with Image.open(path) as raw:
        dpi = raw.info.get("dpi", (default_dpi, default_dpi))
        try:
            dx, dy = float(dpi[0]), float(dpi[1])
            if dx <= 0 or dy <= 0:
                raise ValueError
        except Exception:
            dx = dy = default_dpi
        im = ImageOps.exif_transpose(raw)
        width_px, height_px = im.size
        width_pt = width_px / dx * 72.0
        height_pt = height_px / dy * 72.0
        if im.mode not in ("RGB", "RGBA", "L", "LA"):
            im = im.convert("RGB")
        img_reader = ImageReader(im)
        buf = BytesIO()
        c = canvas.Canvas(buf, pagesize=(width_pt, height_pt))
        c.drawImage(img_reader, 0, 0, width=width_pt, height=height_pt, preserveAspectRatio=True, mask='auto')
        c.showPage()
        c.save()
    return buf.getvalue()


def build(output: Path, inputs: list[Path], default_dpi: float = 300.0) -> int:
    writer = PdfWriter()
    first_pdf_metadata = None
    for path in inputs:
        ext = path.suffix.lower()
        if ext == ".pdf":
            reader = PdfReader(str(path))
            if first_pdf_metadata is None and reader.metadata:
                first_pdf_metadata = {k: str(v) for k, v in reader.metadata.items() if v is not None}
            writer.append(reader, import_outline=True)
        elif ext in IMAGE_EXTS:
            reader = PdfReader(BytesIO(image_to_pdf_bytes(path, default_dpi)))
            writer.add_page(reader.pages[0])
        else:
            raise ValueError(f"Unsupported source asset: {path}")
    if first_pdf_metadata:
        writer.add_metadata(first_pdf_metadata)
    writer.add_metadata({"/Producer": "scan-to-ebook-heyz v2.0.0 Facsimile Master"})
    output.parent.mkdir(parents=True, exist_ok=True)
    tmp = output.with_suffix(output.suffix + ".tmp")
    with tmp.open("wb") as f:
        writer.write(f)
    os.replace(tmp, output)
    return len(writer.pages)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("inputs", nargs="+", type=Path)
    ap.add_argument("--default-dpi", type=float, default=300.0)
    args = ap.parse_args()
    n = build(args.output, args.inputs, args.default_dpi)
    print(f"PASS facsimile master -> {args.output}; pages={n}")


if __name__ == "__main__":
    main()
