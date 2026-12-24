import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

S = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(S))
import ty_suat as t


def tep(noi_dung):
    f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    f.write(noi_dung)
    f.close()
    return f.name


class Test(unittest.TestCase):
    def setUp(self):
        self.rows = t.doc(tep(t.MAU))

    def test_rong_tinh_tay(self):
        # Giá trị mới = 160 - 16 = 144; v = 45 + 15 + 9 = 69; c = 228 + 16 = 244
        k = t.tinh(self.rows, "rộng", 0)
        self.assertAlmostEqual(k["m"], 75)
        self.assertAlmostEqual(k["m_phay"], 75 / 69)
        self.assertAlmostEqual(k["c_v"], 244 / 69)
        self.assertAlmostEqual(k["m_K"], 75 / 390)

    def test_hep_tinh_tay(self):
        # Giá trị mới = 90 + 36 = 126; v = 45 + 15 = 60 (chỉ ngành sx)
        k = t.tinh(self.rows, "hẹp", 1)
        self.assertAlmostEqual(k["v"], 60)
        self.assertAlmostEqual(k["m"], 66)
        self.assertAlmostEqual(k["m_K"], 66 / 360)

    def test_dong_nhat_thuc(self):
        for _, _, k in t.phuong_an(self.rows):
            self.assertAlmostEqual(k["tren_chi_phi"], k["m_phay"] / (1 + k["c_v"]))

    def test_quy_cong_nhieu_hon_thi_m_phay_giam(self):
        x = [t.tinh(self.rows, "rộng", a)["m_phay"] for a in (0, 2 / 3, 1)]
        self.assertTrue(x[0] > x[1] > x[2])

    def test_tu_choi_so_lieu_hong(self):
        for cu, moi in (("45,15", ",15"), (",sx,", ",abc,"), ("100,10", "100,110"),
                        ("100,10", "nan,10"), ("gtgt", "x")):
            with self.assertRaises(ValueError):
                t.doc(tep(t.MAU.replace(cu, moi, 1)))

    def test_cong_ngam(self):
        rows = [dict(r, cong_ngam=5) for r in self.rows]
        pa = t.phuong_an(rows)
        self.assertEqual(len(pa), 2)
        self.assertAlmostEqual(pa[0][2]["v"], 69 + 15)

    def test_canh_bao_thieu_hon_hop(self):
        f = tep("nganh,vai_tro,gtgt,khau_hao,trung_gian,thu_nhap_ld\nA,sx,10,1,5,4\n")
        r = subprocess.run([sys.executable, str(S / "ty_suat.py"), f], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("CẢNH BÁO: không có cột hon_hop", r.stdout)


if __name__ == "__main__":
    unittest.main()
