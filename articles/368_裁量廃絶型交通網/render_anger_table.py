#!/usr/bin/env python3
"""Render table 9 with vector anger marks instead of missing emoji glyphs."""

from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import render_markdown_tables as tables  # noqa: E402


def anger(draw: ImageDraw.ImageDraw, x: int, y: int) -> None:
    # Four red branches of the U+1F4A2 symbol; drawn from the source emoji.
    color = "#be1931"
    for points in (
        ((x+13,y+12),(x+8,y+6),(x+2,y+7)),
        ((x+17,y+12),(x+22,y+6),(x+28,y+7)),
        ((x+13,y+16),(x+8,y+22),(x+2,y+21)),
        ((x+17,y+16),(x+22,y+22),(x+28,y+21)),
    ):
        draw.line(points, fill=color, width=4, joint="curve")


def main() -> None:
    source = (HERE / "backup/source.md").read_text(encoding="utf-8").splitlines()
    blocks = tables.table_blocks(source)
    if len(blocks) != 10:
        raise ValueError(f"Expected 10 source tables, got {len(blocks)}")
    rows = blocks[8][2]
    font = ImageFont.truetype(tables.FONT_PATH, tables.FONT_SIZE)
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    def width(value: str) -> int:
        return 34 * value.count("💢") + probe.textbbox((0, 0), value.replace("💢", ""), font=font)[2]
    widths = [max(width(row[col]) for row in rows) + 2*tables.CELL_PADDING_X
              for col in range(3)]
    height = font.getbbox("あ")[3] - font.getbbox("あ")[1] + 2*tables.CELL_PADDING_Y
    image = Image.new("RGB", (sum(widths) + 2*tables.BORDER,
                              len(rows)*height + 2*tables.BORDER), "white")
    draw = ImageDraw.Draw(image)
    for ri, row in enumerate(rows):
        x = 0
        y = ri*height
        for ci, value in enumerate(row):
            draw.rectangle((x,y,x+widths[ci],y+height),
                           fill="#f1f3f5" if ri == 0 else "white",
                           outline="#343a40", width=tables.BORDER)
            tx = x + tables.CELL_PADDING_X
            for character in value:
                if character == "💢":
                    anger(draw, tx, y + 14)
                    tx += 34
                else:
                    draw.text((tx, y+tables.CELL_PADDING_Y), character,
                              font=font, fill="#111827")
                    tx += probe.textbbox((0,0), character, font=font)[2]
            x += widths[ci]
    image.save(HERE / "table9.png")


if __name__ == "__main__":
    main()
