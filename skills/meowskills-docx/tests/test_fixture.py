import os
from docx import Document
from tests.fixtures import build_fixture

def test_fixture_has_split_runs(tmp_path):
    p = tmp_path / "fx.docx"
    build_fixture(str(p))
    d = Document(str(p))
    # the value line is split across runs
    para = [x for x in d.paragraphs if x.text.startswith("Document No.")][0]
    assert len(para.runs) >= 3
    full = "".join(r.text for r in para.runs)
    assert "FSD-20260704" in full
    # heading + overview anchor + table + header exist
    assert any(x.text == "2.1 [CS] Product Catalog" for x in d.paragraphs)
    assert any(x.text == "2.0.1 Overview" for x in d.paragraphs)
    assert d.tables and [c.text for c in d.tables[0].rows[0].cells] == ["ID", "Requirement"]
    assert "HeaderMark" in d.sections[0].header.paragraphs[0].text
