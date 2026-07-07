from __future__ import annotations
import argparse
import sys
import yaml
from docx import Document
from docx.shared import Emu, Pt, Inches, Cm
from docx_surgeon.locate import resolve
from docx_surgeon.edit import (
    replace, append_run, append_paragraph_after, insert_heading, insert_image,
)
from docx_surgeon.tables import (
    resolve_table, append_row, set_cell, delete_row, insert_row_at, insert_table,
)
from docx_surgeon.model import SurgeonStop

_UNITS = {"emu": Emu, "pt": Pt, "in": Inches, "cm": Cm}

def _length(op, key):
    """Read an explicit length from `{key}_{emu|pt|in|cm}` — deterministic, no guessing."""
    for unit, fn in _UNITS.items():
        if f"{key}_{unit}" in op:
            return fn(op[f"{key}_{unit}"])
    return None

def _apply(doc, op):
    kind = op["op"]
    if kind == "replace":
        loc = resolve(doc, op["target"], scope=op.get("scope"),
                      near=op.get("near"), occurrence=op.get("occurrence"))
        res = replace(loc, op["new"], strip_markdown=op.get("strip_markdown", False))
        status = "OK" if res.ok and not res.mixed else \
                 ("⚠ MIXED-FORMAT (verify)" if res.mixed else "⚠ FORMAT-LOST")
        return [f"{kind.upper()}  {status}",
                f"    where:    {res.where}",
                f"    changed:  {res.old!r} -> {res.new!r}",
                f"    preserved: {res.preserved.describe()}"]
    if kind == "append_run":
        loc = resolve(doc, op["target"], scope=op.get("scope"),
                      near=op.get("near"), occurrence=op.get("occurrence"))
        fmt = append_run(loc, op["text"])
        return [f"{kind.upper()}  OK",
                f"    where:    {loc.container}",
                f"    appended: {op['text']!r}",
                f"    preserved: {fmt.describe()}"]
    if kind == "append_paragraph_after":
        anchor = resolve(doc, op["anchor"], scope=op.get("scope"),
                         near=op.get("near"), occurrence=op.get("occurrence"))
        para = append_paragraph_after(anchor, op["text"])
        return [f"{kind.upper()}  OK",
                f"    after:    {anchor.container}",
                f"    style:    {para.style.name}",
                f"    text:     {op['text']!r}"]
    if kind == "append_row":
        spec = op["table"]
        ti = resolve_table(doc, header=spec.get("header"), near=spec.get("near"))
        append_row(doc, ti, op["cells"])
        return [f"{kind.upper()}  OK",
                f"    table:    [{ti}] header={spec.get('header')}",
                f"    cells:    {op['cells']!r}"]
    if kind == "set_cell":
        spec = op["table"]
        ti = resolve_table(doc, header=spec.get("header"), near=spec.get("near")) \
            if not isinstance(spec, int) else spec
        set_cell(doc, ti, op["row"], op["col"], op["value"],
                 strip_markdown=op.get("strip_markdown", False))
        return [f"{kind.upper()}  OK",
                f"    table:    [{ti}] cell r{op['row']}c{op['col']}",
                f"    value:    {op['value']!r}"]
    if kind == "delete_row":
        spec = op["table"]
        ti = resolve_table(doc, header=spec.get("header"), near=spec.get("near")) \
            if not isinstance(spec, int) else spec
        delete_row(doc, ti, op["row"], allow_header=op.get("allow_header", False))
        return [f"{kind.upper()}  OK",
                f"    table:    [{ti}] removed row {op['row']}"]
    if kind == "insert_row_at":
        spec = op["table"]
        ti = resolve_table(doc, header=spec.get("header"), near=spec.get("near")) \
            if not isinstance(spec, int) else spec
        insert_row_at(doc, ti, op["index"], op["cells"])
        return [f"{kind.upper()}  OK",
                f"    table:    [{ti}] inserted at {op['index']}",
                f"    cells:    {op['cells']!r}"]
    if kind == "insert_table":
        anchor = resolve(doc, op["anchor"], scope=op.get("scope"),
                         near=op.get("near"), occurrence=op.get("occurrence"))
        ti = insert_table(doc, anchor.paragraph, op["header"], op.get("rows", []),
                          template_table_index=op.get("template_table_index"),
                          strip_markdown=op.get("strip_markdown", False))
        return [f"{kind.upper()}  OK",
                f"    after:    {anchor.container}",
                f"    new table:[{ti}] header={op['header']} rows={len(op.get('rows', []))}"]
    if kind == "insert_heading":
        anchor = resolve(doc, op["anchor"], scope=op.get("scope"),
                         near=op.get("near"), occurrence=op.get("occurrence"))
        para = insert_heading(doc, anchor, op["text"], op["level"])
        return [f"{kind.upper()}  OK",
                f"    after:    {anchor.container}",
                f"    style:    {para.style.name}",
                f"    text:     {op['text']!r}"]
    if kind == "insert_image":
        anchor = resolve(doc, op["anchor"], scope=op.get("scope"),
                         near=op.get("near"), occurrence=op.get("occurrence"))
        mode = op.get("mode", "after")
        para = insert_image(doc, anchor, op["image"], mode=mode,
                            width=_length(op, "width"), height=_length(op, "height"))
        return [f"{kind.upper()}  OK",
                f"    at:       {anchor.container} (mode={mode})",
                f"    image:    {op['image']!r}",
                f"    size:     w={_length(op, 'width')} h={_length(op, 'height')}"]
    raise SurgeonStop(f"unknown op: {kind!r}")

def run(in_path, ops, out_path=None, dry_run=False):
    return _run_single_pass(in_path, ops, out_path, dry_run)

def _run_single_pass(in_path, ops, out_path, dry_run):
    doc = Document(in_path)
    lines = []
    for n, op in enumerate(ops):
        try:
            block = _apply(doc, op)
        except SurgeonStop as e:
            lines.append(f"[{n}] {op.get('op','?').upper()}  STOP: {e}")
            raise SurgeonStop("\n".join(lines)) from e
        lines.append(f"[{n}] " + block[0])
        lines.extend(block[1:])
    if not dry_run:
        target = out_path or in_path.replace(".docx", ".built.docx")
        doc.save(target)
        lines.append(f"SAVED: {target}")
    else:
        lines.append("DRY-RUN: nothing saved")
    return lines

from docx_surgeon.locate import find

def verify(out_path, ops):
    doc = Document(out_path)
    issues = []
    for n, op in enumerate(ops):
        if op["op"] == "replace":
            if op["new"] and not find(doc, op["new"], scope=op.get("scope")):
                issues.append(f"[{n}] replacement text missing: {op['new']!r}")
        if op["op"] == "append_paragraph_after":
            if not any(p.text == op["text"] for p in doc.paragraphs):
                issues.append(f"[{n}] appended paragraph missing: {op['text']!r}")
        if op["op"] == "insert_heading":
            if not any(p.text == op["text"] and p.style.name == f"Heading {op['level']}"
                       for p in doc.paragraphs):
                issues.append(f"[{n}] inserted heading missing: {op['text']!r}")
        if op["op"] == "insert_table":
            want = [h.strip() for h in op["header"]]
            if not any([c.text.strip() for c in t.rows[0].cells] == want for t in doc.tables):
                issues.append(f"[{n}] inserted table header missing: {op['header']!r}")
    n_images = sum(1 for op in ops if op["op"] == "insert_image")
    if n_images and len(doc.inline_shapes) < n_images:
        issues.append(f"expected >= {n_images} inline images, found {len(doc.inline_shapes)}")
    return issues

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--ops", required=True)
    ap.add_argument("--out")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args(argv)
    with open(args.ops, encoding="utf-8") as f:
        ops = yaml.safe_load(f)
    try:
        for line in _run_single_pass(args.inp, ops, args.out, args.dry_run):
            print(line)
    except SurgeonStop as e:
        print(str(e))
        sys.exit(1)
    if args.verify and not args.dry_run:
        target = args.out or args.inp.replace(".docx", ".built.docx")
        for issue in verify(target, ops):
            print("VERIFY:", issue)

if __name__ == "__main__":
    main()
