#!/usr/bin/env python3
"""Render the four archived GenUI diagrams of article 369 for note.

Each diagram follows the genui block kept in backup/source.md: the same boxes,
labels, captions and order. The graph in component3 uses the SVG coordinates
of the original block, scaled uniformly.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REGULAR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
# Noto Sans CJK has no subscript digits; DejaVu Sans does.
MATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MATH_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

W = 1100
PAD = 30
OUTER = "#cbd5e1"
SURFACE = "#ffffff"
SECONDARY = "#f1f5f9"
TEXT = "#0f172a"
CAPTION = "#475569"
ARROW = "#64748b"
DANGER = "#dc2626"
SUCCESS = "#16a34a"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


# Each step: ("box", title, caption, fill) | ("arrow",) | ("pair", left, right)
#            | ("graph",) | ("text", text, color, bold)
def height_of(step) -> int:
    kind = step[0]
    if kind == "box":
        return 120 if step[2] else 84
    if kind == "arrow":
        return 56
    if kind == "pair":
        return 120
    if kind == "graph":
        return 470
    if kind == "text":
        return 56
    raise ValueError(kind)


def draw_box(draw, x0, y0, x1, y1, title, caption, fill):
    draw.rounded_rectangle((x0, y0, x1, y1), radius=16, fill=fill,
                           outline=OUTER if fill == SURFACE else fill, width=3)
    cx = (x0 + x1) // 2
    if caption:
        draw.text((cx, y0 + 42), title, font=font(BOLD, 32), fill=TEXT, anchor="mm")
        face = MATH if any("\u2080" <= c <= "\u2089" for c in caption) else REGULAR
        draw.text((cx, y0 + 86), caption, font=font(face, 25), fill=CAPTION, anchor="mm")
    else:
        draw.text((cx, (y0 + y1) // 2), title, font=font(BOLD, 32), fill=TEXT, anchor="mm")


def draw_arrow(draw, cx, y0, y1):
    draw.line((cx, y0 + 8, cx, y1 - 14), fill=ARROW, width=4)
    draw.polygon([(cx - 11, y1 - 22), (cx + 11, y1 - 22), (cx, y1 - 6)], fill=ARROW)


def draw_graph(draw, x0, y0, x1, y1):
    draw.rounded_rectangle((x0, y0, x1, y1), radius=16, outline=OUTER, width=3)
    scale = 2.1
    ox = (x0 + x1) / 2 - 160 * scale
    oy = y0 + 20

    def p(x, y):
        return (ox + x * scale, oy + y * scale)

    edges = [[40, 85, 120, 35], [40, 85, 120, 135], [120, 35, 205, 85],
             [120, 135, 205, 85], [205, 85, 280, 35], [205, 85, 280, 135],
             [120, 35, 120, 135]]
    for e in edges:
        draw.line((*p(e[0], e[1]), *p(e[2], e[3])), fill="#8b95a5", width=3)
    path = [(40, 85), (120, 35), (205, 85), (280, 135)]
    draw.line([p(*q) for q in path], fill=SUCCESS, width=7, joint="curve")
    nodes = [(40, 85, "P₁", True), (120, 35, "P₂", True), (120, 135, "P₃", False),
             (205, 85, "P₄", True), (280, 35, "P₅", False), (280, 135, "P₆", True)]
    r = 18 * scale
    for x, y, label, on in nodes:
        cx, cy = p(x, y)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SUCCESS if on else "#64748b")
        draw.text((cx, cy), label, font=font(MATH_BOLD, 28), fill="white", anchor="mm")
    cx = (x0 + x1) // 2
    draw.text((cx, y1 - 70), "命題グラフ", font=font(BOLD, 30), fill=TEXT, anchor="mm")
    draw.text((cx, y1 - 30), "緑：探索された経路の模式例", font=font(REGULAR, 24),
              fill=CAPTION, anchor="mm")


def render_stack(name: str, steps) -> None:
    h = PAD * 2 + sum(height_of(s) for s in steps) + 16 * len(steps)
    image = Image.new("RGB", (W, h), "white")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((2, 2, W - 3, h - 3), radius=24, outline=OUTER, width=3)
    x0, x1 = PAD + 20, W - PAD - 20
    y = PAD
    for step in steps:
        sh = height_of(step)
        kind = step[0]
        if kind == "box":
            draw_box(draw, x0, y, x1, y + sh, step[1], step[2], step[3])
        elif kind == "arrow":
            draw_arrow(draw, W // 2, y, y + sh)
        elif kind == "pair":
            mid = W // 2
            draw_box(draw, x0, y, mid - 10, y + sh, *step[1])
            draw_box(draw, mid + 10, y, x1, y + sh, *step[2])
        elif kind == "graph":
            draw_graph(draw, x0, y, x1, y + sh)
        y += sh + 16
    image.save(HERE / name, optimize=True)


def render_component1() -> None:
    w, h = 1100, 640
    image = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(image)
    columns = [
        (20, "人格を起点とする推論", ["あいつが悪い", "あいつを罰する"],
         ("原因が残る可能性", DANGER)),
        (565, "因果を起点とする推論", ["発生条件を調べる", "条件を変える"],
         ("再発防止の可能性", SUCCESS)),
    ]
    for x, title, middle, (last, color) in columns:
        x1 = x + 515
        cx = (x + x1) // 2
        draw.rounded_rectangle((x, 20, x1, h - 20), radius=22, outline=OUTER, width=3)
        draw.text((cx, 75), title, font=font(BOLD, 33), fill=TEXT, anchor="mm")
        draw.rounded_rectangle((x + 30, 115, x1 - 30, 185), radius=14, fill=SECONDARY)
        draw.text((cx, 150), "ひどいことが起きた", font=font(REGULAR, 30), fill=TEXT, anchor="mm")
        y = 185
        for label in middle:
            draw_arrow(draw, cx, y, y + 60)
            draw.text((cx, y + 95), label, font=font(REGULAR, 30), fill=TEXT, anchor="mm")
            y += 130
        draw_arrow(draw, cx, y - 5, y + 55)
        draw.text((cx, y + 90), last, font=font(BOLD, 30), fill=color, anchor="mm")
    image.save(HERE / "component1.png", optimize=True)


def main() -> None:
    render_component1()
    render_stack("component2.png", [
        ("box", "自然言語", "意味を持つ命題群", SURFACE),
        ("arrow",),
        ("box", "命題抽出・同一性判定", "LLM：意味処理", SECONDARY),
        ("arrow",),
        ("box", "シンボル化された世界モデル", "P₁ ∧ P₂ → P₃", SURFACE),
        ("arrow",),
        ("pair", ("LLM", "非決定論的推論", SECONDARY), ("論理推論器", "決定論的推論", SECONDARY)),
        ("arrow",),
        ("box", "推論結果の比較", "DJC：収束性の観測", SURFACE),
        ("arrow",),
        ("box", "自然言語への復元", "", SURFACE),
    ])
    render_stack("component3.png", [
        ("box", "自然言語で記述された命題群", "", SURFACE),
        ("arrow",),
        ("box", "LLM：命題間の意味的関係の観測", "非決定論的処理", SECONDARY),
        ("arrow",),
        ("graph",),
        ("arrow",),
        ("box", "プログラム：グラフ構築・経路探索", "決定論的処理", SECONDARY),
        ("arrow",),
        ("box", "推論結果・根拠・探索経路", "", SURFACE),
    ])
    render_stack("component4.png", [
        ("box", "既存の自然言語資源", "書籍・論文・法令・技術文書・対話記録", SECONDARY),
        ("arrow",),
        ("box", "命題抽出・構造化", "LLMによる候補生成", SURFACE),
        ("arrow",),
        ("box", "命題の同一性・関係の判定", "独立したAIによる比較・不一致箇所の人間による解決", SURFACE),
        ("arrow",),
        ("box", "命題グラフの構築・整合性検査", "決定論的プログラム", SURFACE),
        ("arrow",),
        ("box", "論理連想統合AI用学習データ", "命題・関係・推論経路・矛盾・出典", SECONDARY),
    ])


if __name__ == "__main__":
    main()
