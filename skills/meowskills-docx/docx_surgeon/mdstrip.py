import re

def strip_inline(t: str) -> str:
    """Strip inline emphasis/code/link marks only — leaves leading numbers/text intact.

    Use for heading text and table cells, where a leading ``1.`` or ``2.0.1`` is
    real content, not a list marker.
    """
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"__(.+?)__", r"\1", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"\1", t)
    t = re.sub(r"`([^`]+)`", r"\1", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", t)
    return t

def strip_md(t: str) -> str:
    t = re.sub(r"^\s*#{1,6}\s+", "", t)
    t = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", t)
    return strip_inline(t)
