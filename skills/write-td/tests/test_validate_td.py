"""TDD tests for validate_td — structural validation of a generated PTTEP TD
section against its template. Run: PYTHONPATH=. pytest tests/test_validate_td.py -v
(from skills/write-td/ in the backbone plugin)."""
import pathlib
import pytest
import validate_td as v

SKILL = pathlib.Path(__file__).resolve().parent.parent


# ---- extract_headings ----

def test_extract_headings_strips_numbering():
    md = "# 4 Report Details\n\n## 4.1 Selection-Screen\n\n### 4.4.1 Architecture for RAP Based Model\n"
    assert v.extract_headings(md) == [
        (1, "Report Details"),
        (2, "Selection-Screen"),
        (3, "Architecture for RAP Based Model"),
    ]


def test_extract_headings_ignores_content_and_tables():
    md = "# Appendix\n\nsome text\n\n| a | b |\n|---|---|\n| 1 | 2 |\n"
    assert v.extract_headings(md) == [(1, "Appendix")]


# ---- load_template_headings ----

def test_load_template_headings_reads_section_file():
    hs = v.load_template_headings("02-development-description")
    assert (1, "Development Description") in hs
    assert (2, "Overview") in hs


# ---- validate_section: heading presence (in-scope) ----

def test_all_template_headings_present_passes():
    tmpl = [(1, "Development Description"), (2, "Overview")]
    section = "# 2 Development Description\n\n## 2.1 Overview\n\nSome authored content.\n"
    assert v.validate_section(section, tmpl, in_scope=True) == []


def test_missing_heading_is_flagged():
    tmpl = [(1, "Development Description"), (2, "Overview")]
    section = "# 2 Development Description\n\n(no overview heading)\n"
    issues = v.validate_section(section, tmpl, in_scope=True)
    assert any("Overview" in i for i in issues)


# ---- validate_section: out-of-scope requires N/A per subitem ----

def test_out_of_scope_subitem_without_na_is_flagged():
    tmpl = [(1, "Form Details"), (2, "Form Information"), (2, "Form Output")]
    section = "# 6 Form Details\n\n## 6.1 Form Information\n\nN/A\n\n## 6.7 Form Output\n\nSAP S/4HANA billing flow.\n"
    issues = v.validate_section(section, tmpl, in_scope=False)
    assert any("Form Output" in i for i in issues)


def test_out_of_scope_all_subitems_na_passes():
    tmpl = [(1, "Form Details"), (2, "Form Information"), (2, "Form Output")]
    section = "# 6 Form Details\n\n## 6.1 Form Information\n\nN/A\n\n## 6.7 Form Output\n\nN/A\n"
    assert v.validate_section(section, tmpl, in_scope=False) == []


def test_na_accepts_not_applicable_wording():
    tmpl = [(1, "Workflow Details"), (2, "Workflow Description")]
    section = "# 7 Workflow Details\n\n## 7.1 Workflow Description\n\nNot Applicable for this WRICEF.\n"
    assert v.validate_section(section, tmpl, in_scope=False) == []


def test_in_scope_does_not_require_na():
    tmpl = [(1, "Report Details"), (2, "Selection-Screen")]
    section = "# 4 Report Details\n\n## 4.1 Selection-Screen\n\nReal authored content, no N/A.\n"
    assert v.validate_section(section, tmpl, in_scope=True) == []


# ---- integration: the real PUR-R-044 deliverable must be structurally complete ----

def test_pur_r_044_all_sections_structurally_valid():
    app = SKILL.parent.parent.parent / "zscmpur044"
    results = v.validate_app(str(app))
    bad = {no: iss for no, iss in results.items() if iss}
    assert not bad, f"structural issues: {bad}"
