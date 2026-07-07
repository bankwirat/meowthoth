from __future__ import annotations
import copy
from docx.oxml.ns import qn
from docx.table import Table
from .model import SurgeonStop
from .locate import find, document_positions
from .mdstrip import strip_md

def resolve_table(doc, header=None, near=None) -> int:
    cands = []
    for ti, t in enumerate(doc.tables):
        hdr = [c.text.strip() for c in t.rows[0].cells]
        if header is None or hdr == [h.strip() for h in header]:
            cands.append(ti)
    if not cands:
        raise SurgeonStop(f"table not found: header={header}")
    if len(cands) > 1:
        if near is None:
            raise SurgeonStop(f"table ambiguous ({len(cands)}), add 'near'")
        anchors = find(doc, near)
        if len(anchors) != 1:
            raise SurgeonStop(f"table 'near' anchor not unique: {near!r}")
        # rank by distance in a UNIFIED document-order index (paragraphs + tables),
        # so "nearest table to this heading" is actually meaningful.
        pos = document_positions(doc)
        ai = pos.get(anchors[0].paragraph._p, 1 << 30)
        cands.sort(key=lambda ti: abs(pos.get(doc.tables[ti]._tbl, 1 << 30) - ai))
    return cands[0]

def _fill_cell(cell, val):
    """Write ``val`` into a cell, keeping the first run's format and dropping the rest.

    Same run-preserving technique used everywhere: overwrite run[0].text, delete
    trailing runs/paragraphs so the cell holds exactly one formatted run.
    """
    para = cell.paragraphs[0]
    if para.runs:
        para.runs[0].text = val
        for extra in para.runs[1:]:
            extra._r.getparent().remove(extra._r)
    else:
        para.add_run(val)
    for extra in cell.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)


def _fill_row(row, cells):
    for ci, val in enumerate(cells):
        _fill_cell(row.cells[ci], val)


def append_row(doc, table_index: int, cells):
    t = doc.tables[table_index]
    ncols = len(t.columns)
    if len(cells) != ncols:
        raise SurgeonStop(f"cells count {len(cells)} != columns {ncols}")
    template = t.rows[-1]._tr
    new_tr = copy.deepcopy(template)
    template.addnext(new_tr)
    row = t.rows[-1]
    _fill_row(row, cells)
    return row


def set_cell(doc, table_index: int, row: int, col: int, value, strip_markdown=False):
    """Overwrite a single cell addressed by (row, col) — no target-uniqueness needed.

    Coordinate-addressed, so a value that repeats across the table (``IconButton``)
    is never ambiguous the way a text ``replace`` would be. Format is preserved.
    """
    t = doc.tables[table_index]
    if not (0 <= row < len(t.rows)):
        raise SurgeonStop(f"row {row} out of range 0..{len(t.rows) - 1}")
    if not (0 <= col < len(t.columns)):
        raise SurgeonStop(f"col {col} out of range 0..{len(t.columns) - 1}")
    if strip_markdown:
        value = strip_md(value)
    _fill_cell(t.rows[row].cells[col], value)
    return t.rows[row].cells[col]


def delete_row(doc, table_index: int, row: int, allow_header=False):
    """Remove one row. Refuses the header row (row 0) unless ``allow_header``."""
    t = doc.tables[table_index]
    if not (0 <= row < len(t.rows)):
        raise SurgeonStop(f"row {row} out of range 0..{len(t.rows) - 1}")
    if len(t.rows) <= 1:
        raise SurgeonStop("refusing to delete the only row in the table")
    if row == 0 and not allow_header:
        raise SurgeonStop("refusing to delete header row 0 (set allow_header: true)")
    tr = t.rows[row]._tr
    tr.getparent().remove(tr)


def insert_row_at(doc, table_index: int, index: int, cells):
    """Insert a new row at ``index`` (1..len), cloning a body row's borders/widths.

    ``index`` must be >= 1 (never before the header). ``index == len(rows)`` appends.
    """
    t = doc.tables[table_index]
    ncols = len(t.columns)
    if len(cells) != ncols:
        raise SurgeonStop(f"cells count {len(cells)} != columns {ncols}")
    nrows = len(t.rows)
    if not (1 <= index <= nrows):
        raise SurgeonStop(f"index {index} out of range 1..{nrows}")
    # clone the nearest body row as the structural template
    template_tr = t.rows[min(max(index, 1), nrows - 1)]._tr if nrows > 1 else t.rows[-1]._tr
    new_tr = copy.deepcopy(template_tr)
    if index == nrows:
        t.rows[-1]._tr.addnext(new_tr)
    else:
        t.rows[index]._tr.addprevious(new_tr)
    _fill_row(t.rows[index], cells)
    return t.rows[index]


def insert_table(doc, anchor_paragraph, header, rows, template_table_index=None,
                 strip_markdown=False):
    """Create a NEW table after ``anchor_paragraph`` by cloning an existing table.

    Formatting is preserved deterministically: the cloned ``<w:tbl>`` carries the
    template's style, borders, and column widths. The clone is trimmed to a single
    (header) row, re-headed, then ``append_row`` fills each data row. If no
    ``template_table_index`` is given, the first table with a matching column count
    is used; failing that, the first table in the doc.
    """
    if not doc.tables:
        raise SurgeonStop("insert_table needs at least one existing table to clone")
    ncols = len(header)
    if template_table_index is None:
        by_cols = [ti for ti, t in enumerate(doc.tables) if len(t.columns) == ncols]
        template_table_index = by_cols[0] if by_cols else 0
    tmpl = doc.tables[template_table_index]._tbl
    new_tbl = copy.deepcopy(tmpl)
    # trim clone down to exactly its first row (the header)
    trs = new_tbl.findall(qn("w:tr"))
    for tr in trs[1:]:
        new_tbl.remove(tr)
    anchor_paragraph._p.addnext(new_tbl)
    # locate the freshly-inserted table by element identity
    new_index = next(ti for ti, t in enumerate(doc.tables) if t._tbl is new_tbl)
    t = doc.tables[new_index]
    if len(t.columns) != ncols:
        raise SurgeonStop(
            f"template table [{template_table_index}] has {len(t.columns)} cols, header has {ncols}")
    prep = (lambda v: strip_md(v)) if strip_markdown else (lambda v: v)
    _fill_row(t.rows[0], [prep(h) for h in header])
    for r in rows:
        if len(r) != ncols:
            raise SurgeonStop(f"row {r!r} has {len(r)} cells != {ncols} columns")
        append_row(doc, new_index, [prep(c) for c in r])
    return new_index
