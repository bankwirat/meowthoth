from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.locate import resolve, find
from docx_surgeon.edit import replace
from docx_surgeon.mdstrip import strip_md

def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p)), str(p)

def test_replace_cross_run_preserves_format(tmp_path):
    d, path = _doc(tmp_path)
    loc = resolve(d, "FSD-20260704")
    fmt_before = loc.paragraph.runs[loc.start and 0 or 0].font.name  # Browallia New
    res = replace(loc, "FSD-20260999")
    assert res.ok and not res.mixed
    d.save(path); d2 = Document(path)
    line = [x for x in d2.paragraphs if x.text.startswith("Document No.")][0]
    assert "FSD-20260999" in line.text and "FSD-20260704" not in line.text
    assert all(r.font.name == "Browallia New" for r in line.runs if r.text)

def test_replace_single_run(tmp_path):
    d, path = _doc(tmp_path)
    loc = resolve(d, "2.1 [CS] Product Catalog", scope="heading")
    res = replace(loc, "2.0 [Chatbot] Customer Chat")
    assert res.ok
    assert loc.paragraph.text == "2.0 [Chatbot] Customer Chat"

def test_replace_mixed_format_warns(tmp_path):
    d, path = _doc(tmp_path)
    # span 'B mid BRD' crosses a normal run and the bold 'BRD' run
    loc = find(d, "mid BRD")[0]
    res = replace(loc, "mid XYZ")
    assert res.mixed is True

def test_replace_in_header(tmp_path):
    d, path = _doc(tmp_path)
    loc = resolve(d, "HeaderMark")
    replace(loc, "AIHeader")
    d.save(path); d2 = Document(path)
    assert "AIHeader" in d2.sections[0].header.paragraphs[0].text

def test_strip_md():
    assert strip_md("**Vendor**") == "Vendor"
    assert strip_md("# 1.2 Scope") == "1.2 Scope"
    assert strip_md("- item `x`") == "item x"
