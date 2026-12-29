from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

TEAL, PLUM = RGBColor(0x1F, 0x6F, 0x78), RGBColor(0x8E, 0x3B, 0x63)

def shade(element_pr, color):
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear")
    s.set(qn("w:fill"), color)
    element_pr.append(s)

def table(doc, rows, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            cell = t.cell(i, j)
            cell.text = str(value)
            for run in cell.paragraphs[0].runs:
                run.font.size = Pt(9.5)
                run.bold = header and i == 0
            if header and i == 0:
                shade(cell._tc.get_or_add_tcPr(), "D9ECEE")
    doc.add_paragraph()

def build(path, number, title, sections):
    """sections: list of (heading, items). item: str=paragraph, list=bullets,
    ("table", rows), ("code", text), ("image", file)."""
    doc = Document()
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = Inches(0.9)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)
    doc.styles["Heading 1"].font.color.rgb = TEAL
    for text, size, color in [(f"LAB {number:02d}", 30, PLUM), (title, 17, TEAL)]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(text)
        r.bold, r.font.size, r.font.color.rgb = True, Pt(size), color
    table(doc, [["Student", "Alishba Majeed"], ["Roll No", "321"], ["Subject", "AI Lab"],
                ["Submitted to", "Sir Rasikh"], ["Repository URL", "[add GitHub link]"],
                ["Final commit ID", "[add commit ID]"]], header=False)
    for heading, items in sections:
        doc.add_heading(heading, 1)
        for item in items:
            if isinstance(item, str):
                doc.add_paragraph(item)
            elif isinstance(item, list):
                for b in item:
                    doc.add_paragraph(b, style="List Bullet")
            elif item[0] == "table":
                table(doc, item[1])
            elif item[0] == "image":
                doc.add_picture(item[1], width=Inches(6))
            else:
                p = doc.add_paragraph()
                shade(p._p.get_or_add_pPr(), "F2F2F2")
                r = p.add_run(item[1].rstrip())
                r.font.name, r.font.size = "Consolas", Pt(8)
    doc.save(path)
