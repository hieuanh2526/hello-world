#!/usr/bin/env python3
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from pypdf import PdfReader


def page_signature(page):
    h = hashlib.sha256()
    text = (page.extract_text() or "").strip().encode("utf-8", errors="replace")
    h.update(text)
    h.update(f"|{float(page.mediabox.width):.4f}|{float(page.mediabox.height):.4f}|{page.rotation or 0}".encode())
    try:
        contents = page.get_contents()
        if contents is not None:
            h.update(contents.get_data())
    except Exception:
        pass
    try:
        resources = page.get("/Resources") or {}
        xobj = resources.get("/XObject") if hasattr(resources, "get") else None
        if xobj:
            for name in sorted(xobj.keys(), key=str):
                try:
                    obj = xobj[name].get_object()
                    if hasattr(obj, "get_data"):
                        h.update(str(name).encode())
                        h.update(obj.get_data())
                except Exception:
                    continue
    except Exception:
        pass
    return h.hexdigest()


def flatten_outline(items, depth=0):
    count = 0
    for item in items or []:
        if isinstance(item, list):
            count += flatten_outline(item, depth + 1)
        else:
            count += 1
    return count


def audit(path: Path):
    r = PdfReader(str(path))
    empty, lengths, geometry, rotations = [], [], [], []
    sigs = defaultdict(list)
    for i, p in enumerate(r.pages, 1):
        txt = (p.extract_text() or "").strip()
        lengths.append(len(txt))
        if not txt:
            empty.append(i)
        geometry.append((round(float(p.mediabox.width), 2), round(float(p.mediabox.height), 2)))
        rotations.append(int(p.rotation or 0))
        sigs[page_signature(p)].append(i)
    duplicates = [pages for pages in sigs.values() if len(pages) > 1]
    try:
        outlines = flatten_outline(r.outline)
    except Exception:
        outlines = 0
    metadata = {str(k): str(v) for k, v in (r.metadata or {}).items()}
    return {
        "file": str(path),
        "pages": len(r.pages),
        "empty_text_pages": empty,
        "min_text_chars": min(lengths) if lengths else 0,
        "max_text_chars": max(lengths) if lengths else 0,
        "duplicate_page_groups": duplicates,
        "unique_page_geometries": sorted({f"{w}x{h}" for w, h in geometry}),
        "rotations_present": sorted(set(rotations)),
        "outline_item_count": outlines,
        "metadata": metadata,
        "has_page_labels": bool(getattr(r, "page_labels", None)),
    }


def main():
    ap = argparse.ArgumentParser(description="Audit structural PDF integrity.")
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args()
    result = audit(args.pdf)
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for k, v in result.items():
            print(f"{k}: {v}")
    if result["duplicate_page_groups"]:
        raise SystemExit(3)


if __name__ == "__main__":
    main()
