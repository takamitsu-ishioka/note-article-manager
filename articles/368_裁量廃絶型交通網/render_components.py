#!/usr/bin/env python3
"""Render the archived two-state traffic sign diagram for note."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CAPTION_FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def main() -> None:
    image = Image.new("RGB", (1100, 445), "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, 1097, 442), radius=22, outline="#cbd5e1", width=3)
    items = [
        (40, "#163e29", "#86efac", "進入可", "✓"),
        (560, "#641e1e", "#fca5a5", "進入禁止", "⊘"),
    ]
    for x, background, accent, label, symbol in items:
        draw.rounded_rectangle((x, 35, x + 500, 290), radius=19, fill=background)
        draw.text((x + 250, 113), symbol,
                  font=ImageFont.truetype(FONT, 80), fill=accent, anchor="mm")
        draw.text((x + 250, 215), label,
                  font=ImageFont.truetype(FONT, 49), fill="white", anchor="mm")
    draw.text((550, 365),
              "時刻・曜日等の条件は標識側で計算する。車種別の規制は別途明示する。",
              font=ImageFont.truetype(CAPTION_FONT, 28), fill="#475569", anchor="mm")
    image.save(HERE / "component1.png", optimize=True)


if __name__ == "__main__":
    main()
