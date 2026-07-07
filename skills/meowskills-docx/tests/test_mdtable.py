from docx_surgeon.mdtable import parse_tables, parse_headings

MD = """
# 1. Introduction

Some prose here.

## 1.2 Scope

| ID | Requirement |
|----|-------------|
| FR-CC-001 | **must** show the chat window |
| FR-CC-002 | must stream `tokens` |

Trailing text.

### 2.1.3 Business Rules
| Scenario | System Response |
| --- | --- |
| escalate | show banner \\| keep pool |
"""


def test_parse_tables_strips_marks_and_keeps_rows():
    tables = parse_tables(MD)
    assert len(tables) == 2
    assert tables[0].header == ["ID", "Requirement"]
    assert tables[0].rows[0] == ["FR-CC-001", "must show the chat window"]
    assert tables[0].rows[1] == ["FR-CC-002", "must stream tokens"]


def test_parse_tables_handles_escaped_pipe():
    tables = parse_tables(MD)
    assert tables[1].rows[0] == ["escalate", "show banner | keep pool"]


def test_parse_headings_levels_and_text():
    hs = parse_headings(MD)
    assert (hs[0].level, hs[0].text) == (1, "1. Introduction")
    assert (hs[1].level, hs[1].text) == (2, "1.2 Scope")
    assert (hs[2].level, hs[2].text) == (3, "2.1.3 Business Rules")


def test_ragged_rows_normalise_to_header_width():
    md = "| a | b | c |\n|---|---|---|\n| 1 | 2 |\n| x | y | z | w |\n"
    t = parse_tables(md)[0]
    assert t.rows[0] == ["1", "2", ""]
    assert t.rows[1] == ["x", "y", "z"]
