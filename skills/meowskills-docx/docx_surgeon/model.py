from __future__ import annotations
from dataclasses import dataclass

class SurgeonStop(Exception):
    """Raised when an edit target is missing or ambiguous. Nothing is saved."""

@dataclass(frozen=True)
class RunFmt:
    name: str | None
    size: int | None
    bold: bool | None
    italic: bool | None
    color: str | None

    @classmethod
    def of(cls, run) -> "RunFmt":
        c = run.font.color
        color = None
        try:
            if c is not None and c.type is not None and c.rgb is not None:
                color = str(c.rgb)
        except Exception:
            color = None
        return cls(run.font.name, run.font.size, run.bold, run.italic, color)

    def describe(self) -> str:
        bits = [self.name or "default-font"]
        if self.size:
            bits.append(f"{self.size.pt:g}pt")
        if self.bold:
            bits.append("bold")
        if self.italic:
            bits.append("italic")
        if self.color:
            bits.append(f"#{self.color}")
        return ", ".join(bits)

@dataclass
class Location:
    paragraph: object
    container: str
    kind: str            # body|cell|header|footer
    start: int = 0
    length: int = 0
    table_index: int | None = None
    row: int | None = None
    col: int | None = None
