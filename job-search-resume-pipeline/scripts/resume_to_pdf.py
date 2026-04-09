#!/usr/bin/env python3
"""Render a plain-text resume or cover letter to a simple PDF without dependencies."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

PAGE_WIDTH = 612
PAGE_HEIGHT = 792
MARGIN_X = 42
MARGIN_Y = 42
BODY_MIN = 8.0
BODY_MAX = 10.5
LEADING_FACTOR = 1.22
SECTION_GAP_FACTOR = 0.55
PARAGRAPH_GAP_FACTOR = 0.35


@dataclass
class StyledLine:
    text: str
    font: str
    size: float
    gap_before: float = 0.0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Path to plain-text source")
    parser.add_argument("--output", required=True, help="Path to output PDF")
    parser.add_argument("--title", default="Document", help="PDF title metadata")
    return parser.parse_args()


def sanitize_text(text: str) -> str:
    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2022": "-",
        "\u00a0": " ",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return text.encode("latin-1", "replace").decode("latin-1")


def normalize_lines(text: str) -> list[str]:
    return [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]


def is_section_heading(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if stripped.endswith(":"):
        return True
    words = re.findall(r"[A-Za-z0-9&/+-]+", stripped)
    return bool(words) and len(words) <= 5 and stripped.upper() == stripped


def classify_line(line: str, index: int) -> tuple[str, float, float]:
    stripped = line.strip()
    if index == 0:
        return ("Helvetica-Bold", 1.7, 0.0)
    if not stripped:
        return ("Helvetica", 1.0, PARAGRAPH_GAP_FACTOR)
    if is_section_heading(stripped):
        return ("Helvetica-Bold", 1.05, SECTION_GAP_FACTOR)
    if stripped.startswith(("- ", "* ", "• ")):
        return ("Helvetica", 1.0, 0.0)
    return ("Helvetica", 1.0, 0.0)


def text_width(text: str, font_size: float) -> float:
    total = 0.0
    for ch in text:
        if ch == " ":
            total += 0.28
        elif ch in "il.,'|!":
            total += 0.25
        elif ch in "MW@#%&":
            total += 0.9
        elif ch.isupper():
            total += 0.68
        else:
            total += 0.56
    return total * font_size


def wrap_text(text: str, max_width: float, font_size: float) -> list[str]:
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if text_width(candidate, font_size) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def build_layout(lines: list[str], body_size: float) -> list[StyledLine]:
    content_width = PAGE_WIDTH - (2 * MARGIN_X)
    styled: list[StyledLine] = []
    for index, raw_line in enumerate(lines):
        font, size_mult, gap_mult = classify_line(raw_line, index)
        stripped = sanitize_text(raw_line.strip())
        if not stripped:
            styled.append(StyledLine("", "Helvetica", body_size, gap_before=body_size * gap_mult))
            continue
        effective_size = round(body_size * size_mult, 2)
        prefix = ""
        if stripped.startswith(("- ", "* ", "• ")):
            prefix = "- "
            stripped = stripped[2:].strip()
        max_width = content_width - text_width(prefix, effective_size)
        wrapped = wrap_text(stripped, max_width, effective_size)
        for wrap_index, chunk in enumerate(wrapped):
            text = f"{prefix}{chunk}" if wrap_index == 0 else f"  {chunk}"
            styled.append(
                StyledLine(
                    text=text,
                    font=font,
                    size=effective_size,
                    gap_before=body_size * gap_mult if wrap_index == 0 else 0.0,
                )
            )
    return styled


def layout_height(lines: list[StyledLine]) -> float:
    height = 0.0
    for line in lines:
        if not line.text:
            height += line.gap_before
            continue
        height += line.gap_before + (line.size * LEADING_FACTOR)
    return height


def choose_body_size(raw_lines: list[str]) -> list[StyledLine]:
    available_height = PAGE_HEIGHT - (2 * MARGIN_Y)
    size = BODY_MAX
    best = build_layout(raw_lines, size)
    while size >= BODY_MIN:
        candidate = build_layout(raw_lines, size)
        if layout_height(candidate) <= available_height:
            return candidate
        best = candidate
        size = round(size - 0.25, 2)
    return best


def pdf_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def build_content_stream(lines: list[StyledLine]) -> str:
    y = PAGE_HEIGHT - MARGIN_Y
    chunks = ["BT", "1 0 0 1 0 0 Tm"]
    for line in lines:
        if not line.text:
            y -= line.gap_before
            continue
        y -= line.gap_before
        chunks.append(f"/F1 {line.size:.2f} Tf" if line.font == "Helvetica" else f"/F2 {line.size:.2f} Tf")
        chunks.append(f"1 0 0 1 {MARGIN_X:.2f} {y:.2f} Tm")
        chunks.append(f"({pdf_escape(line.text)}) Tj")
        y -= line.size * LEADING_FACTOR
    chunks.append("ET")
    return "\n".join(chunks)


def build_pdf_bytes(content_stream: str, title: str) -> bytes:
    objects: list[bytes] = []

    def add_object(data: str) -> int:
        objects.append(data.encode("latin-1", "replace"))
        return len(objects)

    font1 = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font2 = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    stream_bytes = content_stream.encode("latin-1", "replace")
    content = add_object(f"<< /Length {len(stream_bytes)} >>\nstream\n{content_stream}\nendstream")
    page = add_object(
        f"<< /Type /Page /Parent 5 0 R /MediaBox [0 0 {PAGE_WIDTH} {PAGE_HEIGHT}] "
        f"/Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R >> >> "
        f"/Contents {content} 0 R >>"
    )
    pages = add_object(f"<< /Type /Pages /Count 1 /Kids [{page} 0 R] >>")
    catalog = add_object(f"<< /Type /Catalog /Pages {pages} 0 R >>")
    info = add_object(f"<< /Title ({pdf_escape(title)}) /Producer (Codex resume_to_pdf.py) >>")

    pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf.extend(f"{index} 0 obj\n".encode("ascii"))
        pdf.extend(obj)
        pdf.extend(b"\nendobj\n")
    xref_offset = len(pdf)
    pdf.extend(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    pdf.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    pdf.extend(
        (
            f"trailer\n<< /Size {len(objects) + 1} /Root {catalog} 0 R /Info {info} 0 R >>\n"
            f"startxref\n{xref_offset}\n%%EOF\n"
        ).encode("ascii")
    )
    return bytes(pdf)


def main() -> int:
    args = parse_args()
    raw_text = sanitize_text(Path(args.input).read_text(encoding="utf-8"))
    raw_lines = normalize_lines(raw_text)
    styled_lines = choose_body_size(raw_lines)
    pdf_bytes = build_pdf_bytes(build_content_stream(styled_lines), args.title)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(pdf_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
