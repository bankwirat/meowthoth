from docx import Document
from tests.fixtures import build_fixture
from apply_ops import run
import pytest

def _fx(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return str(p)

def test_run_applies_replace_and_append(tmp_path):
    src = _fx(tmp_path)
    out = str(tmp_path / "out.docx")
    ops = [
        {"op": "replace", "target": "2.1 [CS] Product Catalog",
         "new": "2.0 [Chatbot] Customer Chat", "scope": "heading"},
        {"op": "append_paragraph_after", "anchor": "2.0.1 Overview",
         "text": "Overview body."},
        {"op": "append_row", "table": {"header": ["ID", "Requirement"]},
         "cells": ["FR-02", "new req"]},
    ]
    report = run(src, ops, out_path=out)
    assert any("OK" in line for line in report)
    d = Document(out)
    assert any(p.text == "2.0 [Chatbot] Customer Chat" for p in d.paragraphs)
    assert any(p.text == "Overview body." for p in d.paragraphs)
    assert len(d.tables[0].rows) == 3

def test_dry_run_does_not_write(tmp_path):
    src = _fx(tmp_path)
    out = tmp_path / "out.docx"
    run(src, [{"op": "replace", "target": "2.0.1 Overview", "new": "X",
               "scope": "heading"}], out_path=str(out), dry_run=True)
    assert not out.exists()

def test_ambiguous_stops_and_writes_nothing(tmp_path):
    src = _fx(tmp_path)
    out = tmp_path / "out.docx"
    with pytest.raises(Exception):
        run(src, [{"op": "replace", "target": "B", "new": "Z"}], out_path=str(out))
    assert not out.exists()
