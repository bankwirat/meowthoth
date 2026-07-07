import pytest
from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.locate import find, resolve
from docx_surgeon.model import SurgeonStop

def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p))

def test_find_across_runs(tmp_path):
    d = _doc(tmp_path)
    locs = find(d, "FSD-20260704")
    assert len(locs) == 1
    assert locs[0].kind == "body"

def test_find_in_header_and_table(tmp_path):
    d = _doc(tmp_path)
    assert find(d, "HeaderMark")[0].kind == "header"
    assert find(d, "FR-01")[0].kind == "cell"

def test_resolve_ambiguous_stops(tmp_path):
    d = _doc(tmp_path)
    with pytest.raises(SurgeonStop):
        resolve(d, "B")  # appears many times

def test_resolve_scope_heading(tmp_path):
    d = _doc(tmp_path)
    loc = resolve(d, "2.1 [CS] Product Catalog", scope="heading")
    assert loc.paragraph.style.name.startswith("Heading")

def test_resolve_not_found_stops(tmp_path):
    d = _doc(tmp_path)
    with pytest.raises(SurgeonStop):
        resolve(d, "nonexistent-text")
