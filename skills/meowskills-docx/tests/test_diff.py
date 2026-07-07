from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.diff import diff_md_docx


def test_diff_in_sync_when_md_matches_doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    md = ("## 2.1 [CS] Product Catalog\n\n### 2.0.1 Overview\n\n"
          "| ID | Requirement |\n|----|----|\n| FR-01 | existing requirement |\n")
    rep = diff_md_docx(Document(str(p)), md)
    assert rep["in_sync"] is True
    assert rep["summary"]["rows_only_in_md"] == 0
    assert rep["summary"]["rows_only_in_doc"] == 0


def test_diff_detects_added_and_changed_rows(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    md = ("| ID | Requirement |\n|----|----|\n"
          "| FR-01 | CHANGED text |\n"
          "| FR-02 | a new row not in doc |\n")
    rep = diff_md_docx(Document(str(p)), md)
    assert rep["in_sync"] is False
    tbl = rep["tables"][0]
    assert [r["key"] for r in tbl["changed"]] == ["FR-01"]
    assert tbl["only_in_md"] == [["FR-02", "a new row not in doc"]]


def test_diff_reports_missing_table(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    md = "| Field | Validation | Error |\n|--|--|--|\n| x | y | z |\n"
    rep = diff_md_docx(Document(str(p)), md)
    assert rep["tables"][0]["status"] == "missing_in_doc"
    assert rep["in_sync"] is False
