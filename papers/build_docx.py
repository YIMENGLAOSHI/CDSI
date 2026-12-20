#!/usr/bin/env python3
"""Build DOCX versions of the conjecture papers from Markdown.

Usage: python3 papers/build_docx.py
Requires: python-docx
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docx"
PAPERS = sorted(ROOT.glob("G[1-9]_*.md")) + sorted(ROOT.glob("A[1-9]_*.md"))
CJK_FONT = "Noto Sans CJK SC"


def set_cjk(run, size=None, bold=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), CJK_FONT)
    if size:
        run.font.size = Pt(size)
    run.bold = bold


def add_inline(par, text):
    # drop markdown link targets, keep link text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # split on **bold** and `code`
    for tok in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = par.add_run(tok[2:-2])
            set_cjk(r, bold=True)
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1])
            r.font.name = "DejaVu Sans Mono"
            r.font.size = Pt(9)
        else:
            r = par.add_run(tok)
            set_cjk(r)


def parse_table(lines, i):
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        if not all(set(c) <= set("-: ") for c in cells):
            rows.append(cells)
        i += 1
    return rows, i


def build(md_path):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Pt(64)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.element.rPr.rFonts.set(qn("w:eastAsia"), CJK_FONT)
    style.font.size = Pt(10.5)

    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("# "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(s[2:])
            set_cjk(r, size=18, bold=True)
        elif s.startswith("## "):
            p = doc.add_paragraph()
            r = p.add_run(s[3:])
            set_cjk(r, size=13, bold=True)
            p.paragraph_format.space_before = Pt(10)
        elif s.startswith("### "):
            p = doc.add_paragraph()
            r = p.add_run(s[4:])
            set_cjk(r, size=11.5, bold=True)
        elif s.startswith("|"):
            rows, i = parse_table(lines, i)
            if rows:
                width = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=width)
                table.style = "Table Grid"
                for ri, row in enumerate(rows):
                    for ci in range(width):
                        cell = table.cell(ri, ci)
                        cell.text = ""
                        par = cell.paragraphs[0]
                        add_inline(par, row[ci] if ci < len(row) else "")
                        if ri == 0:
                            for run in par.runs:
                                run.bold = True
            continue
        elif s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, s[2:])
        elif s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18)
            add_inline(p, s[2:])
            for run in p.runs:
                run.italic = True
        elif s.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                p = doc.add_paragraph()
                r = p.add_run(lines[i])
                r.font.name = "DejaVu Sans Mono"
                r.font.size = Pt(8.5)
                i += 1
        else:
            p = doc.add_paragraph()
            add_inline(p, s)
            p.paragraph_format.first_line_indent = Pt(21)
        i += 1
    OUT.mkdir(exist_ok=True)
    target = OUT / (md_path.stem + ".docx")
    doc.save(target)
    return target


def main():
    if not PAPERS:
        sys.exit("no papers found")
    for p in PAPERS:
        t = build(p)
        print("built", t.relative_to(ROOT))


if __name__ == "__main__":
    main()
