#!/usr/bin/env python3
"""Prepare article 366 from its archived ChatGPT share conversation."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INLINE_MATH = {
    r"V=\frac{4}{3}\pi r^3": "V = (4/3)πr³",
    r"S=4\pi r^2": "S = 4πr²",
    "V": "V",
    "S": "S",
    r"S\propto V^{2/3}": "S ∝ V^(2/3)",
    "k": "k",
}
DISPLAY_MATH = {
    r"\frac{dV}{dt}=kS": "dV/dt = kS",
    r"S\propto V": "S ∝ V",
    r"\frac{dV}{dt}=kV": "dV/dt = kV",
    r"\boxed{V(t)=V_0e^{kt}}": "V(t) = V₀e^(kt)",
    r"\frac{dV}{dt}=k(t)V": "dV/dt = k(t)V",
    r"\frac{dV}{dt}=k(V)V": "dV/dt = k(V)V",
}


def replace_math(match: re.Match[str], mapping: dict[str, str], kind: str) -> str:
    expression = match.group(1).strip()
    if expression not in mapping:
        raise ValueError(f"Unknown {kind} math: {expression!r}")
    value = mapping[expression]
    return f"```text\n{value}\n```" if kind == "display" else value


def main() -> None:
    article = HERE / "article.md"
    subprocess.run(
        [sys.executable, str(ROOT / "tools/prepare_note_article.py"),
         str(HERE / "backup/source.md"), str(article)],
        check=True,
    )
    text = article.read_text(encoding="utf-8")
    text, state = re.subn(r"^\{@body const \[phase,setPhase\]=DIL\.useState\(0\)\}\n", "", text,
                          flags=re.MULTILINE)
    if state != 1:
        raise ValueError(f"Expected one slider state declaration, found {state}")
    text, components = re.subn(r"\n```genui\n.*?\n```", "", text, flags=re.DOTALL)
    if components != 2:
        raise ValueError(f"Expected two UI diagrams, found {components}")
    text = text.replace(
        "TODO: component2.png",
        "TODO: component2.png\n\n*概念実証の3段階：束ね相 → 相転移 → 解き相。元の共有ページではスライダーで切り替え可能。*",
    )
    text = text.replace("![図1](figure1.png)", "TODO: figure1.png")
    text = text.replace("&#x20;", "")
    text, inline_count = re.subn(r"\\\((.*?)\\\)",
                                 lambda m: replace_math(m, INLINE_MATH, "inline"), text, flags=re.DOTALL)
    text, display_count = re.subn(r"\\\[\s*(.*?)\s*\\\]",
                                  lambda m: replace_math(m, DISPLAY_MATH, "display"), text, flags=re.DOTALL)
    if (inline_count, display_count) != (6, 6):
        raise ValueError(f"Expected 6 inline and 6 display formulas, found {inline_count}, {display_count}")
    text, suggestions = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", text, flags=re.DOTALL)
    if suggestions != 1:
        raise ValueError(f"Expected one closing suggestion block, found {suggestions}")
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip()
    text += "\n\n#シン・対話篇 #生成AI #可視化 #世界モデル #ソフトウェア\n"
    article.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
