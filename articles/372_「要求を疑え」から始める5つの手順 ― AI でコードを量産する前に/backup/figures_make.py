"""Draw the figures of article.md as PNG files (called only from figures_make.sh)."""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.family"] = ["BIZ UDPGothic", "Noto Sans CJK JP"]

INK = "#1f2937"
SUB = "#6b7280"
BLUE = "#2563eb"
BLUE_BG = "#dbeafe"
RED = "#dc2626"
RED_BG = "#fee2e2"
GRAY_BG = "#f3f4f6"
GREEN = "#16a34a"
GREEN_BG = "#dcfce7"


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150)
    ax.set_xlim(0, w * 10)
    ax.set_ylim(0, h * 10)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, fc=GRAY_BG, ec=INK, size=13, color=INK, weight="normal", lw=1.5, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                fc=fc, ec=ec, lw=lw, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, color=color,
            weight=weight, linespacing=1.4)


def arrow(ax, x1, y1, x2, y2, color=INK, lw=2, style="-|>", rad=0.0, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=18,
                                 color=color, lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}"))


def title(ax, x, y, text, size=16):
    ax.text(x, y, text, ha="left", va="center", fontsize=size, color=INK, weight="bold")


def save(fig, out_dir, name):
    path = out_dir / name
    fig.savefig(path, bbox_inches="tight", pad_inches=0.25, facecolor="white")
    plt.close(fig)
    print(f"wrote {path}", file=sys.stderr)


def fig1_overview(out_dir):
    fig, ax = canvas(12, 4.6)
    title(ax, 2, 42, "5つの手順は、この順番で")
    steps = ["① 要求を疑う", "② 削る", "③ 単純にする", "④ 速くする", "⑤ 自動化する"]
    xs = [2, 25, 48, 71, 94]
    for i, (x, s) in enumerate(zip(xs, steps)):
        fc = BLUE_BG if i == 0 else GRAY_BG
        box(ax, x, 22, 20, 10, s, fc=fc, ec=BLUE if i == 0 else INK, size=14, weight="bold")
        if i < 4:
            arrow(ax, x + 20.8, 27, xs[i + 1] - 0.8, 27)
    arrow(ax, 104, 20, 12, 20, color=RED, lw=2, rad=-0.18, ls="--")
    ax.text(58, 6, "逆順（いきなり自動化）が最悪：要らないものが、速く、大量にできる",
            ha="center", va="center", fontsize=13, color=RED)
    save(fig, out_dir, "_fig1_overview.png")


def fig2_question(out_dir):
    fig, ax = canvas(11, 6)
    title(ax, 2, 56, "① 要求の「なぜ」を辿ると、目的が出てくる")
    box(ax, 4, 38, 40, 9, "要求\n「AIに大量のコードを書かせたい」", fc=GRAY_BG, size=12)
    box(ax, 4, 22, 40, 9, "なぜ？\n「開発が遅いから」", fc=GRAY_BG, size=12)
    box(ax, 4, 6, 40, 9, "なぜ遅い？\n「正しいと確かめるのに時間がかかる」", fc=BLUE_BG, ec=BLUE, size=12, weight="bold")
    arrow(ax, 24, 37, 24, 32.5)
    arrow(ax, 24, 21, 24, 16.5)
    box(ax, 60, 30, 42, 14, "要求をそのまま実装すると\n書く量だけが増え、\n確かめる量も増える", fc=RED_BG, ec=RED, size=12, color=RED)
    box(ax, 60, 6, 42, 14, "目的から考えると\n「確かめる仕組み」が先", fc=GREEN_BG, ec=GREEN, size=12, color=GREEN, weight="bold")
    arrow(ax, 45, 42, 59, 38, color=RED)
    arrow(ax, 45, 10, 59, 12, color=GREEN)
    save(fig, out_dir, "_fig2_question.png")


def fig3_delete(out_dir):
    fig, ax = canvas(11, 5)
    title(ax, 2, 46, "② 削りすぎて、1割を戻すくらいがちょうどいい")
    labels = ["いまある\n工程・部品", "削ったあと", "必要だった\n1割を戻す"]
    heights = [30, 10, 13]
    colors = [GRAY_BG, BLUE_BG, GREEN_BG]
    edges = [INK, BLUE, GREEN]
    for i, (lab, hgt, c, e) in enumerate(zip(labels, heights, colors, edges)):
        x = 10 + i * 32
        ax.add_patch(FancyBboxPatch((x, 8), 18, hgt, boxstyle="round,pad=0.2,rounding_size=0.8", fc=c, ec=e, lw=1.5))
        ax.text(x + 9, 4, lab, ha="center", va="top", fontsize=12, color=INK, linespacing=1.3)
    arrow(ax, 29, 22, 41, 16, color=BLUE)
    arrow(ax, 61, 16, 73, 18, color=GREEN)
    ax.text(100, 34, "1割も戻さないなら、\n削り足りていない", ha="right", va="center", fontsize=13, color=SUB)
    save(fig, out_dir, "_fig3_delete.png")


def fig4_simplify(out_dir):
    fig, ax = canvas(12, 6.4)
    title(ax, 2, 61, "③ 複雑さに、規則の層を足すのではなく")
    # left: add layers
    box(ax, 4, 6, 46, 10, "複雑なコード", fc=GRAY_BG, size=13)
    box(ax, 4, 19, 46, 7, "規則（チェックの設定）", fc=RED_BG, ec=RED, size=12, color=RED)
    box(ax, 4, 29, 46, 7, "規則の例外", fc=RED_BG, ec=RED, size=12, color=RED)
    box(ax, 4, 39, 46, 7, "例外を管理する仕組み", fc=RED_BG, ec=RED, size=12, color=RED)
    ax.text(27, 49, "× 層を足す（管理する物が増える）", ha="center", fontsize=12, color=RED)
    # right: simplify
    box(ax, 66, 6, 50, 10, "単純なコード", fc=GREEN_BG, ec=GREEN, size=13, color=GREEN, weight="bold")
    ax.text(91, 30, "コードそのものを\n単純にする", ha="center", va="center", fontsize=14, color=GREEN, weight="bold")
    arrow(ax, 91, 25, 91, 17, color=GREEN)
    ax.text(91, 49, "○ 減らす（管理する物が減る）", ha="center", fontsize=12, color=GREEN)
    save(fig, out_dir, "_fig4_simplify.png")


def fig5_speed(out_dir):
    fig, ax = canvas(12, 6)
    title(ax, 2, 56, "④ 試行錯誤のループを短くする")
    # long loop
    ax.text(4, 46, "長いループ（何日もかかる）", fontsize=12, color=RED, weight="bold")
    names = ["書く", "共有環境で試す", "レビュー待ち", "会議で決める"]
    for i, n in enumerate(names):
        x = 4 + i * 28
        box(ax, x, 34, 22, 7, n, fc=RED_BG, ec=RED, size=12, color=RED)
        if i < 3:
            arrow(ax, x + 22.6, 37.5, x + 27.4, 37.5, color=RED)
    arrow(ax, 104, 33, 15, 33, color=RED, rad=-0.15)
    # short loop
    ax.text(4, 20, "短いループ（何分かで回る）", fontsize=12, color=GREEN, weight="bold")
    box(ax, 4, 4, 22, 8, "書く", fc=GREEN_BG, ec=GREEN, size=12, color=GREEN)
    box(ax, 36, 4, 28, 8, "手元で試す・比べる", fc=GREEN_BG, ec=GREEN, size=12, color=GREEN)
    arrow(ax, 26.6, 9.5, 35.4, 9.5, color=GREEN)
    arrow(ax, 35.4, 6.5, 26.6, 6.5, color=GREEN)
    ax.text(70, 8, "← 1人の手元で閉じる\n　 人を待たない", fontsize=12, color=GREEN, va="center")
    save(fig, out_dir, "_fig5_speed.png")


def fig6_automate(out_dir):
    fig, ax = canvas(12, 5.6)
    title(ax, 2, 52, "⑤ 自動化は「増幅器」：入れたものを、そのまま大量にする")
    box(ax, 4, 30, 30, 10, "正しい手順", fc=GREEN_BG, ec=GREEN, size=13, color=GREEN)
    box(ax, 4, 8, 30, 10, "間違った手順・\n要らない工程", fc=RED_BG, ec=RED, size=13, color=RED)
    box(ax, 46, 14, 22, 20, "自動化", fc=BLUE_BG, ec=BLUE, size=15, color=BLUE, weight="bold")
    arrow(ax, 34.6, 35, 45.4, 28, color=GREEN)
    arrow(ax, 34.6, 13, 45.4, 20, color=RED)
    for i in range(5):
        box(ax, 80 + i * 6, 32, 4, 6, "", fc=GREEN_BG, ec=GREEN, lw=1)
        box(ax, 80 + i * 6, 10, 4, 6, "", fc=RED_BG, ec=RED, lw=1)
    arrow(ax, 68.6, 28, 78.6, 35, color=GREEN)
    arrow(ax, 68.6, 20, 78.6, 13, color=RED)
    ax.text(95, 44, "正しい結果が大量に", ha="center", fontsize=12, color=GREEN)
    ax.text(95, 4, "間違いが、正しい顔をして大量に", ha="center", fontsize=12, color=RED)
    save(fig, out_dir, "_fig6_automate.png")


def main():
    out_dir = Path(sys.argv[1])
    for f in (fig1_overview, fig2_question, fig3_delete, fig4_simplify, fig5_speed, fig6_automate):
        f(out_dir)


if __name__ == "__main__":
    main()
