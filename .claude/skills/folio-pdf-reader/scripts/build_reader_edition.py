#!/usr/bin/env python3
"""Build an EPUB 3 and/or plain-text reading edition from a scan-to-ebook Markdown package.

Input: <package>/pages/*.md (sorted by name) and, if present, <package>/findings.json.
Standard library only. The output is a DRAFT reading copy, never a certification.
"""
import argparse, hashlib, html, json, re, sys, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path

SUPS = "⁰¹²³⁴⁵⁶⁷⁸⁹"
SUP_RE = re.compile(f"[{SUPS}]+|\\[\\^([^\\]\\s]+)\\]")
UNCERTAIN = ("⟦UNCERTAIN", "[UNCLEAR")
SENTENCE_END = tuple('.:?!;”"…)') + tuple(SUPS)

# Six layout presets named after Folio's six styles. The CSS is this skill's own, for readers
# that honour EPUB CSS. Folio takes only part of it (alignment, for one): pick its style with its Type button.
STYLES = {
    "novel":   dict(font="serif", size="1em", lead="1.35", indent="1.4em", gap="0", align="justify", head="center", hstyle="italic"),
    "essay":   dict(font="serif", size="1em", lead="1.55", indent="1.3em", gap="0", align="justify", head="left", hstyle="normal"),
    "modern":  dict(font="sans-serif", size="0.95em", lead="1.6", indent="0", gap="0.7em", align="left", head="left", hstyle="normal"),
    "classic": dict(font="serif", size="0.95em", lead="1.5", indent="1.5em", gap="0", align="justify", head="center", hstyle="normal"),
    "study":   dict(font="serif", size="1em", lead="1.4", indent="1.2em", gap="0.3em", align="justify", head="left", hstyle="normal"),
    "antique": dict(font="serif", size="1.05em", lead="1.25", indent="1.7em", gap="0", align="justify", head="center", hstyle="normal"),
}

def css(name):
    s = STYLES[name]
    return f"""body{{font-family:{s['font']};font-size:{s['size']};line-height:{s['lead']};margin:0 5%}}
p{{margin:0 0 {s['gap']};text-indent:{s['indent']};text-align:{s['align']}}}
h1,h2,h3{{text-align:{s['head']};font-style:{s['hstyle']};line-height:1.25;margin:1.4em 0 .8em}}
h4,h5{{margin:1em 0 .4em}}
aside p{{text-indent:0}}
aside{{font-size:.85em}}
table{{border-collapse:collapse}}td,th{{border:1px solid;padding:.2em .4em}}
.pagemark{{font-size:.75em;color:#777}}
"""

def parse_pages(pkg):
    """Yield (label, body) per logical page. label is the printed page number or None."""
    files = sorted((pkg / "pages").glob("*.md"))
    if not files:
        sys.exit(f"error: no Markdown pages in {pkg / 'pages'}")
    for f in files:
        text = f.read_text(encoding="utf-8")
        for seg in re.split(r"(?m)^(?=<!--\s*source-page:)", text):
            if not seg.strip():
                continue
            head = re.match(r"<!--\s*source-page:[^>]*?-->", seg)
            label = None
            if head:
                m = re.search(r"trang in:\s*([0-9ivxlcIVXLC]+)\s*(?:\||-->)", head[0])
                label = m[1] if m else None
            yield label, re.sub(r"<!--.*?-->", "", seg, flags=re.S).strip()

def split_notes(body, page):
    """Split a page into main text and {marker: note text}."""
    notes = {}
    m = re.search(r"(?m)^---[ \t]*\n(?=(?:\s|---)*>)", body)
    main, foot = (body[:m.start()], body[m.end():]) if m else (body, "")
    last = None
    for line in foot.split("\n"):
        line = re.sub(r"^\s*>\s?", "", line).strip()
        if not line or line == "---":
            continue
        n = re.match(r"(\d{1,3}(?:\s*,\s*\d{1,3})*)\.\s+(.*)", line)
        if n:
            last = ", ".join(re.findall(r"\d+", n[1]))   # "1, 2." is one note with two markers
            notes[last] = n[2]
        elif last:
            notes[last] += " " + line
        else:
            sys.exit(f"error: page {page}: footnote text without a number: {line[:60]!r}")
    def define(d):
        notes[d[1]] = d[2].strip()
        return ""
    main = re.sub(r"(?m)^\[\^([^\]\s]+)\]:\s*(.*)$", define, main)
    return main.strip(), notes

def marker_key(m):
    return m[1] if m[1] else "".join(str(SUPS.index(c)) for c in m[0])

def build_model(pkg):
    """Return (chapters, notes, warnings). A chapter is {'title', 'blocks', 'notes'}."""
    chapters = [{"title": None, "blocks": [], "notes": []}]
    notes, warnings, pending = {}, [], None
    for pageno, (label, body) in enumerate(parse_pages(pkg), 1):
        if label:
            pending = label
        main, foot = split_notes(body, label or pageno)
        used = set()
        def call(m):
            key = m_no = marker_key(m)
            key = next((k for k in foot if key in k.split(", ")), key)
            if key not in foot:
                return m[0]
            used.add(key)
            nid = "n%d-%s" % (pageno, key.replace(", ", "_"))
            if nid not in notes:
                notes[nid] = (key, foot[key])
                chapters[-1]["notes"].append(nid)
            return f"\x02{nid}:{m_no}\x02"
        for i, block in enumerate(b.strip() for b in re.split(r"\n\s*\n", main) if b.strip()):
            h = re.match(r"(#{1,6})\s+(.*)$", block.split("\n")[0])
            if h:
                level = len(h[1])
                if level == 1:
                    chapters.append({"title": None, "blocks": [], "notes": []})
                ch = chapters[-1]
                title = SUP_RE.sub(call, h[2])
                if level == 1:
                    ch["title"] = re.sub("\x02[^\x02]*\x02|\\*", "", title)
                ch["blocks"].append({"k": "h", "level": level, "text": title, "page": pending})
                pending = None
                block = block.partition("\n")[2].strip()
                if not block:
                    continue
            ch = chapters[-1]
            prev = ch["blocks"][-1] if ch["blocks"] else None
            block = SUP_RE.sub(call, block)
            lines = block.split("\n")
            if all(re.match(r"[-*+] ", x) for x in lines):
                ch["blocks"].append({"k": "ul", "items": [x[2:] for x in lines], "page": pending})
            elif len(lines) > 1 and all(x.startswith("|") for x in lines):
                rows = [[c.strip() for c in x.strip("|").split("|")] for x in lines if not re.fullmatch(r"[|\s:-]+", x)]
                ch["blocks"].append({"k": "table", "rows": rows, "page": pending})
            else:
                text = " ".join(x.strip() for x in lines)
                # A paragraph cut by a page turn: the previous one has no closing mark and this one starts in lower case.
                if (i == 0 and prev and prev["k"] == "p" and text[:1].islower()
                        and not re.sub("\x02[^\x02]*\x02|[*]", "", prev["text"]).rstrip().endswith(SENTENCE_END)):
                    mark = f"\x03{pending}\x03" if pending else ""
                    prev["text"] += " " + mark + text
                else:
                    ch["blocks"].append({"k": "p", "text": text, "page": pending})
            pending = None
        for key in foot.keys() - used:
            # Never drop a note: keep it at the end of the chapter and say so.
            nid = "n%d-%s" % (pageno, key.replace(", ", "_"))
            notes[nid] = (key, foot[key])
            chapters[-1]["notes"].append(nid)
            warnings.append(f"page {label or pageno}: note {key} has no marker in the text; kept unlinked")
    return [c for c in chapters if c["blocks"] or c["notes"]], notes, warnings

def inline(s, refs, visible):
    s = html.escape(s.replace("\\*", "\x01"), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub("\x02([^\x02:]+):([^\x02]+)\x02", lambda m: f'<a epub:type="noteref" role="doc-noteref" id="r{m[1]}_{m[2]}" href="#{m[1]}"><sup>{m[2]}</sup></a>', s)
    s = re.sub("\x03([^\x03]+)\x03", lambda m: pagemark(m[1], visible), s)
    return s.replace("\x01", "*")

def pagemark(label, visible):
    if not label:
        return ""
    if visible:   # plain text in the flow: also shown by readers that skip EPUB page breaks, such as Folio
        return f'<span id="page{label}" class="pagemark">[tr. {label}] </span>'
    return f'<span epub:type="pagebreak" role="doc-pagebreak" id="page{label}" aria-label="{label}"></span>'

def xhtml(title, lang, body):
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
            f'xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}" xml:lang="{lang}">\n<head><meta charset="utf-8"/>'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body>\n{body}\n</body>\n</html>\n')

def nest(entries):
    """[(level, href, text)] -> nested <ol>."""
    out, stack = "", []
    for level, href, text in entries:
        if not stack or level > stack[-1]:
            out += "<ol>"
            stack.append(level)
        else:
            out += "</li>"
            while len(stack) > 1 and level <= stack[-2]:
                out += "</ol></li>"
                stack.pop()
            stack[-1] = level
        out += f'<li><a href="{href}">{text}</a>'
    return out + "</li></ol>" + "</li></ol>" * (len(stack) - 1)

def write_epub(path, chapters, notes, a):
    files, toc, pages, seen = [], [], [], set()
    for n, ch in enumerate(chapters):
        name = f"c{n:02d}.xhtml"
        out, carried = [], ""
        for j, b in enumerate(ch["blocks"]):
            mark = pagemark(b["page"], a.page_marks == "visible")
            if a.page_marks == "visible":
                # keep "[tr. N]" out of headings: hand it to the text that follows
                mark, carried = carried + mark, ""
                if b["k"] == "h":
                    mark, carried = "", mark
            if b["k"] == "h":
                lv = b["level"]
                out.append(f'<h{lv} id="h{j}">{mark}{inline(b["text"], notes, a.page_marks == "visible")}</h{lv}>')
                if lv <= 4:
                    plain = html.escape(re.sub("\x02[^\x02]*\x02|\\*\\*|(?<!\\\\)\\*", "", b["text"]), quote=False)
                    toc.append((lv, f"{name}#h{j}", plain))
            elif b["k"] == "p":
                out.append(f'<p>{mark}{inline(b["text"], notes, a.page_marks == "visible")}</p>')
            elif b["k"] == "ul":
                items = "".join(f"<li>{inline(x, notes, False)}</li>" for x in b["items"])
                out.append((f"<p>{mark}</p>" if mark else "") + f"<ul>{items}</ul>")
            else:
                rows = "".join("<tr>" + "".join(f"<td>{inline(c, notes, False)}</td>" for c in r) + "</tr>" for r in b["rows"])
                out.append((f"<p>{mark}</p>" if mark else "") + f"<table>{rows}</table>")
        if carried:
            out.append(f"<p>{carried}</p>")
        body = "\n".join(out)
        for label in re.findall(r'id="page([^"]+)"', body):
            if label in seen:
                sys.exit(f"error: printed page {label} appears twice")
            seen.add(label)
            pages.append((label, f"{name}#page{label}"))
        for nid in ch["notes"]:
            num, text = notes[nid]
            ref = re.search(f'id="(r{nid}_[^"]+)"', body)
            back = f'<a href="#{ref[1]}">{num}.</a> ' if ref else f"{num}. "
            body += f'\n<aside epub:type="footnote" role="doc-footnote" id="{nid}"><p>{back}{inline(text, notes, False)}</p></aside>'
        files.append((name, xhtml(ch["title"] or a.title, a.lang, body)))
    nav = f'<nav epub:type="toc" role="doc-toc"><h1>Mục lục</h1>{nest(toc) if toc else f"<ol><li><a href={chr(34)}c00.xhtml{chr(34)}>{html.escape(a.title)}</a></li></ol>"}</nav>'
    if pages:
        nav += '\n<nav epub:type="page-list" hidden="hidden"><ol>' + "".join(f'<li><a href="{h}">{p}</a></li>' for p, h in pages) + "</ol></nav>"
    files.append(("nav.xhtml", xhtml("Mục lục", a.lang, nav)))
    digest = hashlib.sha256("".join(c for _, c in files).encode()).hexdigest()
    ident = uuid.uuid5(uuid.NAMESPACE_URL, digest)
    manifest = "".join(f'<item id="{n[:-6]}" href="{n}" media-type="application/xhtml+xml"' + (' properties="nav"' if n == "nav.xhtml" else "") + "/>" for n, _ in files)
    spine = "".join(f'<itemref idref="{n[:-6]}"/>' for n, _ in files if n != "nav.xhtml")
    author = f"<dc:creator>{html.escape(a.author)}</dc:creator>" if a.author else ""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    pagemeta = '<meta property="schema:accessibilityFeature">pageBreakMarkers</meta>' if pages else ""
    opf = (f'<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="{a.lang}">'
           f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:{ident}</dc:identifier>'
           f'<dc:title>{html.escape(a.title)}</dc:title><dc:language>{a.lang}</dc:language>{author}'
           f'<dc:description>DRAFT reading edition derived from a scan. Not independently reviewed. certification: NOT_GRANTED.</dc:description>'
           f'<meta property="dcterms:modified">{now}</meta>{pagemeta}</metadata>'
           f'<manifest>{manifest}<item id="css" href="style.css" media-type="text/css"/></manifest><spine>{spine}</spine></package>\n')
    container = ('<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                 '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container)
        z.writestr("OEBPS/content.opf", opf)
        z.writestr("OEBPS/style.css", css(a.style))
        for name, content in files:
            z.writestr("OEBPS/" + name, content)
    return len(pages)

def write_txt(path, chapters, notes, a):
    marks = a.page_marks != "none"
    def plain(s):
        s = s.replace("\\*", "\x01")
        s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
        s = re.sub(r"\*(.+?)\*", r"\1", s)
        s = re.sub("\x02[^\x02:]+:([^\x02]+)\x02", lambda m: f"[{m[1]}]", s)
        s = re.sub("\x03([^\x03]+)\x03", lambda m: f"[tr. {m[1]}] " if marks else "", s)
        return s.replace("\x01", "*")
    out = [a.title] + ([a.author] if a.author else [])
    for ch in chapters:
        out.append("\n")
        for b in ch["blocks"]:
            mark = f"[tr. {b['page']}] " if marks and b["page"] else ""
            raw = b.get("text") or " ".join(b.get("items", [])) or " ".join(c for r in b.get("rows", []) for c in r)
            if b["k"] == "ul":
                out.append(mark + "\n".join("- " + plain(x) for x in b["items"]))
            elif b["k"] == "table":
                out.append(mark + "\n".join("\t".join(plain(c) for c in r) for r in b["rows"]))
            else:
                out.append(mark + plain(b["text"]))
        if ch["notes"]:
            out.append("Chú thích\n\n" + "\n".join(f"[{notes[n][0]}] {plain(notes[n][1])}" for n in ch["notes"]))
    path.write_text("\n\n".join(out).rstrip() + "\n", encoding="utf-8")

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("package", type=Path, help="folder holding pages/ (and findings.json)")
    p.add_argument("-o", "--out", type=Path, required=True, help="output folder, outside the package")
    p.add_argument("--title", required=True)
    p.add_argument("--author", default="")
    p.add_argument("--lang", default="vi")
    p.add_argument("--name", default="book", help="output file base name")
    p.add_argument("--format", choices=["epub", "txt", "both"], default="both")
    p.add_argument("--style", choices=sorted(STYLES), default="study")
    p.add_argument("--page-marks", choices=["semantic", "visible", "none"], default="semantic",
                   help="printed page numbers: invisible EPUB page breaks, [tr. N] in the text, or none. TXT shows [tr. N] unless none")
    p.add_argument("--allow-uncertain", action="store_true", help="keep unresolved passages (the output stays marked)")
    a = p.parse_args(argv)
    findings = a.package / "findings.json"
    if findings.exists():
        open_ = [f for f in json.loads(findings.read_text(encoding="utf-8")) if f.get("status") != "resolved"]
        if open_ and not a.allow_uncertain:
            sys.exit(f"error: {len(open_)} unresolved finding(s) in findings.json")
    chapters, notes, warnings = build_model(a.package)
    blob = json.dumps([chapters, notes], ensure_ascii=False)
    if any(u in blob for u in UNCERTAIN) and not a.allow_uncertain:
        sys.exit("error: the text still holds UNCERTAIN/UNCLEAR passages; resolve them or pass --allow-uncertain")
    if re.search(r"!\[[^\]]*\]\(", blob):
        sys.exit("error: the package has images, which this builder does not carry over")
    if a.page_marks == "none":
        for ch in chapters:
            for b in ch["blocks"]:
                b["page"] = None
                if "text" in b:
                    b["text"] = re.sub("\x03[^\x03]*\x03", "", b["text"])
    a.out.mkdir(parents=True, exist_ok=True)
    report = {"status": "DRAFT", "certification": "NOT_GRANTED", "chapters": len(chapters), "notes": len(notes), "warnings": warnings}
    if a.format in ("epub", "both"):
        report["epub"] = str(a.out / f"{a.name}.epub")
        report["printed_page_marks"] = write_epub(a.out / f"{a.name}.epub", chapters, notes, a)
    if a.format in ("txt", "both"):
        report["txt"] = str(a.out / f"{a.name}.txt")
        write_txt(a.out / f"{a.name}.txt", chapters, notes, a)
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
