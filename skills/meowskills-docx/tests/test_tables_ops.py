from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.locate import resolve
from docx_surgeon.tables import (
    resolve_table, set_cell, delete_row, insert_row_at, insert_table,
)
from docx_surgeon.model import SurgeonStop
import pytest


def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p)), str(p)


def test_set_cell_overwrites_and_preserves_format(tmp_path):
    d, path = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    fmt_before = d.tables[ti].rows[1].cells[1].paragraphs[0].runs[0].font.name
    set_cell(d, ti, 1, 1, "rewritten requirement")
    cell = d.tables[ti].rows[1].cells[1]
    assert cell.text == "rewritten requirement"
    assert cell.paragraphs[0].runs[0].font.name == fmt_before


def test_set_cell_out_of_range_stops(tmp_path):
    d, _ = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    with pytest.raises(SurgeonStop):
        set_cell(d, ti, 9, 0, "x")


def test_insert_row_at_places_and_keeps_columns(tmp_path):
    d, path = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    before = len(d.tables[ti].rows)
    insert_row_at(d, ti, 1, ["FR-00", "inserted first"])
    t = d.tables[ti]
    assert len(t.rows) == before + 1
    assert [c.text for c in t.rows[1].cells] == ["FR-00", "inserted first"]
    assert len(t.columns) == 2


def test_insert_row_before_header_refused(tmp_path):
    d, _ = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    with pytest.raises(SurgeonStop):
        insert_row_at(d, ti, 0, ["a", "b"])


def test_delete_row_removes_body_but_guards_header(tmp_path):
    d, path = _doc(tmp_path)
    ti = resolve_table(d, header=["ID", "Requirement"])
    before = len(d.tables[ti].rows)
    delete_row(d, ti, 1)
    assert len(d.tables[ti].rows) == before - 1
    with pytest.raises(SurgeonStop):
        delete_row(d, ti, 0)


def test_insert_table_clones_style_and_fills(tmp_path):
    d, path = _doc(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    n_before = len(d.tables)
    ti = insert_table(d, anchor.paragraph, ["ID", "Requirement"],
                      [["FR-90", "brand new row"], ["FR-91", "second"]])
    assert len(d.tables) == n_before + 1
    t = d.tables[ti]
    assert [c.text.strip() for c in t.rows[0].cells] == ["ID", "Requirement"]
    assert [c.text for c in t.rows[1].cells] == ["FR-90", "brand new row"]
    assert len(t.rows) == 3
    # style cloned from the existing Table Grid table
    assert t.style is not None
    d.save(path)
    d2 = Document(path)
    assert any([c.text for c in tb.rows[1].cells] == ["FR-90", "brand new row"]
               for tb in d2.tables)
