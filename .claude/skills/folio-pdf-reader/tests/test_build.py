import contextlib, io, json, sys, tempfile, unittest, zipfile
from pathlib import Path
from xml.dom.minidom import parseString

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_reader_edition as b

PAGES = {
    "0001_L": "<!-- source-page: 1L | trang in: 1 -->\n\n# Chương 1. Mở đầu\n\n## A. Mục\n\nMột câu **đậm** bị cắt¹ giữa\n\n---\n\n> 1. Chú thích một.\n",
    "0001_R": "<!-- source-page: 1R | trang in: 2 -->\n\nhai trang.² thêm⁴ <!-- ghi chú ẩn -->\n\n- ý một\n- ý hai\n\n---\n\n> 2, 4. Chú thích hai.\n> 3. Chú thích không có dấu gọi.\n",
}

class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pkg = Path(self.tmp.name) / "pkg"
        (self.pkg / "pages").mkdir(parents=True)
        for n, t in PAGES.items():
            (self.pkg / "pages" / f"{n}.md").write_text(t, encoding="utf-8")
        self.out = Path(self.tmp.name) / "out"

    def run_build(self, *extra):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            b.main([str(self.pkg), "-o", str(self.out), "--title", "Sách thử", *extra])
        return json.loads(buf.getvalue())

    def test_epub(self):
        report = self.run_build()
        self.assertEqual((report["notes"], report["printed_page_marks"], len(report["warnings"])), (3, 2, 1))

        with zipfile.ZipFile(report["epub"]) as z:
            self.assertEqual(z.infolist()[0].filename, "mimetype")
            for n in z.namelist():
                if n.endswith((".xhtml", ".opf", ".xml")):
                    parseString(z.read(n))
            opf, nav = z.read("OEBPS/content.opf").decode(), z.read("OEBPS/nav.xhtml").decode()
            ch = z.read("OEBPS/c00.xhtml").decode()
        self.assertIn("<dc:language>vi</dc:language>", opf)
        self.assertIn("Chương 1. Mở đầu", nav)
        self.assertIn('epub:type="page-list"', nav)
        self.assertEqual(ch.count('epub:type="noteref"'), 3)
        self.assertEqual(ch.count('epub:type="footnote"'), 3)
        self.assertIn("giữa <span epub:type=\"pagebreak\"", ch)  # paragraph joined across the page turn
        self.assertNotIn("ghi chú ẩn", ch)

    def test_txt_and_visible_marks(self):
        report = self.run_build("--page-marks", "visible")
        text = Path(report["txt"]).read_text(encoding="utf-8")
        for want in ("[tr. 1] Chương 1. Mở đầu", "Một câu đậm bị cắt[1] giữa [tr. 2] hai trang.[2] thêm[4]", "[3] Chú thích không có dấu gọi."):
            self.assertIn(want, text)
        with zipfile.ZipFile(report["epub"]) as z:
            ch = z.read("OEBPS/c00.xhtml").decode()
        self.assertIn("[tr. 2]", ch)
        self.assertNotIn("tr. 1]", ch[ch.index("<h1"):ch.index("</h1>")])
        self.assertIn('<span id="page1" class="pagemark">[tr. 1] </span>Một câu', ch)

    def test_gates(self):
        (self.pkg / "findings.json").write_text('[{"status": "open"}]', encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.run_build()
        (self.pkg / "findings.json").write_text("[]", encoding="utf-8")
        (self.pkg / "pages" / "0002_L.md").write_text("Chữ ⟦UNCERTAIN: x⟧", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.run_build()

if __name__ == "__main__":
    unittest.main()
