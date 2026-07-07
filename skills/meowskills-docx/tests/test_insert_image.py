import struct
import zlib
from docx import Document
from docx.shared import Cm
from tests.fixtures import build_fixture
from docx_surgeon.locate import resolve
from docx_surgeon.edit import insert_image
from docx_surgeon.model import SurgeonStop
import pytest


def _png_bytes(w=1, h=1):
    """Build a valid RGB PNG deterministically (no external file, no remembered blob)."""
    def chunk(typ, data):
        body = typ + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)  # 8-bit, color type 2 (RGB)
    raw = b"".join(b"\x00" + b"\xff\x00\x00" * w for _ in range(h))  # filter byte + red pixels
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")


def _doc(tmp_path):
    p = tmp_path / "fx.docx"; build_fixture(str(p)); return Document(str(p)), str(p)


def _png(tmp_path):
    ip = tmp_path / "fig.png"; ip.write_bytes(_png_bytes()); return str(ip)


def test_insert_image_after_adds_inline_shape(tmp_path):
    d, path = _doc(tmp_path)
    img = _png(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    before = len(d.inline_shapes)
    insert_image(d, anchor, img, mode="after", width=Cm(5))
    assert len(d.inline_shapes) == before + 1
    d.save(path)
    d2 = Document(path)
    assert len(d2.inline_shapes) == before + 1


def test_insert_image_replace_keeps_paragraph_style(tmp_path):
    d, path = _doc(tmp_path)
    img = _png(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    style = anchor.paragraph.style.name
    para = insert_image(d, anchor, img, mode="replace")
    assert para.style.name == style          # pPr preserved
    assert para.text == ""                    # text replaced by the picture
    assert len(d.inline_shapes) == 1


def test_insert_image_missing_file_stops(tmp_path):
    d, _ = _doc(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    with pytest.raises(SurgeonStop):
        insert_image(d, anchor, str(tmp_path / "nope.png"))


def test_insert_image_bad_mode_stops(tmp_path):
    d, _ = _doc(tmp_path)
    img = _png(tmp_path)
    anchor = resolve(d, "2.0.1 Overview", scope="heading")
    with pytest.raises(SurgeonStop):
        insert_image(d, anchor, img, mode="sideways")
