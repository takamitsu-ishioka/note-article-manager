#!/usr/bin/env python3
"""Render the three non-SVG diagrams from the archived genui blocks."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK = "#1f2937"
MUTED = "#64748b"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD if bold else FONT, size)


def canvas(size: tuple[int, int]) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", size, "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, size[0] - 3, size[1] - 3), radius=18,
                           outline="#cbd5e1", width=3)
    return image, draw


def center(draw: ImageDraw.ImageDraw, xy: tuple[int, int], value: str,
           size: int = 26, color: str = INK, bold: bool = False) -> None:
    draw.text(xy, value, font=font(size, bold), fill=color, anchor="mm")


def box(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int], value: str,
        fill: str = "#f1f5f9", border: str = MUTED, size: int = 28) -> None:
    draw.rounded_rectangle(rect, radius=12, fill=fill, outline=border, width=3)
    center(draw, ((rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2), value, size)


def arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int],
          color: str = INK) -> None:
    draw.line((start, end), fill=color, width=4)
    if start[1] == end[1]:
        x, y = end
        draw.line((x - 11, y - 9, x, y, x - 11, y + 9), fill=color, width=4,
                  joint="curve")
    else:
        x, y = end
        draw.line((x - 9, y - 11, x, y, x + 9, y - 11), fill=color, width=4,
                  joint="curve")


def dashed_box(draw: ImageDraw.ImageDraw, rect: tuple[int, int, int, int],
               color: str = "#94a3b8") -> None:
    left, top, right, bottom = rect
    for x in range(left, right, 18):
        draw.line((x, top, min(x + 10, right), top), fill=color, width=3)
        draw.line((x, bottom, min(x + 10, right), bottom), fill=color, width=3)
    for y in range(top, bottom, 18):
        draw.line((left, y, left, min(y + 10, bottom)), fill=color, width=3)
        draw.line((right, y, right, min(y + 10, bottom)), fill=color, width=3)


def component1() -> None:
    image, draw = canvas((1100, 610))
    center(draw, (100, 45), "従来", 27, bold=True)
    for x, label in ((40, "開発者"), (415, "プログラム"), (790, "ユーザー")):
        box(draw, (x, 95, x + 270, 175), label)
    arrow(draw, (310, 135), (415, 135))
    arrow(draw, (685, 135), (790, 135))
    center(draw, (362, 205), "製造", 23, MUTED)
    center(draw, (737, 205), "販売・配布", 23, MUTED)
    draw.line((30, 260, 1070, 260), fill="#cbd5e1", width=3)
    center(draw, (180, 302), "現在起きつつあること", 27, bold=True)
    for x, label in ((40, "ユーザー"), (415, "AI"), (790, "プログラム")):
        box(draw, (x, 355, x + 270, 435), label,
            fill="#e9f7ee", border="#16a34a")
    arrow(draw, (310, 395), (415, 395))
    arrow(draw, (685, 395), (790, 395))
    center(draw, (362, 465), "要求", 23, MUTED)
    center(draw, (737, 465), "生成", 23, MUTED)
    draw.line((925, 435, 925, 540, 175, 540, 175, 451), fill="#16a34a", width=4,
              joint="curve")
    draw.line((165, 462, 175, 451, 185, 462), fill="#16a34a", width=4,
              joint="curve")
    center(draw, (550, 565), "自家消費", 24, "#15803d", bold=True)
    image.save(HERE / "component1.png", optimize=True)


def component2() -> None:
    image, draw = canvas((900, 1180))
    center(draw, (450, 48), "従来", 29, bold=True)
    old = [
        (100, "対象世界の専門家"),
        (225, "システムアナリスト"),
        (350, "システム設計者"),
        (475, "プログラマー"),
        (600, "実行可能な知識"),
    ]
    for y, label in old:
        box(draw, (260, y, 640, y + 70), label,
            fill="#e9f7ee" if y == 600 else "#f8fafc")
    for y, label in ((170, "自然言語による説明"), (295, "要求仕様書"),
                     (420, "設計書"), (545, "")):
        arrow(draw, (450, y), (450, y + 47))
        if label:
            center(draw, (640, y + 25), label, 22, MUTED)
    draw.line((30, 715, 870, 715), fill="#cbd5e1", width=3)
    center(draw, (450, 765), "今後", 29, bold=True)
    for y, label in ((820, "対象世界の専門家"), (940, "AI"),
                     (1060, "実行可能な知識")):
        box(draw, (260, y, 640, y + 70), label,
            fill="#e9f7ee" if y == 1060 else "#f8fafc",
            border="#16a34a" if y == 1060 else MUTED)
    arrow(draw, (450, 890), (450, 932))
    arrow(draw, (450, 1010), (450, 1052))
    image.save(HERE / "component2.png", optimize=True)


def component3() -> None:
    image, draw = canvas((1000, 1190))
    center(draw, (120, 46), "論理構造", 29, bold=True)
    box(draw, (45, 95, 405, 180), "医療プログラム")
    box(draw, (595, 95, 955, 180), "センサーサービス")
    arrow(draw, (405, 137), (595, 137))
    center(draw, (500, 105), "API", 24, MUTED)
    draw.line((30, 220, 970, 220), fill="#cbd5e1", width=3)
    center(draw, (300, 270), "物理構造（いずれも選択可能）", 28, bold=True)
    for top, label, shared in (
        (320, "同一プロセス内", True),
        (525, "同一VM内", True),
        (730, "病院内の別々の機器", False),
        (935, "病院内とクラウド", False),
    ):
        center(draw, (185, top), label, 25, bold=True)
        if shared:
            dashed_box(draw, (40, top + 35, 960, top + 165))
        else:
            dashed_box(draw, (40, top + 35, 450, top + 165))
            dashed_box(draw, (550, top + 35, 960, top + 165))
        box(draw, (85, top + 65, 400, top + 135), "医療",
            fill="#e8eef5", border="#64748b")
        box(draw, (600, top + 65, 915, top + 135), "センサー",
            fill="#e7f7f4", border="#0d9488")
        arrow(draw, (400, top + 100), (600, top + 100))
        center(draw, (500, top + 65), "API", 23, MUTED)
        if top == 935:
            center(draw, (245, top + 175), "病院内", 22, MUTED)
            center(draw, (755, top + 175), "クラウド", 22, MUTED)
    image.save(HERE / "component3.png", optimize=True)


if __name__ == "__main__":
    component1()
    component2()
    component3()
