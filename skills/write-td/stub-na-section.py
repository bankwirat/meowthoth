#!/usr/bin/env python3
"""Generate an N/A stub for an OUT-OF-SCOPE variant section, from its template.

Reproduces the full heading tree of templates/<stem>.md (so the section's structure
matches the template) and writes an explicit N/A under every subitem heading — so a
downstream LLM parsing the assembled .md or the .docx sees N/A at each subitem and does
not hallucinate content. No explanatory note is emitted — just N/A.

CLI:  python3 stub-na-section.py <stem> <section-no> "<WRICEF ID>" "<active section ref>" > out.md
"""
import re
import sys
import pathlib

SKILL = pathlib.Path(__file__).resolve().parent
TEMPLATES = SKILL / "templates"
_HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def make_na_stub(stem, section_no, wricef_id, active_ref):
    lines = (TEMPLATES / f"{stem}.md").read_text().splitlines()
    heads = [(i, m) for i, m in ((i, _HEAD.match(l)) for i, l in enumerate(lines)) if m]
    out = []
    for k, (i, m) in enumerate(heads):
        level = len(m.group(1))
        text = m.group(2).split("{")[0].strip()
        if k == 0 and level == 1:                      # section H1 -> numbered only, no note
            out.append(f"# {section_no} {text}")
            out.append("")
        else:                                          # every subitem -> heading + N/A
            out.append(f"{m.group(1)} {text}")
            out.append("")
            out.append("N/A")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    stem, no, wricef, active = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    sys.stdout.write(make_na_stub(stem, no, wricef, active))
