from __future__ import annotations
import os
from dataclasses import dataclass
from .model import RunFmt, Location, SurgeonStop
from .mdstrip import strip_md

@dataclass
class ReplaceResult:
    old: str
    new: str
    preserved: RunFmt
    mixed: bool
    ok: bool
    span: list
    where: str

def _bounds(runs):
    out = []; pos = 0
    for r in runs:
        out.append((pos, pos + len(r.text))); pos += len(r.text)
    return out

def replace(location: Location, new: str, strip_markdown: bool = False) -> ReplaceResult:
    if strip_markdown:
        new = strip_md(new)
    runs = location.paragraph.runs
    bounds = _bounds(runs)
    s, e = location.start, location.start + location.length
    span = [i for i, (a, b) in enumerate(bounds) if a < e and b > s]
    fr, lr = span[0], span[-1]
    preserved = RunFmt.of(runs[fr])
    mixed = any(RunFmt.of(runs[i]) != preserved for i in span)
    old = "".join(r.text for r in runs)[s:e]
    fa, _ = bounds[fr]; la, _ = bounds[lr]
    prefix = runs[fr].text[: s - fa]
    suffix = runs[lr].text[e - la:]
    if fr == lr:
        runs[fr].text = prefix + new + suffix
    else:
        runs[fr].text = prefix + new
        for i in span[1:-1]:
            runs[i].text = ""
        runs[lr].text = suffix
    ok = RunFmt.of(runs[fr]) == preserved
    return ReplaceResult(old, new, preserved, mixed, ok, span, location.container)

import copy
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

def append_run(location: Location, text: str, ref_run=None) -> RunFmt:
    p = location.paragraph
    ref = ref_run or (p.runs[-1] if p.runs else None)
    r = p.add_run(text)
    if ref is not None:
        rpr = ref._r.find(qn("w:rPr"))
        if rpr is not None:
            r._r.insert(0, copy.deepcopy(rpr))
    return RunFmt.of(r)

def _clone_paragraph_after(anchor_p, parent, text):
    new_p = copy.deepcopy(anchor_p)
    anchor_p.addnext(new_p)
    para = Paragraph(new_p, parent)
    runs = para.runs
    if not runs:
        para.add_run(text)
    else:
        runs[0].text = text
        for extra in runs[1:]:
            extra._r.getparent().remove(extra._r)
    return para


def insert_heading(doc, anchor: Location, text: str, level: int):
    """Insert a ``Heading {level}`` paragraph after ``anchor``.

    Deterministic style preservation: clone the first existing paragraph whose
    style is ``Heading {level}`` (inherits font/size/spacing exactly). If the doc
    has no heading at that level yet, fall back to the named style.
    """
    style_name = f"Heading {level}"
    tmpl = next((p for p in doc.paragraphs if p.style.name == style_name), None)
    parent = anchor.paragraph._parent
    if tmpl is not None:
        return _clone_paragraph_after(anchor.paragraph._p, parent, text)
    para = _clone_paragraph_after(anchor.paragraph._p, parent, text)
    para.style = style_name
    return para


def append_paragraph_after(anchor: Location, text: str):
    a = anchor.paragraph
    new_p = copy.deepcopy(a._p)
    a._p.addnext(new_p)
    para = Paragraph(new_p, a._parent)
    runs = para.runs
    if not runs:
        para.add_run(text)
        return para
    runs[0].text = text
    for extra in runs[1:]:
        extra._r.getparent().remove(extra._r)
    return para


def _clear_runs(para):
    for r in list(para.runs):
        r._r.getparent().remove(r._r)


def insert_image(doc, anchor: Location, image_path, mode="after", width=None, height=None):
    """Place a real inline image at ``anchor``. Deterministic: fixed image bytes,
    explicit anchor, explicit size (EMU) — nothing inferred.

    mode='after'   -> clone the anchor paragraph (keeps its style/alignment), clear
                      its text, drop the picture in. Good for adding a figure below a caption.
    mode='replace' -> replace the anchor paragraph's text with the picture in place
                      (keeps that paragraph's pPr). Good for filling a "แนบภายหลัง" placeholder.

    width/height are ``docx.shared.Length`` (EMU) or None for the image's natural size.
    """
    if mode not in ("after", "replace"):
        raise SurgeonStop(f"insert_image mode must be after|replace, got {mode!r}")
    if not os.path.isfile(image_path):
        raise SurgeonStop(f"image file not found: {image_path!r}")
    if mode == "replace":
        para = anchor.paragraph
        _clear_runs(para)
    else:
        new_p = copy.deepcopy(anchor.paragraph._p)
        anchor.paragraph._p.addnext(new_p)
        para = Paragraph(new_p, anchor.paragraph._parent)
        _clear_runs(para)
    run = para.add_run()
    run.add_picture(image_path, width=width, height=height)
    return para
