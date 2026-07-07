from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.locate import resolve
from docx_surgeon.edit import insert_heading


def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p)), str(p)


def test_insert_heading_clones_existing_level_style(tmp_path):
    d, path = _doc(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")  # a Heading 3
    para = insert_heading(d, anchor, "2.0.2 Functional Requirement", 3)
    assert para.text == "2.0.2 Functional Requirement"
    assert para.style.name == "Heading 3"
    d.save(path)
    d2 = Document(path)
    texts = [p.text for p in d2.paragraphs]
    assert texts[texts.index("2.0.1 Overview") + 1] == "2.0.2 Functional Requirement"
