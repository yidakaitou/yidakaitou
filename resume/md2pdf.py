# -*- coding: utf-8 -*-
import sys
import markdown
from fpdf import FPDF

MD_EXTENSIONS = ["tables", "fenced_code", "nl2br"]

def convert(src, dst):
    with open(src, encoding="utf-8-sig") as f:
        text = f.read()
    html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    pdf = FPDF(format="A4")
    pdf.add_font("Arial", "", r"C:\Windows\Fonts\arial.ttf")
    pdf.add_font("Arial", "B", r"C:\Windows\Fonts\arialbd.ttf")
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.set_margins(14, 14, 14)
    pdf.add_page()
    pdf.set_font("Arial", size=10)
    pdf.write_html(html)
    pdf.output(dst)
    return dst

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "RESUME.md"
    dst = sys.argv[2] if len(sys.argv) > 2 else "RESUME.pdf"
    print("written:", convert(src, dst))
