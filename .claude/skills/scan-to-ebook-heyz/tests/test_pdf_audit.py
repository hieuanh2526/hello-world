from pypdf import PdfReader, PdfWriter
from scripts.pdf_integrity_audit import audit


def test_duplicate_detection(tmp_path, make_pdf):
    src = make_pdf("src", "Same page", "Dup", "B")
    r = PdfReader(str(src))
    w = PdfWriter(); w.add_page(r.pages[0]); w.add_page(r.pages[0])
    out = tmp_path / "dup.pdf"
    with out.open("wb") as f: w.write(f)
    result = audit(out)
    assert result["duplicate_page_groups"] == [[1, 2]]
