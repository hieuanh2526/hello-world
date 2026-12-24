from PIL import Image
from pypdf import PdfReader
from scripts.build_facsimile_master import build


def test_facsimile_accepts_pdf_and_image(tmp_path, make_pdf):
    p = make_pdf("one", "PDF source", "Source", "Bookmark")
    img = tmp_path / "page2.png"
    Image.new("RGB", (600, 900), "white").save(img, dpi=(300, 300))
    out = tmp_path / "facsimile.pdf"
    assert build(out, [p, img]) == 2
    r = PdfReader(str(out))
    assert len(r.pages) == 2
    assert r.metadata.title == "Source"


def test_facsimile_exif_orientation_transposed(tmp_path):
    # Save a landscape 900x600 image with EXIF Orientation=6 (Rotate 90 CW)
    # Expected PDF page after exif_transpose is portrait (600x900 px at 300 dpi -> 144x216 pt)
    img = tmp_path / "rotated.jpg"
    im = Image.new("RGB", (900, 600), "white")
    exif = im.getexif()
    exif[274] = 6  # Orientation tag: Rotate 90 CW
    im.save(img, format="JPEG", exif=exif, dpi=(300, 300))

    out = tmp_path / "facsimile_exif.pdf"
    assert build(out, [img], default_dpi=300.0) == 1
    r = PdfReader(str(out))
    w = float(r.pages[0].mediabox.width)
    h = float(r.pages[0].mediabox.height)
    assert round(w, 1) == 144.0
    assert round(h, 1) == 216.0
