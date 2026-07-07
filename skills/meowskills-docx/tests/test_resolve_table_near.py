from docx import Document
from docx_surgeon.tables import resolve_table, set_cell


def _two_table_doc(path):
    d = Document()
    d.add_paragraph("2.1.2 Functional Requirement", style="Heading 3")
    t1 = d.add_table(rows=2, cols=2); t1.style = "Table Grid"
    for c, v in zip(t1.rows[0].cells, ["ID", "Requirement"]):
        c.paragraphs[0].add_run(v)
    t1.rows[1].cells[0].paragraphs[0].add_run("FR-A-1")
    t1.rows[1].cells[1].paragraphs[0].add_run("first table row")
    d.add_paragraph("2.2.2 Functional Requirement", style="Heading 3")
    t2 = d.add_table(rows=2, cols=2); t2.style = "Table Grid"
    for c, v in zip(t2.rows[0].cells, ["ID", "Requirement"]):
        c.paragraphs[0].add_run(v)
    t2.rows[1].cells[0].paragraphs[0].add_run("FR-B-1")
    t2.rows[1].cells[1].paragraphs[0].add_run("second table row")
    d.save(path)


def test_near_picks_the_correct_same_header_table(tmp_path):
    p = str(tmp_path / "two.docx"); _two_table_doc(p)
    d = Document(p)
    ti_first = resolve_table(d, header=["ID", "Requirement"], near="2.1.2 Functional Requirement")
    ti_second = resolve_table(d, header=["ID", "Requirement"], near="2.2.2 Functional Requirement")
    assert ti_first != ti_second
    assert d.tables[ti_first].rows[1].cells[0].text == "FR-A-1"
    assert d.tables[ti_second].rows[1].cells[0].text == "FR-B-1"
    # and a coordinate write lands in the right one
    set_cell(d, ti_second, 1, 1, "edited second")
    assert d.tables[ti_second].rows[1].cells[1].text == "edited second"
    assert d.tables[ti_first].rows[1].cells[1].text == "first table row"
