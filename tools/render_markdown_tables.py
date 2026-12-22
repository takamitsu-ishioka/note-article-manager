#!/usr/bin/env python3
"""Render simple GitHub-flavored Markdown tables as deterministic PNG artifacts."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


TABLE_SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")
FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD_FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_SIZE = 28
CELL_PADDING_X = 22
CELL_PADDING_Y = 16
BORDER = 2
MAX_TEXT_WIDTH = 620  # a wider cell wraps, so that a long table stays readable on a phone
LINE_GAP = 10
NO_LINE_START = set("、。，．,.）)」』】〕・ー々ゃゅょっァィゥェォャュョッ！？!?：:")  # never begin a line with these
TOKEN_RE = re.compile(r"[A-Za-z0-9_.,:;/+\-%@#&=?!'\"()\[\]]+|\s|.")


def cells(line: str) -> list[str]:
    parts = line.strip().strip("|").split("|")
    return [part.strip() for part in parts]


def cell_segments(value: str) -> list[tuple[str, bool]]:
    """Return text runs, interpreting the prepared <strong> tag (and markdown **) as bold."""
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    segments: list[tuple[str, bool]] = []
    position = 0
    for match in re.finditer(r"<strong>(.*?)</strong>", value, re.DOTALL):
        if match.start() > position:
            segments.append((value[position:match.start()], False))
        segments.append((match.group(1), True))
        position = match.end()
    if position < len(value):
        segments.append((value[position:], False))
    # Never print markup even if a manually edited cell contains malformed tags.
    return [(re.sub(r"</?strong>", "", text), bold) for text, bold in segments]


def table_blocks(lines: list[str]) -> list[tuple[int, int, list[list[str]]]]:
    blocks = []
    index = 0
    while index + 1 < len(lines):
        if "|" not in lines[index] or not TABLE_SEPARATOR_RE.match(lines[index + 1]):
            index += 1
            continue
        rows = [cells(lines[index])]
        end = index + 2
        while end < len(lines) and "|" in lines[end] and lines[end].strip():
            rows.append(cells(lines[end]))
            end += 1
        if len({len(row) for row in rows}) != 1:
            raise ValueError(f"{index + 1}行目の表は列数が一致しません。")
        blocks.append((index, end, rows))
        index = end
    return blocks


def wrap_cell(value: str, limit: int, measure) -> list[list[tuple[str, bool]]]:
    """Split a cell into lines no wider than limit. Words of ASCII letters and digits are kept
    whole unless a word alone is too wide. Each line is a list of (text, bold) runs."""
    lines: list[list[tuple[str, bool]]] = [[]]
    width = 0
    for text, bold in cell_segments(value):
        for token in TOKEN_RE.findall(text):
            pieces = [token] if measure(token, bold) <= limit else list(token)
            for piece in pieces:
                w = measure(piece, bold)
                if width + w > limit and lines[-1] and piece not in NO_LINE_START:
                    lines.append([])
                    width = 0
                    if piece.isspace():
                        continue
                lines[-1].append((piece, bold))
                width += w
    return [line for line in lines if line] or [[]]


def render(rows: list[list[str]], output: Path) -> None:
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    bold_font = ImageFont.truetype(BOLD_FONT_PATH, FONT_SIZE)
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    def measure(text: str, bold: bool) -> int:
        return probe.textlength(text, font=bold_font if bold else font)

    wrapped = [[wrap_cell(value, MAX_TEXT_WIDTH, measure) for value in row] for row in rows]
    def line_width(line) -> int:
        return int(sum(measure(text, bold) for text, bold in line) + 0.999)
    column_widths = [max(line_width(line) for row in wrapped for line in row[column]) + CELL_PADDING_X * 2
                     for column in range(len(rows[0]))]
    ascent, descent = font.getmetrics()
    line_height = ascent + descent
    row_heights = [max(len(cell) for cell in row) * (line_height + LINE_GAP) - LINE_GAP + CELL_PADDING_Y * 2 for row in wrapped]
    width = sum(column_widths) + BORDER * 2
    height = sum(row_heights) + BORDER * 2
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    y = 0
    for row_index, row in enumerate(wrapped):
        x = 0
        for column, cell in enumerate(row):
            fill = "#f1f3f5" if row_index == 0 else "white"
            draw.rectangle((x, y, x + column_widths[column], y + row_heights[row_index]), fill=fill, outline="#343a40", width=BORDER)
            for number, line in enumerate(cell):
                text_x = x + CELL_PADDING_X
                text_y = y + CELL_PADDING_Y + number * (line_height + LINE_GAP)
                for text, bold in line:
                    selected_font = bold_font if bold else font
                    draw.text((text_x, text_y), text, font=selected_font, fill="#111827")
                    text_x += measure(text, bold)
            x += column_widths[column]
        y += row_heights[row_index]
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, "PNG")


def convert(article: Path) -> int:
    lines = article.read_text(encoding="utf-8").splitlines()
    blocks = table_blocks(lines)
    if not blocks:
        return 0
    replacements: dict[tuple[int, int], str] = {}
    for number, (start, end, rows) in enumerate(blocks, start=1):
        output = article.parent / f"table{number}.png"
        if output.exists():
            raise ValueError(f"既存の表画像を上書きしません: {output}")
        render(rows, output)
        replacements[(start, end)] = f"TODO: table{number}.png"
    result: list[str] = []
    position = 0
    for (start, end), replacement in replacements.items():
        result.extend(lines[position:start])
        result.append(replacement)
        position = end
    result.extend(lines[position:])
    article.write_text("\n".join(result) + "\n", encoding="utf-8", newline="\n")
    return len(blocks)


def main() -> int:
    parser = argparse.ArgumentParser(description="Markdown表をtableN.pngへ変換し、本文をTODO参照に置換する")
    parser.add_argument("article", type=Path)
    args = parser.parse_args()
    if not args.article.is_file():
        parser.error(f"article.md が見つかりません: {args.article}")
    try:
        count = convert(args.article)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"表を {count} 件変換しました: {args.article}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
