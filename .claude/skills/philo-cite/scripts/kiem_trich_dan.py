#!/usr/bin/env python3
"""Quét bản thảo triết học (.md, .txt, .docx) để tìm trích dẫn đáng ngờ.

Chỉ nhận mẫu chữ: không xác nhận nguồn tồn tại hay ủng hộ khẳng định.
Không dùng mạng. Mã thoát: 0 = không có cảnh báo, 1 = có, 2 = lỗi đọc tệp.
"""
import argparse
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
YEAR = r"(?:1[5-9]|20)\d{2}"
PENDING = re.compile(
    r"\[(?:CẦN NGUỒN|KIỂM TRA|TRÍCH DẪN|VERIFY|CITATION NEEDED|TODO)\b[^\]]*\]", re.I)
VOLUME = re.compile(r"\b(?:t\.|tập|vol\.)\s*\d+", re.I)
PAGE = re.compile(r"\b(?:tr\.|trang|pp?\.)\s*\d+", re.I)
COLLECTED = re.compile(r"toàn tập", re.I)
OWNERS = [("C.Mác và Ph.Ăngghen", r"Mác|Marx|Ăngghen|Engels"),
          ("V.I.Lênin", r"Lênin|Lenin"),
          ("Hồ Chí Minh", r"Hồ Chí Minh")]
QUOTE = re.compile(r"“([^”]+)”|\"([^\"]+)\"|«([^»]+)»")
# Dấu hiệu "có nguồn" trong cùng đoạn văn
SOURCED = re.compile(
    r"\[\^?[\w-]+(?:,\s*[^\]]*)?\]|\b(?:tr\.|trang|pp?\.|t\.)\s*\d|§\s*\d|\bA\d+/B\d+"
    r"|\b\d{1,4}[a-e]\d*\b|\([^)]*\b" + YEAR + r"\b[^)]*\)|[¹²³⁴-⁹]", re.I)
PAREN = re.compile(r"\(([^()]*\b" + YEAR + r"[a-z]?\b[^()]*)\)")
CITE = re.compile(
    r"(?:^|;)\s*(?:xem|see|dẫn theo|cf\.)?\s*([^\W\d_][^,;:\d]*?),?\s+(?:"
    + YEAR + r"\s*/\s*)?(" + YEAR + r")[a-z]?(?=\s*(?:[,;:]|$))", re.I)
INDIRECT = re.compile(r"\b(?:as cited in|cited in|qtd\. in|quoted in|dẫn theo|trích theo)\b", re.I)
REFS = re.compile(
    r"^\W*(?:[IVX\d]+\.\s*)?(?:danh mục\s+)?(?:tài liệu tham khảo|references|bibliography|works cited)\W*$",
    re.I)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def docx_paragraphs(path):
    out = []
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        for part, tag in (("word/document.xml", ""), ("word/footnotes.xml", "chú thích "),
                          ("word/endnotes.xml", "chú thích cuối ")):
            if part not in names:
                continue
            root = ET.fromstring(z.read(part))
            for i, p in enumerate(root.iter(W + "p"), 1):
                buf = []
                for el in p.iter():
                    if el.tag == W + "t":
                        buf.append(el.text or "")
                    elif el.tag in (W + "tab", W + "br"):
                        buf.append(" ")
                    elif el.tag in (W + "footnoteReference", W + "endnoteReference"):
                        buf.append("[^%s]" % el.get(W + "id"))
                if "".join(buf).strip():
                    out.append((f"{tag}đoạn {i}", nfc("".join(buf)), bool(tag)))
    return out


def text_paragraphs(path):
    """Gộp các dòng liền nhau thành đoạn; tiêu đề và mục danh sách đứng riêng."""
    out, buf, start = [], [], 0

    def flush():
        if buf:
            out.append((f"dòng {start}", " ".join(buf), bool(re.match(r"\[\^", buf[0]))))
            buf.clear()

    for n, line in enumerate(nfc(path.read_text(encoding="utf-8-sig")).splitlines(), 1):
        s = line.strip()
        if not s:
            flush()
            continue
        alone = bool(re.match(r"#|[-*+]\s|\d+[.)]\s|\[\^?[\w-]+\]:?\s", s)) or bool(REFS.match(s))
        if alone:
            flush()
        if not buf:
            start = n
        buf.append(s)
        if s.startswith("#") or REFS.match(s):
            flush()
    flush()
    return out


def split_refs(paras):
    """Tách danh mục tài liệu; chú thích chân trang luôn thuộc thân bài."""
    idx = [i for i, (_, t, note) in enumerate(paras) if not note and REFS.match(t)]
    if not idx:
        return paras, None
    k = idx[-1]
    body = paras[:k] + [p for p in paras[k + 1:] if p[2]]
    return body, [p for p in paras[k + 1:] if not p[2]]


def short(s, n=90):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def check(paras, min_quote=12):
    found = []
    body, refs = split_refs(paras)
    editions = defaultdict(lambda: defaultdict(list))
    styles = defaultdict(lambda: defaultdict(list))

    for where, text, _ in paras:
        for m in PENDING.finditer(text):
            found.append(("Dấu chờ còn sót", where, short(m.group())))

    for where, text, _ in body:
        clean = PENDING.sub("", text)
        # Mỗi lần nhắc "Toàn tập" được xét đến lần nhắc kế tiếp
        marks = [m.start() for m in COLLECTED.finditer(clean)]
        for a, b in zip(marks, marks[1:] + [len(clean)]):
            seg = clean[a:b]
            years = re.findall(r"\b" + YEAR + r"\b", seg)
            has = {"tập": VOLUME.search(seg), "trang": PAGE.search(seg), "năm": years}
            # Chỉ nhắc tên bộ sách, không phải trích dẫn
            if not any(has.values()):
                continue
            lack = [k for k, v in has.items() if not v]
            if lack:
                found.append(("Toàn tập thiếu " + ", ".join(lack), where,
                              short(clean[max(0, a - 25):b])))
            before = clean[max(0, a - 60):a]
            pos = [(max(m.start() for m in re.finditer(p, before)), name)
                   for name, p in OWNERS if re.search(p, before)]
            if years and pos:
                editions[max(pos)[1]][years[0]].append(where)
        for key, variants in (("trang", {"tr.12": r"\btr\.\d", "tr. 12": r"\btr\.\s+\d"}),
                              ("tập", {"t.3": r"\bt\.\d", "t. 3": r"\bt\.\s+\d",
                                       "tập 3": r"\btập\s+\d"})):
            for label, pat in variants.items():
                if re.search(pat, clean):
                    styles[key][label].append(where)
        for m in QUOTE.finditer(clean):
            q = next(g for g in m.groups() if g)
            if len(q.split()) >= min_quote and not SOURCED.search(clean.replace(m.group(), " ")):
                found.append(("Câu trích chưa thấy nguồn", where, short(q)))
        for p in PAREN.finditer(clean):
            if INDIRECT.search(p.group(1)):
                found.append(("Dẫn qua nguồn trung gian", where, f"({short(p.group(1))})"))
        if refs:
            for p in PAREN.finditer(clean):
                # Nguồn gốc của trích dẫn gián tiếp không cần có trong danh mục
                m = INDIRECT.search(p.group(1))
                cited = p.group(1)[m.end():] if m else p.group(1)
                for name, year in CITE.findall(cited):
                    first = re.split(r"\s+(?:và|and|&|et al|cộng sự)\b|,", name.strip())[0]
                    words = re.findall(r"[^\W\d_]{2,}", first)
                    if not words or not name.strip()[0].isupper():
                        continue
                    if not any(year in r[1] and all(
                            re.search(r"\b" + re.escape(w) + r"\b", r[1], re.I) for w in words)
                            for r in refs):
                        found.append(("Không thấy trong danh mục", where, f"({name.strip()}, {year})"))

    for owner, years in editions.items():
        if len(years) > 1:
            found.append(("Nhiều năm xuất bản cho một bộ Toàn tập", "toàn bài",
                          f"{owner}: " + "; ".join(f"{y} ({v[0]})" for y, v in sorted(years.items()))))
    for key, variants in styles.items():
        if len(variants) > 1:
            found.append((f"Cách viết số {key} không thống nhất", "toàn bài",
                          "; ".join(f"'{k}': {len(v)} đoạn, đầu tiên ở {v[0]}"
                                    for k, v in variants.items())))
    return found, refs is not None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tep", type=Path)
    ap.add_argument("--min-quote", type=int, default=12,
                    help="số tiếng tối thiểu để coi là câu trích dài (mặc định 12)")
    a = ap.parse_args()
    try:
        suffix = a.tep.suffix.lower()
        if suffix == ".docx":
            paras = docx_paragraphs(a.tep)
        elif suffix in (".md", ".txt"):
            paras = text_paragraphs(a.tep)
        else:
            raise ValueError("chỉ nhận .md, .txt, .docx")
    except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as e:
        print(f"Không đọc được {a.tep}: {e}", file=sys.stderr)
        return 2
    found, has_refs = check(paras, a.min_quote)
    groups = defaultdict(list)
    for kind, where, detail in found:
        groups[kind].append((where, detail))
    print(f"{a.tep.name}: {len(paras)} đoạn, {len(found)} cảnh báo")
    for kind, items in groups.items():
        print(f"\n## {kind} ({len(items)})")
        for where, detail in items:
            print(f"- {where}: {detail}")
    if not has_refs:
        print("\nKhông thấy mục 'Tài liệu tham khảo' nên chưa đối chiếu (Tác giả, năm).")
    print("\nCảnh báo dựa trên mẫu chữ. Script không kiểm tra nguồn có thật hay có đúng nội dung.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
