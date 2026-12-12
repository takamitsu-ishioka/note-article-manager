#!/usr/bin/env python3
"""Render the share page's three-row genui diagram as a PNG."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def main() -> None:
    image = Image.new("RGB", (1100, 450), "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, 1097, 447), radius=20, outline="#cbd5e1", width=3)
    label_font = ImageFont.truetype(BOLD, 26)
    text_font = ImageFont.truetype(FONT, 27)
    rows = [
        (35, "#64748b", "連想AI", "知識の探索・結合・生成を高速化"),
        (175, "#b45309", "論理連想統合AI", "仮説生成・演繹・矛盾検出・仮説修正を高速化"),
        (315, "#b91c1c", "AI間の相互作用", "世界モデル同士の比較・修正・再構成を高速化"),
    ]
    for top, color, label, description in rows:
        draw.rounded_rectangle((32, top, 282, top + 90), radius=12, fill=color)
        draw.text((157, top + 45), label, font=label_font, fill="white", anchor="mm")
        draw.text((320, top + 45), description, font=text_font, fill="#1f2937", anchor="lm")
    for top in (135, 275):
        draw.line((157, top, 157, top + 26), fill="#94a3b8", width=5)
        draw.line((144, top + 14, 157, top + 27, 170, top + 14), fill="#94a3b8", width=5, joint="curve")
    image.save(HERE / "component1.png", optimize=True)


if __name__ == "__main__":
    main()
