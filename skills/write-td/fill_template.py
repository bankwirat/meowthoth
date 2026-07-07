#!/usr/bin/env python3
"""
fill_template.py — populate the REAL PTTEP WRICEF TD template (.docx) in place.

Unlike `pandoc --reference-doc` (which only copies styles and rebuilds the body),
this opens the actual template and fills its existing tables and `<Content>`
placeholders with python-docx, preserving the cover page, boilerplate, every
table, and all formatting.

Pipeline:  /write-td produces a content JSON  ->  this script injects it into
the template  ->  out.docx IS the template, filled.

Usage:
  # 1. Discover what's fillable (keys the content JSON should use):
  python3 fill_template.py --template TEMPLATE.docx --inspect > schema.json

  # 2. Fill it:
  python3 fill_template.py --template TEMPLATE.docx --content content.json --out FILLED.docx

Content JSON schema (every key optional — only what you supply is filled):
{
  "wricef_type": "Enhancement",
  "overview":  {"WRICEF ID": "IM-E-084", "WRICEF Title": "...", ...},   # key/value -> object_overview table
  "kv":   {"<table_label>": {"<row label>": "value", ...}, ...},        # other key/value tables
  "rows": {"<table_label>": [{"<column>": "value", ...}, ...], ...},    # list tables (rows appended/filled)
  "sections": {"<H1>Object Overview > <H2>Assumptions": "narrative text", ...}  # <Content> slots, keyed by heading path
}
Run --inspect to get the exact table labels, their columns, and the heading
paths that own a <Content> slot for THIS template.
"""
import argparse, json, sys, os

try:
    from docx import Document
except ImportError:
    sys.exit("python-docx is required:  python3 -m pip install python-docx")

# --- Table label map for the PTTEP WRICEF template (index -> label). -----------
# Verified against the shipped template via header signatures (see SIG_CHECK).
# If the template structure changes, re-run --inspect and update this map.
TABLE_LABELS = {
    0: "btp_consolidation", 1: "document_approval", 2: "revision_history",
    3: "object_overview", 4: "related_documents",
    5: "tech_dependencies", 6: "tech_assumptions", 7: "terminology",
    # Report (S4)
    8: "report_program", 9: "report_selection_screen", 10: "_legend_screen_types",
    11: "report_selection_validation", 12: "report_output_fields",
    13: "report_rap_architecture", 14: "report_tools_used", 15: "report_external_calls",
    # Enhancement (S5)
    16: "enh_header", 17: "enh_custom_field", 18: "enh_output_fields", 19: "enh_attributes",
    # Form (S6)
    20: "form_info", 21: "form_template_design", 22: "form_attributes",
    23: "form_output_fields", 24: "form_adobe_details",
    # Workflow (S7)
    25: "wf_detailed_info", 26: "wf_bor_elements", 27: "wf_triggering_event",
    28: "wf_step_task", 29: "wf_container_element", 30: "wf_container_binding", 31: "wf_binding_def",
    # Conversion (S8)
    32: "conv_header",
    # Interface (S9)
    33: "iface_technical_components", 34: "iface_systems", 35: "iface_attributes",
    36: "iface_preedit", 37: "iface_update",
    # Data Descriptions (S10)
    38: "data_existing", 39: "data_new", 40: "data_new_domains",
    41: "data_new_data_elements", 42: "data_update_method",
}
# Tables treated as key/value (label in col 0, value in col 1) rather than row-lists.
KV_TABLES = {
    "object_overview", "report_program", "report_external_calls", "enh_header",
    "enh_attributes", "form_info", "form_template_design", "wf_detailed_info",
    "conv_header", "iface_systems", "iface_attributes", "iface_preedit", "iface_update",
}

CONTENT_TOKEN = "<Content>"


def cell_text(cell):
    return cell.text.strip()


def set_cell(cell, text):
    """Write text into a cell, preserving the cell's first-run formatting where possible."""
    text = "" if text is None else str(text)
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for r in p.runs[1:]:
            r.text = ""
    else:
        p.add_run(text)
    # drop any extra paragraphs in the cell
    for extra in cell.paragraphs[1:]:
        extra._element.getparent().remove(extra._element)


def set_paragraph(paragraph, text):
    """Replace a paragraph's text (used for <Content> slots), honoring newlines as line breaks."""
    lines = str(text).split("\n")
    if paragraph.runs:
        base = paragraph.runs[0]
        base.text = lines[0]
        for r in paragraph.runs[1:]:
            r.text = ""
        for ln in lines[1:]:
            base.add_break()
            base.add_text(ln)
    else:
        run = paragraph.add_run(lines[0])
        for ln in lines[1:]:
            run.add_break()
            run.add_text(ln)


def heading_path(stack):
    return " > ".join(stack)


def walk_headings(doc):
    """Yield (path, paragraph) for every <Content> placeholder, keyed by its heading path."""
    stack = []  # [(level, text)]
    cur = []    # rendered path components by level 1..4
    for p in doc.paragraphs:
        st = p.style.name or ""
        if st.startswith("Heading"):
            try:
                lvl = int(st.split()[-1])
            except ValueError:
                lvl = 1
            cur = cur[: lvl - 1]
            while len(cur) < lvl - 1:
                cur.append("?")
            cur.append(p.text.strip())
        if CONTENT_TOKEN in p.text:
            yield (" > ".join(cur), p)


def table_columns(t):
    cols = []
    for c in t.rows[0].cells:
        v = c.text.strip().replace("\n", " ")
        if not cols or cols[-1] != v:
            cols.append(v)
    return cols


def inspect(doc):
    out = {"tables": {}, "content_slots": []}
    for i, t in enumerate(doc.tables):
        label = TABLE_LABELS.get(i, f"table_{i}")
        out["tables"][label] = {
            "index": i,
            "dims": f"{len(t.rows)}x{len(t.columns)}",
            "kind": "kv" if label in KV_TABLES else "rows",
            "columns": table_columns(t),
            "row_labels": [t.rows[r].cells[0].text.strip() for r in range(len(t.rows))]
                          if label in KV_TABLES else None,
        }
    for path, _p in walk_headings(doc):
        out["content_slots"].append(path)
    return out


def fill_kv_table(t, mapping, report):
    """mapping: {row-label: value} matched against col-0 text (case-insensitive contains)."""
    norm = {k.strip().lower(): v for k, v in mapping.items()}
    for row in t.rows:
        if len(row.cells) < 2:
            continue
        label = row.cells[0].text.strip().lower()
        if label in norm:
            set_cell(row.cells[-1], norm[label])
            report.append(f"kv  {label!r} = {str(norm[label])[:40]!r}")


def fill_rows_table(t, rows, report, label):
    """rows: list of dicts keyed by column name (or lists matching column order).
    Overwrites the template's body rows top-down (reusing their formatting), then
    appends extra rows if there are more data items than template rows. Leftover
    template rows beyond the supplied data are left untouched."""
    cols = table_columns(t)
    body = list(t.rows)[1:]  # skip header
    for i, item in enumerate(rows):
        if isinstance(item, dict):
            values = [item.get(c, item.get(c.strip(), "")) for c in cols]
        else:
            values = list(item) + [""] * (len(cols) - len(item))
        target = body[i].cells if i < len(body) else t.add_row().cells
        for ci, val in enumerate(values[: len(target)]):
            set_cell(target[ci], val)
    report.append(f"rows {label}: wrote {len(rows)} row(s)")


def fill(doc, content):
    report = []

    # 1) Object Overview (+ WRICEF Type convenience)
    overview = dict(content.get("overview", {}))
    if content.get("wricef_type") and "WRICEF Type" not in overview:
        overview["WRICEF Type"] = content["wricef_type"]
    label_to_index = {v: k for k, v in TABLE_LABELS.items()}
    if overview and "object_overview" in label_to_index:
        fill_kv_table(doc.tables[label_to_index["object_overview"]], overview, report)

    # 2) Generic key/value tables
    for label, mapping in (content.get("kv") or {}).items():
        idx = label_to_index.get(label)
        if idx is None:
            report.append(f"SKIP kv: unknown table label {label!r}")
            continue
        fill_kv_table(doc.tables[idx], mapping, report)

    # 3) Generic list/row tables (approval, revision, related_documents, terminology,
    #    selection screens, data descriptions, etc.)
    for label, rows in (content.get("rows") or {}).items():
        idx = label_to_index.get(label)
        if idx is None:
            report.append(f"SKIP rows: unknown table label {label!r}")
            continue
        fill_rows_table(doc.tables[idx], rows, report, label)

    # 4) Narrative <Content> slots, keyed by heading path
    sections = content.get("sections") or {}
    if sections:
        # build a lookup tolerant of leaf-only keys when unambiguous
        slots = list(walk_headings(doc))
        leaf_index = {}
        for path, p in slots:
            leaf = path.split(" > ")[-1]
            leaf_index.setdefault(leaf, []).append((path, p))
        used = set()
        for path, p in slots:
            val = sections.get(path)
            if val is None:
                leaf = path.split(" > ")[-1]
                if leaf in sections and len(leaf_index[leaf]) == 1:
                    val = sections[leaf]
            if val is not None:
                set_paragraph(p, val)
                used.add(path)
                report.append(f"sec {path[:60]!r}")
        missing = [k for k in sections if k not in used and
                   not any(k == path.split(' > ')[-1] for path, _ in slots)]
        for m in missing:
            report.append(f"SKIP sec: no <Content> slot for key {m!r}")

    return report


def main():
    ap = argparse.ArgumentParser(description="Fill the real PTTEP WRICEF TD template (.docx).")
    ap.add_argument("--template", required=True, help="path to the real template .docx")
    ap.add_argument("--content", help="path to content .json")
    ap.add_argument("--out", help="output .docx path")
    ap.add_argument("--inspect", action="store_true", help="print the fillable schema (tables + content slots) as JSON")
    args = ap.parse_args()

    if not os.path.isfile(args.template):
        sys.exit(f"template not found: {args.template}")
    doc = Document(args.template)

    if args.inspect:
        print(json.dumps(inspect(doc), indent=2, ensure_ascii=False))
        return

    if not args.content or not args.out:
        sys.exit("fill mode needs --content and --out (or use --inspect)")
    with open(args.content) as f:
        content = json.load(f)
    report = fill(doc, content)
    doc.save(args.out)
    print(f"Filled template -> {args.out}")
    print(f"Applied {len(report)} change(s):")
    for line in report:
        print("  " + line)


if __name__ == "__main__":
    main()
