# -*- coding: utf-8 -*-
"""Convert the resume Markdown to PDF with a controlled page break.

Splits at the third project so it starts on page 2, then renders each half
separately instead of relying on HTML page-break tags (which markdown wraps
in <p> and fpdf2 rejects).

Usage:
    python md2pdf.py RESUME.md RESUME.pdf
"""
import sys

import markdown
from fpdf import FPDF

MD_EXTENSIONS = ["tables", "fenced_code", "nl2br"]
SPLIT_AT = "### Spiking Emotion Circuit"


def _html(md_text):
    return markdown.markdown(md_text, extensions=MD_EXTENSIONS)


def convert(src, dst):
    with open(src, encoding="utf-8-sig") as f:
        text = f.read()

    if SPLIT_AT in text:
        head, tail = text.split(SPLIT_AT, 1)
        part2 = SPLIT_AT + tail
    else:
        head, part2 = text, ""

    pdf = FPDF(format="A4")
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.set_margins(14, 14, 14)
    pdf.set_font("Helvetica", size=10)
    pdf.write_html(_html(head))

    if part2.strip():
        pdf.add_page()
        pdf.write_html(_html(part2))

    pdf.output(dst)
    return dst


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "RESUME.md"
    dst = sys.argv[2] if len(sys.argv) > 2 else "RESUME.pdf"
    print("written:", convert(src, dst))
