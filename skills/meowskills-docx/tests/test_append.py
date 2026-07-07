from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.locate import resolve
from docx_surgeon.edit import append_run, append_paragraph_after
from docx_surgeon.tables import resolve_table, append_row

def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p)), str(p)

def test_append_run_inherits_format(tmp_path):
    d, path = _doc(tmp_path)
    loc = resolve(d, "2.0.1 Overview", scope="heading")
    append_run(loc, " (AI)")
    assert loc.paragraph.text == "2.0.1 Overview (AI)"
    assert loc.paragraph.runs[-1].font.name == loc.paragraph.runs[0].font.name

def test_append_paragraph_after_keeps_style(tmp_path):
    d, path = _doc(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    style = anchor.paragraph.style.name
    newp = append_paragraph_after(anchor, "Body text for overview")
    assert newp.text == "Body text for overview"
    assert newp.style.name == style
    d.save(path); d2 = Document(path)
    texts = [p.text for p in d2.paragraphs]
    assert texts[texts.index("2.0.1 Overview") + 1] == "Body text for overview"

def test_append_row_preserves_columns(tmp_path):
    d, path = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    before = len(d.tables[ti].rows)
    append_row(d, ti, ["FR-02", "new requirement text"])
    assert len(d.tables[ti].rows) == before + 1
    assert [c.text for c in d.tables[ti].rows[-1].cells] == ["FR-02", "new requirement text"]
    assert len(d.tables[ti].columns) == 2
