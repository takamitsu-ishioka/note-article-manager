#!/usr/bin/env python3
"""Render the two archived GenUI diagrams as static note images."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK = "#1f2937"
TEAL = "#0d9488"
RED = "#dc2626"


def f(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD if bold else FONT, size)


def text(draw: ImageDraw.ImageDraw, xy: tuple[int, int], value: str,
         size: int = 26, color: str = INK, bold: bool = False) -> None:
    draw.text(xy, value, font=f(size, bold), fill=color, anchor="mm")


def down(draw: ImageDraw.ImageDraw, top: int, bottom: int) -> None:
    draw.line((450, top, 450, bottom), fill="#64748b", width=4)
    draw.line((438, bottom - 13, 450, bottom, 462, bottom - 13),
              fill="#64748b", width=4, joint="curve")


def boundary() -> None:
    im = Image.new("RGB", (900, 540), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, 897, 537), radius=20, outline="#cbd5e1", width=3)
    d.rounded_rectangle((150, 100, 680, 390), radius=22, fill="#f6f8fa",
                        outline="#64748b", width=3)
    text(d, (415, 72), "系の境界", 27)
    for x in (200, 350, 500):
        d.rounded_rectangle((x, 183, x + 105, 285), radius=12,
                            fill="#d9f2ee", outline=TEAL, width=4)
    for x in (310, 460):
        d.line((x, 234, x + 34, 234), fill=TEAL, width=5)
    text(d, (415, 345), "内部の秩序・予測可能性", 27, TEAL)
    for x in range(700, 820, 23):
        d.line((x, 234, x + 12, 234), fill=RED, width=4)
    d.line((692, 222, 680, 234, 692, 246), fill=RED, width=4, joint="curve")
    text(d, (765, 195), "攻撃", 25, RED)
    text(d, (450, 466), "内部の予測可能性は外部からも利用され得る", 25)
    im.save(HERE / "component1.png", optimize=True)


def flow() -> None:
    im = Image.new("RGB", (900, 970), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, 897, 967), radius=20, outline="#cbd5e1", width=3)
    boxes = [
        (40, "現実の観測", "", "#f1f5f9"),
        (235, "ヒト：帰納・仮説推論", "原因・構造・原理の発見", "white"),
        (430, "AI：演繹の支援", "帰結・反例・副作用の探索", "white"),
        (625, "実験・比較・再観測", "", "#f1f5f9"),
    ]
    for top, title, caption, fill in boxes:
        d.rounded_rectangle((75, top, 825, top + 125), radius=17,
                            fill=fill, outline="#cbd5e1", width=3)
        text(d, (450, top + (46 if caption else 63)), title, 32, bold=bool(caption))
        if caption:
            text(d, (450, top + 94), caption, 25, "#64748b")
    for top in (165, 360, 555):
        down(d, top + 8, top + 58)
    text(d, (450, 835), "観測結果を次の仮説生成に還流する", 27, "#64748b")
    im.save(HERE / "component2.png", optimize=True)


if __name__ == "__main__":
    boundary()
    flow()
