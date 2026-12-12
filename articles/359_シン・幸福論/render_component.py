#!/usr/bin/env python3
"""Render the one UI diagram from the archived shared page as a PNG."""

from __future__ import annotations

import html
import subprocess
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
FIELDS = ("哲学・倫理学", "政治・法律", "経済学", "心理学・医学", "経営・組織論",
          "教育学", "科学・技術", "環境・福祉", "文化・芸術")


def main() -> None:
    output = HERE / "component1.png"
    if output.exists():
        raise SystemExit(f"Existing image will not be overwritten: {output}")
    cells = "".join(f'<div class="cell">{html.escape(field)}</div>' for field in FIELDS)
    page = """<!doctype html><html lang="ja"><meta charset="utf-8"><style>
body { width: 684px; box-sizing: border-box; margin: 0; padding: 18px;
       background: #fff; color: #1f2937; font: 21px/1.5 'Noto Sans CJK JP', sans-serif; }
.frame { border: 2px solid #a8b4c3; border-radius: 15px; padding: 20px; }
.box { border: 2px solid #cbd5e1; border-radius: 11px; padding: 13px 15px;
       text-align: center; background: #fff; }
.goal { background: #eef7f3; border-color: #599c87; }
.label { color: #64748b; font-size: 17px; }
.title { font-size: 25px; font-weight: bold; }
.arrow { color: #64748b; font-size: 31px; line-height: 1.2; text-align: center; }
.grid { width: 100%; }
.cell { display: inline-block; box-sizing: border-box; width: 31.8%; margin: 0.7%;
        border: 2px solid #cbd5e1; border-radius: 9px; padding: 10px 5px;
        text-align: center; font-size: 17px; vertical-align: top; }
.caption { color: #64748b; font-size: 17px; text-align: center; margin: 16px 0 0; }
</style><body><div class="frame">
<div class="box goal"><div class="label">最終目的</div><div class="title">個々人の主観的幸福</div></div>
<div class="arrow">↑</div>
<div class="box"><div class="label">幸福を実現するための基盤</div><div class="title">社会</div></div>
<div class="arrow">↑</div>
<div class="grid">""" + cells + """</div>
<p class="caption">各分野の理論は、幸福の実現に寄与する条件や手段を探索する。</p>
</div></body></html>"""
    with tempfile.TemporaryDirectory(prefix="note359-") as temporary:
        source = Path(temporary) / "diagram.html"
        source.write_text(page, encoding="utf-8")
        subprocess.run(["wkhtmltoimage", "--quiet", "--format", "png", "--width", "720",
                        str(source), str(output)], check=True)
    print(output)


if __name__ == "__main__":
    main()
