from __future__ import annotations
from docx.oxml.ns import qn
from .model import Location, SurgeonStop

def _full(p) -> str:
    return "".join(r.text for r in p.runs)

def _iter_paragraphs(doc):
    for i, p in enumerate(doc.paragraphs):
        yield ("body", f"{p.style.name} (para {i})", p, {})
    for ti, t in enumerate(doc.tables):
        for ri, row in enumerate(t.rows):
            for ci, cell in enumerate(row.cells):
                for p in cell.paragraphs:
                    yield ("cell", f"table[{ti}] r{ri}c{ci}", p,
                           {"table_index": ti, "row": ri, "col": ci})
    for si, sec in enumerate(doc.sections):
        for p in sec.header.paragraphs:
            yield ("header", f"header(sec{si})", p, {})
        for p in sec.footer.paragraphs:
            yield ("footer", f"footer(sec{si})", p, {})

def find(doc, target, scope=None):
    locs = []
    for kind, label, p, meta in _iter_paragraphs(doc):
        if scope == "heading" and not p.style.name.startswith("Heading"):
            continue
        if scope in ("body", "cell", "header", "footer") and kind != scope:
            continue
        full = _full(p)
        start = 0
        while True:
            i = full.find(target, start)
            if i < 0:
                break
            locs.append(Location(p, label, kind, i, len(target),
                                 meta.get("table_index"), meta.get("row"), meta.get("col")))
            start = i + max(1, len(target))
    return locs

def document_positions(doc):
    """Map every body-level paragraph AND table element to a single document-order
    index, so a paragraph's position and a table's position are directly comparable
    (needed to rank tables by a `near` paragraph anchor)."""
    pos = {}
    i = 0
    for el in doc.element.body.iter():
        if el.tag in (qn("w:p"), qn("w:tbl")):
            pos[el] = i
            i += 1
    return pos

def _order(doc, paragraph):
    all_p = doc.element.body.findall(".//" + qn("w:p"))
    try:
        return all_p.index(paragraph._p)
    except ValueError:
        return 1 << 30

def resolve(doc, target, scope=None, near=None, occurrence=None):
    locs = find(doc, target, scope)
    if not locs:
        raise SurgeonStop(f"target not found: {target!r}")
    if near is not None:
        anchors = find(doc, near)
        if len(anchors) != 1:
            raise SurgeonStop(f"near anchor not unique: {near!r} ({len(anchors)} matches)")
        ai = _order(doc, anchors[0].paragraph)
        return sorted(locs, key=lambda L: abs(_order(doc, L.paragraph) - ai))[0]
    if occurrence is not None:
        if not (1 <= occurrence <= len(locs)):
            raise SurgeonStop(f"occurrence {occurrence} out of range 1..{len(locs)}")
        return locs[occurrence - 1]
    if len(locs) > 1:
        where = "; ".join(L.container for L in locs)
        raise SurgeonStop(f"target {target!r} found {len(locs)} times: {where}")
    return locs[0]
