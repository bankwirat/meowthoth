#!/usr/bin/env python3
"""Split the authoritative PTTEP TD master template into per-section template files
under skills/write-td/templates/ in the backbone plugin. Idempotent: overwrites the templates dir.

Each output file holds the verbatim template slice for one section (headings, tables,
italic guidance, \\<Content\\> placeholders). These are the single source of truth for
each section's required structure — used by validate_td.py and by the write-td skill
when authoring/stubbing sections.
"""
import re, pathlib

SKILL = pathlib.Path(__file__).resolve().parent
MASTER = SKILL.parent.parent.parent / "template" / "PTTEP_SHANA_TD_WRICEF ID_Description_V0.X_YYYYMMDD.md"
OUT = SKILL / "templates"
OUT.mkdir(exist_ok=True)

# H1 body title -> output filename stem
MAP = {
    "Object Overview": "01-object-overview",
    "Development Description": "02-development-description",
    "Technical Information": "03-technical-information",
    "Report Details": "04-report-details",
    "Enhancement Details": "05-enhancement-details",
    "Form Details": "06-form-details",
    "Workflow Details": "07-workflow-details",
    "Conversion Details": "08-conversion-details",
    "Interface Details": "09-interface-details",
    "Data Descriptions": "10-data-descriptions",
    "Usage Details": "11-usage-details",
    "Technical Unit Test Specifications": "12-unit-test",
    "Appendix": "13-appendix",
}

lines = MASTER.read_text().splitlines()
h1 = [(i, l[2:].split("{")[0].strip()) for i, l in enumerate(lines) if l.startswith("# ")]
h1 = [(i, t) for i, t in h1 if t in MAP]

# front matter = everything before the first mapped section (cover + doc control + TOC)
front_end = h1[0][0]
(OUT / "00-front-matter.md").write_text("\n".join(lines[:front_end]).rstrip() + "\n")
count = 1
for idx, (i, title) in enumerate(h1):
    end = h1[idx + 1][0] if idx + 1 < len(h1) else len(lines)
    body = "\n".join(lines[i:end]).rstrip() + "\n"
    (OUT / f"{MAP[title]}.md").write_text(body)
    count += 1
    print(f"wrote templates/{MAP[title]}.md ({body.count(chr(10))} lines)")
print(f"wrote templates/00-front-matter.md")
print(f"total: {count} template files")
