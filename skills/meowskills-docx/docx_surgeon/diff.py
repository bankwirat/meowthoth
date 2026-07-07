"""Deterministic diff between a Markdown source and a .docx.

No LLM, no fuzzy matching. Tables in the .md are paired to tables in the .docx by
*header signature in document order* (the k-th md table whose header is H maps to
the k-th doc table whose header is H) — exactly how the doc was built, so the
pairing is stable. Rows are then compared by an *ID key* (first column when it is
a non-empty, unique token across the table) and otherwise by a full-row multiset,
yielding only_in_md / only_in_doc / changed. Headings are compared as sets.

The result is a plain dict (JSON-ready) with an ``in_sync`` flag, so "is the doc
still faithful to the source?" becomes one command instead of a throwaway script.
"""
from __future__ import annotations

from collections import Counter, defaultdict

from .mdtable import parse_tables, parse_headings


def _doc_tables(doc):
    """[(header, rows)] for every table in the .docx, header/rows as cell text."""
    out = []
    for t in doc.tables:
        rows = [[c.text.strip() for c in r.cells] for r in t.rows]
        header = rows[0] if rows else []
        body = rows[1:] if rows else []
        out.append((header, body))
    return out


def _sig(header):
    return tuple(h.strip() for h in header)


def _keyed(rows):
    """Return {key: row} if the first column is a usable unique key, else None."""
    keys = [r[0].strip() for r in rows if r]
    nonempty = [k for k in keys if k]
    if not nonempty or len(nonempty) != len(set(nonempty)) or len(nonempty) != len(rows):
        return None
    return {r[0].strip(): r for r in rows}


def _row_diff(md_rows, doc_rows):
    """Compare two row lists. Returns (only_in_md, only_in_doc, changed)."""
    md_keyed = _keyed(md_rows)
    doc_keyed = _keyed(doc_rows)
    if md_keyed is not None and doc_keyed is not None:
        only_md = [md_keyed[k] for k in md_keyed if k not in doc_keyed]
        only_doc = [doc_keyed[k] for k in doc_keyed if k not in md_keyed]
        changed = []
        for k in md_keyed:
            if k in doc_keyed and md_keyed[k] != doc_keyed[k]:
                changed.append({"key": k, "md": md_keyed[k], "doc": doc_keyed[k]})
        return only_md, only_doc, changed
    # fallback: order-insensitive multiset comparison on whole rows
    md_c = Counter(tuple(r) for r in md_rows)
    doc_c = Counter(tuple(r) for r in doc_rows)
    only_md = [list(r) for r in (md_c - doc_c).elements()]
    only_doc = [list(r) for r in (doc_c - md_c).elements()]
    return only_md, only_doc, []


def diff_md_docx(doc, md_text: str) -> dict:
    md_tables = parse_tables(md_text)
    doc_tables = _doc_tables(doc)

    # group doc tables by header signature, preserving order
    doc_by_sig: dict[tuple, list] = defaultdict(list)
    for idx, (hdr, body) in enumerate(doc_tables):
        doc_by_sig[_sig(hdr)].append((idx, body))
    used = defaultdict(int)

    table_reports = []
    for mt in md_tables:
        sig = _sig(mt.header)
        bucket = doc_by_sig.get(sig, [])
        k = used[sig]
        matched = bucket[k] if k < len(bucket) else None
        used[sig] += 1
        if matched is None:
            table_reports.append({
                "header": list(mt.header), "doc_index": None, "status": "missing_in_doc",
                "only_in_md": mt.rows, "only_in_doc": [], "changed": [],
            })
            continue
        doc_idx, doc_body = matched
        only_md, only_doc, changed = _row_diff(mt.rows, doc_body)
        status = "in_sync" if not (only_md or only_doc or changed) else "diverged"
        table_reports.append({
            "header": list(mt.header), "doc_index": doc_idx, "status": status,
            "only_in_md": only_md, "only_in_doc": only_doc, "changed": changed,
        })

    # doc tables never matched by any md table
    extra_doc = []
    for sig, bucket in doc_by_sig.items():
        for k, (doc_idx, body) in enumerate(bucket):
            if k >= used.get(sig, 0):
                extra_doc.append({"header": list(sig), "doc_index": doc_idx, "rows": body})

    md_h = [(h.level, h.text) for h in parse_headings(md_text)]
    doc_h = [(int(p.style.name[-1]), p.text.strip())
             for p in doc.paragraphs if p.style.name.startswith("Heading")]
    md_hset, doc_hset = set(md_h), set(doc_h)
    heading_report = {
        "only_in_md": [{"level": lv, "text": tx} for lv, tx in md_h if (lv, tx) not in doc_hset],
        "only_in_doc": [{"level": lv, "text": tx} for lv, tx in doc_h if (lv, tx) not in md_hset],
    }

    in_sync = (
        all(t["status"] == "in_sync" for t in table_reports)
        and not extra_doc
        and not heading_report["only_in_md"]
        and not heading_report["only_in_doc"]
    )
    return {
        "in_sync": in_sync,
        "summary": {
            "md_tables": len(md_tables), "doc_tables": len(doc_tables),
            "tables_diverged": sum(1 for t in table_reports if t["status"] != "in_sync"),
            "rows_only_in_md": sum(len(t["only_in_md"]) for t in table_reports),
            "rows_only_in_doc": sum(len(t["only_in_doc"]) for t in table_reports),
            "rows_changed": sum(len(t["changed"]) for t in table_reports),
            "headings_only_in_md": len(heading_report["only_in_md"]),
            "headings_only_in_doc": len(heading_report["only_in_doc"]),
        },
        "tables": table_reports,
        "extra_doc_tables": extra_doc,
        "headings": heading_report,
    }
