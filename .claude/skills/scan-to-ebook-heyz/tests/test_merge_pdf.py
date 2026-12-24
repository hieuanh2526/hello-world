from pypdf import PdfReader
from scripts.merge_pdf_batches import merge


def count_outline(items):
    n = 0
    for x in items:
        n += count_outline(x) if isinstance(x, list) else 1
    return n


def test_merge_preserves_outline_and_metadata(tmp_path, make_pdf):
    p1 = make_pdf("one", "Page One", "Input 1", "Bookmark 1")
    p2 = make_pdf("two", "Page Two", "Input 2", "Bookmark 2")
    out = tmp_path / "merged.pdf"
    assert merge(out, [p1, p2]) == 2
    r = PdfReader(str(out))
    assert len(r.pages) == 2
    assert r.metadata.title == "Input 1"
    assert count_outline(r.outline) >= 2
