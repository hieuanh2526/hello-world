"""Chạy: python3 -m unittest discover -s .claude/skills/philo-cite/tests

Mọi trích dẫn dưới đây là dữ liệu giả để thử script.
"""
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import kiem_trich_dan as k  # noqa: E402

LONG = "một hai ba bốn năm sáu bảy tám chín mười mười một mười hai mười ba"


def kinds(text):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.md"
        p.write_text(text, encoding="utf-8")
        return [f[0] for f in k.check(k.text_paragraphs(p))[0]]


class T(unittest.TestCase):
    def test_sach(self):
        self.assertEqual(kinds(
            f"Tác giả viết: “{LONG}” (Trần Văn B, 2019, tr. 5).\n\n"
            "## Tài liệu tham khảo\n\nTrần Văn B (2019). Sách giả. Nxb. X."), [])

    def test_toan_tap(self):
        self.assertEqual(kinds("C.Mác và Ph.Ăngghen: Toàn tập, t.1, Nxb. X, 1995, tr.2."), [])
        self.assertEqual(kinds("V.I.Lênin: Toàn tập, t.1, Nxb. X, 1980."), ["Toàn tập thiếu trang"])
        self.assertEqual(kinds("Bộ Toàn tập là nguồn chính của bài."), [])

    def test_tron_an_ban(self):
        self.assertIn("Nhiều năm xuất bản cho một bộ Toàn tập", kinds(
            "Hồ Chí Minh: Toàn tập, t.1, Nxb. X, 2000, tr.2.\n\n"
            "Hồ Chí Minh: Toàn tập, t.1, Nxb. X, 2011, tr.3."))
        self.assertEqual(kinds(
            "V.I.Lênin: Toàn tập, t.1, Nxb. X, 1980, tr.2; Hồ Chí Minh: Toàn tập, t.1, Nxb. X, 2011, tr.3."), [])

    def test_cau_trich(self):
        self.assertEqual(kinds(f"Ông nói “{LONG}”."), ["Câu trích chưa thấy nguồn"])
        self.assertEqual(kinds(f"Ông nói “{LONG}”.[^1]"), [])
        self.assertEqual(kinds(f"Platon viết “{LONG}” (514a)."), [])
        self.assertEqual(kinds("Khái niệm “tha hóa” rất rộng."), [])

    def test_danh_muc(self):
        t = "Xem (Lê C, 2001; Kant, 1781/1998, tr. 3).\n\nTài liệu tham khảo\n\nKant, I. (1998). Sách."
        self.assertEqual(kinds(t.replace("Lê C", "Lê Cường")), ["Không thấy trong danh mục"])
        self.assertEqual(kinds("Sự kiện (tháng 5 năm 1968) lớn.\n\nReferences\n\nX (2000)."), [])

    def test_gian_tiep(self):
        t = "Có người nghĩ vậy (Hall and Johnson 1998, as cited in Kant 1998).\n\nReferences\n\nKant, I. (1998). X."
        self.assertEqual(kinds(t), ["Dẫn qua nguồn trung gian"])
        self.assertEqual(kinds(t.replace("in Kant", "in Hume")),
                         ["Dẫn qua nguồn trung gian", "Không thấy trong danh mục"])

    def test_dau_cho_va_kieu(self):
        self.assertEqual(kinds("Theo ông [CẦN NGUỒN: về tự do]."), ["Dấu chờ còn sót"])
        self.assertEqual(kinds("A, tr.1.\n\nB, tr. 2."), ["Cách viết số trang không thống nhất"])

    def test_docx(self):
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.docx"
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("word/document.xml",
                           f'<w:document {ns}><w:body><w:p><w:r><w:t>“{LONG}”</w:t></w:r>'
                           '<w:r><w:footnoteReference w:id="1"/></w:r></w:p>'
                           '<w:p><w:r><w:t>Tài liệu tham khảo</w:t></w:r></w:p></w:body></w:document>')
                z.writestr("word/footnotes.xml",
                           f'<w:footnotes {ns}><w:footnote w:id="1"><w:p><w:r><w:t>'
                           'V.I.Lênin: Toàn tập, t.1, 1980.</w:t></w:r></w:p></w:footnote></w:footnotes>')
            self.assertEqual([f[0] for f in k.check(k.docx_paragraphs(p))[0]], ["Toàn tập thiếu trang"])


if __name__ == "__main__":
    unittest.main()
