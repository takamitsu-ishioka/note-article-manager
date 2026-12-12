#!/usr/bin/env python3
"""Render the archived genui pipeline and three slider states for note."""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK = "#1f2937"
TEAL = "#0d9488"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD if bold else FONT, size)


def center(draw: ImageDraw.ImageDraw, xy: tuple[float, float], label: str,
           size: int, fill: str = INK, bold: bool = False) -> None:
    draw.text(xy, label, font=font(size, bold), fill=fill, anchor="mm")


def arrow_down(draw: ImageDraw.ImageDraw, x: int, y1: int, y2: int) -> None:
    draw.line((x, y1, x, y2), fill="#64748b", width=5)
    draw.line((x - 12, y2 - 13, x, y2, x + 12, y2 - 13),
              fill="#64748b", width=5, joint="curve")


def pipeline() -> None:
    image = Image.new("RGB", (900, 1060), "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, 897, 1057), radius=20,
                           outline="#cbd5e1", width=3)
    boxes = [
        (55, "自然言語文書", "構造・関係・変化の記述", "#f1f5f9", "#94a3b8"),
        (260, "モデル抽出器（LLM）", "要素・関係・状態・遷移規則の抽出", "#ffffff", "#64748b"),
        (465, "中間表現（JSON等）", "初期状態＋状態遷移", "#e7f7f4", TEAL),
        (670, "可視化エンジン（決定論的処理）", "配置・描画・アニメーション", "#ffffff", "#64748b"),
        (875, "動くモデル", "HTML / SVG / GIF / MP4", "#f1f5f9", "#94a3b8"),
    ]
    for y, title, caption, fill, border in boxes:
        draw.rounded_rectangle((70, y, 830, y + 130), radius=16,
                               fill=fill, outline=border, width=3)
        center(draw, (450, y + 48), title, 31, bold=True)
        center(draw, (450, y + 96), caption, 25, "#475569")
    for y in (185, 390, 595, 800):
        arrow_down(draw, 450, y + 10, y + 63)
    image.save(HERE / "component1.png", optimize=True)


def dashed_line(draw: ImageDraw.ImageDraw, start: tuple[float, float],
                end: tuple[float, float], fill: str, width: int = 3) -> None:
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    for position in range(0, int(length), 20):
        stop = min(position + 10, length)
        draw.line((start[0] + dx * position / length,
                   start[1] + dy * position / length,
                   start[0] + dx * stop / length,
                   start[1] + dy * stop / length), fill=fill, width=width)


def state(draw: ImageDraw.ImageDraw, top: int, phase: int) -> None:
    names = ("束ね相：中央集権型構造", "相転移：依存関係の組み替え", "解き相：分散自律型構造")
    center(draw, (450, top + 35), names[phase], 30, bold=True)
    draw.rounded_rectangle((30, top + 70, 870, top + 470), radius=17,
                           fill="#ffffff", outline="#cbd5e1", width=3)
    cx, cy = 450, top + 270
    colors = ("#6095c6", "#d4a253", "#78a58b", "#b48ac2")
    nodes = [(cx + 240 * math.cos(i * math.pi / 4),
              cy + 165 * math.sin(i * math.pi / 4)) for i in range(8)]
    if phase > 0:
        for i in range(8):
            for delta in (1, 2):
                x1, y1 = nodes[i]
                x2, y2 = nodes[(i + delta) % 8]
                draw.line((x1, y1, x2, y2), fill="#8dcfca" if phase == 1 else TEAL,
                          width=3 if phase == 1 else 4)
    if phase < 2:
        for node in nodes:
            if phase == 0:
                draw.line((cx, cy, node[0], node[1]), fill="#64748b", width=4)
            else:
                dashed_line(draw, (cx, cy), node, "#cbd5e1", 3)
        radius = 49 if phase == 0 else 32
        draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
                     fill="#64748b" if phase == 0 else "#a8b3c2")
        center(draw, (cx, cy), "中央", 25 if phase == 0 else 18, "white", True)
    radius = 25 if phase == 0 else 31
    for i, (x, y) in enumerate(nodes):
        draw.ellipse((x - radius, y - radius, x + radius, y + radius),
                     fill=colors[i % 4], outline="white", width=3)


def slider_states() -> None:
    image = Image.new("RGB", (900, 1570), "white")
    draw = ImageDraw.Draw(image)
    for phase, top in enumerate((10, 530, 1050)):
        state(draw, top, phase)
    for y in (505, 1025):
        arrow_down(draw, 450, y - 8, y + 24)
    image.save(HERE / "component2.png", optimize=True)


if __name__ == "__main__":
    pipeline()
    slider_states()
