from tests.fixtures import build_fixture
from apply_ops import run, verify

def test_verify_passes_after_apply(tmp_path):
    src = str(tmp_path / "fx.docx"); build_fixture(src)
    out = str(tmp_path / "out.docx")
    ops = [{"op": "replace", "target": "2.1 [CS] Product Catalog",
            "new": "2.0 [Chatbot] Customer Chat", "scope": "heading"}]
    run(src, ops, out_path=out)
    issues = verify(out, ops)
    assert issues == []
