"""Deterministic Markdown parser for docx-surgeon.

Pure regex/line scanning — no rendering, no LLM. Turns Markdown text into the
three block kinds the engine cares about: headings, pipe-tables, and paragraphs.
Table cells and heading text are inline-stripped (via ``strip_inline``) so what you
get is the *underlying words* without emphasis marks, while leading numbers like
``2.0.1`` survive. This is the single source that
both the ``diff`` command and table ingest consume, so their view of the source
is always identical.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .mdstrip import strip_inline

_HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_SEP_CELL = re.compile(r"^\s*:?-{1,}:?\s*$")


@dataclass
class MdHeading:
    level: int
    text: str


@dataclass
class MdTable:
    header: list[str]
    rows: list[list[str]] = field(default_factory=list)


def _split_row(line: str) -> list[str]:
    """Split a Markdown table row into stripped cell texts.

    Handles optional leading/trailing pipes and escaped ``\\|`` inside cells.
    """
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    # split on unescaped pipes
    cells = re.split(r"(?<!\\)\|", s)
    return [strip_inline(c.replace("\\|", "|")).strip() for c in cells]


def _is_separator(line: str) -> bool:
    s = line.strip()
    if "|" not in s and not _SEP_CELL.match(s):
        return False
    parts = [p for p in re.split(r"(?<!\\)\|", s.strip("|")) if p.strip() != ""]
    return bool(parts) and all(_SEP_CELL.match(p) for p in parts)


def _looks_like_row(line: str) -> bool:
    return "|" in line and line.strip() != ""


def parse_tables(text: str) -> list[MdTable]:
    """Return every GitHub-style pipe table, in document order.

    A table is a header line, a separator line (``---``), then zero+ body rows.
    """
    lines = text.splitlines()
    tables: list[MdTable] = []
    i = 0
    n = len(lines)
    while i < n:
        if _looks_like_row(lines[i]) and i + 1 < n and _is_separator(lines[i + 1]):
            header = _split_row(lines[i])
            ncols = len(header)
            rows: list[list[str]] = []
            j = i + 2
            while j < n and _looks_like_row(lines[j]) and not _is_separator(lines[j]):
                cells = _split_row(lines[j])
                # normalise ragged rows to the header width
                if len(cells) < ncols:
                    cells += [""] * (ncols - len(cells))
                elif len(cells) > ncols:
                    cells = cells[:ncols]
                rows.append(cells)
                j += 1
            tables.append(MdTable(header=header, rows=rows))
            i = j
        else:
            i += 1
    return tables


def parse_headings(text: str) -> list[MdHeading]:
    """Return every ATX heading (``#``..``######``), Markdown-stripped."""
    out: list[MdHeading] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING.match(line)
        if m:
            out.append(MdHeading(level=len(m.group(1)), text=strip_inline(m.group(2)).strip()))
    return out
