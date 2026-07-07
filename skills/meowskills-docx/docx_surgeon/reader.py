"""Read a .docx into a structured, LLM-consumable map (paragraphs, tables, headers/footers)."""
from __future__ import annotations


def read_structure(doc, grep: str | None = None) -> dict:
    out = {"paragraphs": [], "tables": [], "headers_footers": []}
    for i, p in enumerate(doc.paragraphs):
        t = p.text
        if grep and grep not in t:
            continue
        out["paragraphs"].append(
            {"index": i, "style": p.style.name, "runs": len(p.runs), "text": t}
        )
    for ti, tb in enumerate(doc.tables):
        header = [c.text.strip() for c in tb.rows[0].cells]
        data = [[c.text for c in r.cells] for r in tb.rows]
        if grep and grep not in header and not any(grep in " ".join(r) for r in data):
            continue
        out["tables"].append(
            {"index": ti, "rows": len(tb.rows), "cols": len(tb.columns),
             "header": header, "data": data}
        )
    for si, sec in enumerate(doc.sections):
        for p in sec.header.paragraphs:
            if p.text.strip() and (not grep or grep in p.text):
                out["headers_footers"].append({"where": f"header(sec{si})", "text": p.text})
        for p in sec.footer.paragraphs:
            if p.text.strip() and (not grep or grep in p.text):
                out["headers_footers"].append({"where": f"footer(sec{si})", "text": p.text})
    return out
