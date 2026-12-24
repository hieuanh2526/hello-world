from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas


@pytest.fixture
def make_pdf(tmp_path):
    def _make(name: str, text: str, title: str, bookmark: str):
        base = tmp_path / f"{name}_base.pdf"
        c = canvas.Canvas(str(base))
        c.setTitle(title)
        c.drawString(72, 720, text)
        c.showPage(); c.save()

        reader = PdfReader(str(base))
        writer = PdfWriter()
        writer.add_page(reader.pages[0])
        writer.add_metadata({"/Title": title, "/Author": "Test Author"})
        writer.add_outline_item(bookmark, 0)
        out = tmp_path / f"{name}.pdf"
        with out.open("wb") as f:
            writer.write(f)
        return out
    return _make
