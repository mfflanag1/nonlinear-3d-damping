"""Deterministic four-page referee copy from the report's Markdown subset."""
from pathlib import Path
import re
import sys
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor as color
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph
from pypdf import PdfReader

out = sys.argv[1]
pdf = Canvas(out, (612, 792), invariant=1, pageCompression=1)
pdf.setTitle("A complete cover for nonradial modes")
pdf.setAuthor("Independent coverage supplement")
ink, accent, gray, tint = [color(x) for x in ("#152C3B", "#006A68", "#48606D", "#E8F1F0")]
widths = {1: [32,183,73,75,74,75], 2:[34,156,161,161], 4:[210,151,151], 5:[54,383,75]}
pages = Path("COVERAGE_REPORT.md").read_text().split("<!-- page -->")
for num,text in enumerate(pages,1):
    pdf.setFillColor(accent)
    pdf.setFont("Helvetica-Bold",8.8)
    pdf.drawString(50,753,"LANE-EMDEN STARS     /     SPECTRAL EXCLUSION")
    pdf.setFillColor(gray)
    pdf.drawRightString(562,753,"INDEPENDENT COVERAGE SUPPLEMENT     /     V2")
    pdf.setStrokeColor(accent)
    pdf.setLineWidth(1.2)
    pdf.line(50,743,562,743)
    pdf.setFillColor(gray)
    pdf.setFont("Helvetica",8.8)
    pdf.drawString(50,29,"19 DECEMBER 2026     /     FLINT + ARB     /     128 BITS")
    pdf.drawRightString(562,29,f"DOMAIN COVERAGE       {num} / {len(pages)}")
    y = 730
    for block in text.strip().split("\n\n"):
        if block.startswith("#"):
            sub = block.startswith("##")
            name = block.lstrip("# ")
            pdf.setFont("Helvetica-Bold",14 if sub else 23)
            pdf.setFillColor(accent if sub else ink)
            y -= 17 if sub else 24
            pdf.drawString(50,y,name)
            y -= 7 if sub else 12
        elif block.startswith("|"):
            rows=[[x.strip() for x in line.strip("|").split("|")] for line in block.splitlines()]
            del rows[1]
            key=5 if rows[0][0]=="IDs" else num
            size=9 if key!=2 else 8.5
            h=15 if num==1 else 16
            for i,row in enumerate(rows):
                bold=i==0 or row[0]=="Sum"
                font="Helvetica-Bold" if bold else "Helvetica"
                pdf.setFillColor(ink if not i else tint if i%2 or bold else color("#FFFFFF"))
                pdf.rect(50,y-h,512,h,stroke=0,fill=1)
                pdf.setFillColor(color("#FFFFFF") if not i else ink)
                pdf.setFont(font,size)
                x=50
                for cell,col in zip(row,widths[key],strict=True):
                    if pdf.stringWidth(cell,font,size)>col-8:
                        raise ValueError(("cell too wide",cell,col))
                    if key==1 and x>=412:
                        pdf.drawRightString(x+col-5,y-h+4.4,cell)
                    else:
                        pdf.drawString(x+5,y-h+4.4,cell)
                    x+=col
                y-=h
            pdf.setLineWidth(.6)
            pdf.line(50,y,562,y)
            y-=8
        elif block.startswith("    "):
            pdf.setFillColor(tint)
            pdf.rect(50,y-21,512,22,stroke=0,fill=1)
            pdf.setFillColor(ink); pdf.setFont("Courier-Bold",9.8)
            pdf.drawString(61,y-13.4,block.strip())
            y -= 28
        else:
            body=re.sub(r"\*\*([^*]+)\*\*",r"<b>\1</b>",escape(block))
            style=ParagraphStyle("body",fontName="Times-Roman",fontSize=11.8,leading=15.5,textColor=ink)
            q=Paragraph(body,style)
            y-=q.wrap(512,780)[1]
            q.drawOn(pdf,50,y)
            y-=5
    if y<41:
        raise ValueError(("overfull page",num,y))
    pdf.showPage()
pdf.save()
doc=PdfReader(out)
if len(doc.pages)!=4 or "Adversarial checks" not in doc.pages[3].extract_text():
    raise ValueError("PDF text check")
