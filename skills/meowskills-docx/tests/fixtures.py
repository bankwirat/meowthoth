from docx import Document
from docx.shared import Pt

def _runs(paragraph, pieces):
    for text, fmt in pieces:
        r = paragraph.add_run(text)
        if fmt.get("bold"):
            r.bold = True
        if fmt.get("size"):
            r.font.size = fmt["size"]
        r.font.name = fmt.get("name", "Browallia New")
    return paragraph

def build_fixture(path):
    d = Document()
    _runs(d.add_paragraph(style="Heading 2"), [("2.1 [CS] Product Catalog", {})])
    p = d.add_paragraph()
    _runs(p, [("Document No.", {}), ("\t", {}), ("\tFSD-2026070", {}), ("4", {})])
    p2 = d.add_paragraph()
    _runs(p2, [("intro ", {}), ("B", {}), ("2", {}), ("B", {}), (" mid ", {}),
               ("BRD", {"bold": True})])
    _runs(d.add_paragraph(style="Heading 3"), [("2.0.1 Overview", {})])
    t = d.add_table(rows=2, cols=2)
    t.style = "Table Grid"
    for col, val in enumerate(["ID", "Requirement"]):
        t.rows[0].cells[col].paragraphs[0].add_run(val)
    t.rows[1].cells[0].paragraphs[0].add_run("FR-01")
    t.rows[1].cells[1].paragraphs[0].add_run("existing requirement")
    d.sections[0].header.paragraphs[0].add_run("HeaderMark ProductCatalog")
    d.save(path)
