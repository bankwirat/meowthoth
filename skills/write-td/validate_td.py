#!/usr/bin/env python3
"""Structural validator for generated PTTEP TD sections.

Checks a generated section's Markdown against its template (in templates/NN-*.md):
  - every template heading is present in the section (numbering-insensitive);
  - for OUT-OF-SCOPE variant sections, every subitem heading is explicitly marked N/A
    (so a downstream LLM parsing the docx sees N/A and does not hallucinate content).

CLI:  python3 validate_td.py <app-dir>       # validate a whole app's output/sections
API:  extract_headings, load_template_headings, validate_section, validate_app
"""
import os
import re
import sys
import pathlib

SKILL = pathlib.Path(__file__).resolve().parent
TEMPLATES = SKILL / "templates"

_NUM = re.compile(r"^\d+(?:\.\d+)*\.?\s+")          # leading "4 ", "4.1 ", "4.4.1 "
_HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
_NA = re.compile(r"\bN\s*/?\s*A\b", re.I)


def extract_headings(md_text):
    """Return [(level, normalized_text)] for every ATX heading, numbering stripped."""
    out = []
    for line in md_text.splitlines():
        m = _HEAD.match(line)
        if not m:
            continue
        text = m.group(2).split("{")[0].strip()      # drop pandoc {#anchor}
        text = _NUM.sub("", text).strip()
        out.append((len(m.group(1)), text))
    return out


def load_template_headings(section_stem):
    """Headings expected for a section, read from templates/<stem>.md."""
    return extract_headings((TEMPLATES / f"{section_stem}.md").read_text())


def _blocks(md_text):
    """Yield (level, text, body) per heading — body is the text until the next heading."""
    lines = md_text.splitlines()
    heads = [(i, _HEAD.match(l)) for i, l in enumerate(lines)]
    heads = [(i, m) for i, m in heads if m]
    for k, (i, m) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        text = _NUM.sub("", m.group(2).split("{")[0].strip()).strip()
        body = "\n".join(lines[i + 1:end])
        yield len(m.group(1)), text, body


def _has_na(body):
    return bool(_NA.search(body)) or "not applicable" in body.lower()


def validate_section(section_md, template_headings, in_scope):
    """Return a list of issue strings; empty means the section is structurally valid."""
    issues = []
    present = {t for _, t in extract_headings(section_md)}
    for _lvl, text in template_headings:
        if text not in present:
            issues.append(f"missing heading: {text!r}")
    if not in_scope:
        for lvl, text, body in _blocks(section_md):
            if lvl >= 2 and not _has_na(body):
                issues.append(f"out-of-scope subitem not marked N/A: {text!r}")
    return issues


# section-number -> template stem
STEMS = {
    "1": "01-object-overview", "2": "02-development-description",
    "3": "03-technical-information", "4": "04-report-details",
    "5": "05-enhancement-details", "6": "06-form-details",
    "7": "07-workflow-details", "8": "08-conversion-details",
    "9": "09-interface-details", "10": "10-data-descriptions",
    "11": "11-usage-details", "12": "12-unit-test", "13": "13-appendix",
}


def validate_app(app_dir):
    """Validate every section file under <app>/output/sections against its template,
    using <app>/output/manifest.json to decide in-scope vs out-of-scope (status).
    Returns {section_no: [issues]}."""
    import json
    app = pathlib.Path(app_dir)
    manifest = json.loads((app / "output" / "manifest.json").read_text())
    sec_dir = app / "output" / "sections"
    results = {}
    for s in manifest["sections"]:
        no = s["no"]
        stem = STEMS[no]
        in_scope = s.get("status") == "author"
        f = sec_dir / f"{stem}.md"
        if not f.exists():
            results[no] = [f"missing section file: {f.name}"]
            continue
        results[no] = validate_section(f.read_text(),
                                       load_template_headings(stem), in_scope)
    return results


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    res = validate_app(app_dir)
    bad = {k: v for k, v in res.items() if v}
    for no in sorted(res, key=lambda x: int(x)):
        mark = "OK " if not res[no] else "FAIL"
        print(f"[{mark}] Section {no}: {len(res[no])} issue(s)")
        for i in res[no][:8]:
            print(f"        - {i}")
    sys.exit(1 if bad else 0)
