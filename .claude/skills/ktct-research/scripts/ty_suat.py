#!/usr/bin/env python3
"""Tính m', c/v và tỷ suất lợi nhuận từ số liệu ngành, theo nhiều phương án ánh xạ.

Bản rút gọn, theo giá cả. Đọc references/do-luong.md trước khi dùng kết quả.
"""
import argparse
import csv
import math
import sys
from collections import defaultdict

BAT_BUOC = ["nganh", "vai_tro", "gtgt", "khau_hao", "trung_gian", "thu_nhap_ld"]
TUY_CHON = ["hon_hop", "cong_ngam", "von"]
VAI_TRO = {"sx", "tm", "khac"}
MAU = """nam,nganh,vai_tro,gtgt,khau_hao,trung_gian,thu_nhap_ld,hon_hop,von
2020,Vi du che bien,sx,100,10,200,45,15,300
2020,Vi du thuong mai,tm,40,4,20,15,12,60
2020,Vi du tai chinh,khac,20,2,8,9,0,30
"""
HUONG_DAN = """# vai_tro: sx = sản xuất, tm = thương mại, khac = tài chính, bất động sản, nhà nước...
# gtgt: giá trị gia tăng GỘP (gồm khấu hao). hon_hop: thu nhập hỗn hợp, nằm trong gtgt.
# cong_ngam (tùy chọn): tiền công ngầm đã tự tính; có cột này thì bỏ qua tỷ lệ 0, 2/3, 1.
# von (tùy chọn): tồn lượng vốn cố định. nam (tùy chọn). Các số cùng đơn vị, giá hiện hành.
# Số trong mẫu là số giả."""


def doc(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        cot = rd.fieldnames or []
        thieu = [c for c in BAT_BUOC if c not in cot]
        if thieu:
            raise ValueError("thiếu cột: " + ", ".join(thieu))
        rows = []
        for i, r in enumerate(rd, 2):
            d = {"nam": (r.get("nam") or "-").strip(), "nganh": r["nganh"],
                 "vai_tro": (r["vai_tro"] or "").strip().lower()}
            if d["vai_tro"] not in VAI_TRO:
                raise ValueError(f"dòng {i}: vai_tro phải là sx, tm hoặc khac")
            for c in BAT_BUOC[2:] + [c for c in TUY_CHON if c in cot]:
                try:
                    d[c] = float(r[c])
                except (TypeError, ValueError):
                    raise ValueError(f"dòng {i}: cột {c} trống hoặc không phải số "
                                     "(ghi 0 nếu đúng là bằng 0)") from None
                if not math.isfinite(d[c]) or d[c] < 0:
                    raise ValueError(f"dòng {i}: cột {c} phải là số không âm")
            if d["khau_hao"] > d["gtgt"]:
                raise ValueError(f"dòng {i}: khấu hao lớn hơn giá trị gia tăng gộp")
            if d.get("cong_ngam", 0) > d.get("hon_hop", math.inf):
                raise ValueError(f"dòng {i}: cong_ngam lớn hơn hon_hop")
            rows.append(d)
    if not rows:
        raise ValueError("không có dòng số liệu")
    return rows


def tinh(rows, ranh_gioi, alpha):
    """alpha: tỷ lệ thu nhập hỗn hợp coi là tiền công; None = dùng cột cong_ngam."""
    tao_v = rows if ranh_gioi == "rộng" else [r for r in rows if r["vai_tro"] == "sx"]
    pham_vi = rows if ranh_gioi == "rộng" else [r for r in rows if r["vai_tro"] != "khac"]
    v = sum(r["thu_nhap_ld"] + (r["cong_ngam"] if alpha is None else alpha * r.get("hon_hop", 0))
            for r in tao_v)
    m = sum(r["gtgt"] - r["khau_hao"] for r in pham_vi) - v
    c = sum(r["trung_gian"] + r["khau_hao"] for r in tao_v)
    k = sum(r["von"] for r in pham_vi) if all("von" in r for r in rows) else 0
    return {"v": v, "m": m, "m_phay": m / v if v else None, "c_v": c / v if v else None,
            "tren_chi_phi": m / (c + v) if c + v else None, "m_K": m / k if k else None}


def phuong_an(rows):
    if all("cong_ngam" in r for r in rows):
        muc = [("tự nhập", None)]
    elif any(r.get("hon_hop", 0) for r in rows):
        muc = [("0", 0.0), ("2/3", 2 / 3), ("1", 1.0)]
    else:
        muc = [("không có", 0.0)]
    return [(g, ten, tinh(rows, g, a)) for g in ("rộng", "hẹp") for ten, a in muc]


def pt(x):
    return "–" if x is None else f"{100 * x:.1f}%"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--mau", action="store_true", help="in tệp CSV mẫu")
    a = ap.parse_args()
    if a.mau:
        print(MAU, end="")
        print(HUONG_DAN, file=sys.stderr)
        return 0
    if not a.csv:
        ap.error("cần tệp CSV, hoặc --mau")
    try:
        rows = doc(a.csv)
    except (OSError, ValueError, csv.Error) as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2
    theo_nam = defaultdict(list)
    for r in rows:
        theo_nam[r["nam"]].append(r)
    print("| Năm | Ranh giới | Hỗn hợp → công | v | m | m′ | c/v (dòng) | m/(c+v) | m/K |")
    print("|---|---|---|---|---|---|---|---|---|")
    am = False
    for nam in sorted(theo_nam):
        for g, ten, k in phuong_an(theo_nam[nam]):
            am |= k["m"] < 0
            cv = "–" if k["c_v"] is None else f"{k['c_v']:.2f}"
            print(f"| {nam} | {g} | {ten} | {k['v']:.4g} | {k['m']:.4g} | {pt(k['m_phay'])} "
                  f"| {cv} | {pt(k['tren_chi_phi'])} | {pt(k['m_K'])} |")
    print("\nm/(c+v) là tỷ suất trên chi phí, không phải p′. m/K thiếu tư bản lưu động ứng trước.")
    if not any("hon_hop" in r or "cong_ngam" in r for r in rows):
        print("CẢNH BÁO: không có cột hon_hop. Nếu thu nhập của hộ đang nằm trong thặng dư, m′ bị thổi phồng.")
    if am:
        print("CẢNH BÁO: có m âm; kiểm tra đơn vị, thu nhập hỗn hợp và khấu hao.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
