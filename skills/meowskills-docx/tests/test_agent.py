import json
import subprocess
import sys
from pathlib import Path

from docx import Document
from tests.fixtures import build_fixture
from docx_surgeon.reader import read_structure

ROOT = Path(__file__).resolve().parents[1]


def test_read_structure(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    s = read_structure(Document(str(p)))
    assert any(x["text"] == "2.1 [CS] Product Catalog" for x in s["paragraphs"])
    assert s["tables"][0]["header"] == ["ID", "Requirement"]
    assert any("HeaderMark" in h["text"] for h in s["headers_footers"])


def test_read_grep(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    s = read_structure(Document(str(p)), grep="Overview")
    assert s["paragraphs"] and all("Overview" in x["text"] for x in s["paragraphs"])


def _run(args, **kw):
    return subprocess.run([sys.executable, str(ROOT / "agent.py"), *args],
                          cwd=str(ROOT), env={"PYTHONPATH": str(ROOT), **_env()},
                          capture_output=True, text=True, **kw)


def _env():
    import os
    return dict(os.environ)


def test_cli_read_emits_json(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    r = _run(["-r", "--in", str(p)])
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert "paragraphs" in data and "tables" in data


def test_cli_find_ambiguous_exit2(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p))
    r = _run(["find", "--in", str(p), "--target", "B"])
    assert r.returncode == 2
    assert json.loads(r.stdout)["status"] == "ambiguous"
