#!/usr/bin/env python3
"""agent.py — docx-surgeon as a single agent tool.

Subcommands (all print JSON to stdout for the LLM to consume):
  read  (-r)  --in FILE [--grep TEXT]         -> document structure (paragraphs/tables/headers)
  find        --in FILE --target TEXT [--scope S]  -> match locations (exit 2 if not exactly one)
  diff        --in FILE --md MD [--strict]     -> deterministic md<->docx divergence report
  apply       --in FILE --ops OPS [--out OUT] [--dry-run] [--verify]  -> per-op report
  emit        --in FILE --out OUT              -> write a byte-for-byte copy of a finished doc

Exit codes: 0 ok · 1 STOP (ambiguous/missing target during apply; nothing saved) ·
            2 find != 1 match · 3 diff --strict found divergence.

Run with python3 (PYTHONPATH=.): `python3 agent.py ...`.
"""
from __future__ import annotations
import argparse
import json
import shutil
import sys

import yaml
from docx import Document

from docx_surgeon.reader import read_structure
from docx_surgeon.locate import find
from docx_surgeon.diff import diff_md_docx
from docx_surgeon.model import SurgeonStop
from apply_ops import run as apply_run, verify as apply_verify


def _emit(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def cmd_read(a):
    _emit(read_structure(Document(a.inp), grep=a.grep))


def cmd_find(a):
    locs = find(Document(a.inp), a.target, scope=a.scope)
    status = "ok" if len(locs) == 1 else ("not_found" if not locs else "ambiguous")
    _emit({
        "target": a.target, "count": len(locs), "status": status,
        "matches": [{"container": L.container, "kind": L.kind, "start": L.start} for L in locs],
    })
    if status != "ok":
        sys.exit(2)


def cmd_diff(a):
    with open(a.md, encoding="utf-8") as f:
        md_text = f.read()
    report = diff_md_docx(Document(a.inp), md_text)
    _emit(report)
    if a.strict and not report["in_sync"]:
        sys.exit(3)


def cmd_emit(a):
    shutil.copyfile(a.inp, a.out)
    _emit({"status": "ok", "emitted": a.out})


def cmd_apply(a):
    with open(a.ops, encoding="utf-8") as f:
        ops = yaml.safe_load(f)
    try:
        report = apply_run(a.inp, ops, out_path=a.out, dry_run=a.dry_run)
    except SurgeonStop as e:
        _emit({"status": "STOP", "detail": str(e)})
        sys.exit(1)
    issues = []
    if a.verify and not a.dry_run:
        target = a.out or a.inp.replace(".docx", ".built.docx")
        issues = apply_verify(target, ops)
    _emit({"status": "ok", "report": report, "verify_issues": issues})


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("-r", "--read"):
        argv[0] = "read"
    ap = argparse.ArgumentParser(prog="agent.py", description="docx-surgeon agent tool")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("read", help="dump document structure as JSON")
    r.add_argument("--in", dest="inp", required=True)
    r.add_argument("--grep", help="only paragraphs/tables containing this text")
    r.set_defaults(func=cmd_read)

    f = sub.add_parser("find", help="locate a target; exit 2 unless exactly one match")
    f.add_argument("--in", dest="inp", required=True)
    f.add_argument("--target", required=True)
    f.add_argument("--scope", choices=["heading", "table", "body", "header", "footer"])
    f.set_defaults(func=cmd_find)

    d = sub.add_parser("diff", help="deterministic md<->docx divergence report")
    d.add_argument("--in", dest="inp", required=True)
    d.add_argument("--md", required=True)
    d.add_argument("--strict", action="store_true", help="exit 3 if not in sync")
    d.set_defaults(func=cmd_diff)

    e = sub.add_parser("emit", help="write a byte-for-byte copy of a finished doc")
    e.add_argument("--in", dest="inp", required=True)
    e.add_argument("--out", required=True)
    e.set_defaults(func=cmd_emit)

    p = sub.add_parser("apply", help="apply a YAML ops file")
    p.add_argument("--in", dest="inp", required=True)
    p.add_argument("--ops", required=True)
    p.add_argument("--out")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--verify", action="store_true")
    p.set_defaults(func=cmd_apply)

    a = ap.parse_args(argv)
    a.func(a)


if __name__ == "__main__":
    main()
