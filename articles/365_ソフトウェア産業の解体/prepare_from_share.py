#!/usr/bin/env python3
"""Prepare article 365 from its archived ChatGPT share conversation."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main() -> None:
    article = HERE / "article.md"
    subprocess.run(
        [sys.executable, str(ROOT / "tools/prepare_note_article.py"),
         str(HERE / "backup/source.md"), str(article)],
        check=True,
    )
    text = article.read_text(encoding="utf-8")
    old_figures = (
        "![図1](figure1.png)\n\n![図2](figure2.png)\n\n"
        "*従来：工程による分業*\n\n*今後：専門知識による分業*"
    )
    new_figures = (
        "TODO: figure1.png\n\n*従来：工程による分業*\n\n"
        "TODO: figure2.png\n\n*今後：専門知識による分業*"
    )
    if text.count(old_figures) != 1:
        raise ValueError("Expected one paired figure-and-caption block")
    text = text.replace(old_figures, new_figures)
    text, components = re.subn(r"\n```genui\n.*?\n```", "", text, flags=re.DOTALL)
    if components != 3:
        raise ValueError(f"Expected three UI diagrams, found {components}")
    text = text.replace("<MemoryCite />", "")
    text, suggestions = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", text, flags=re.DOTALL)
    if suggestions != 1:
        raise ValueError(f"Expected one closing suggestion block, found {suggestions}")
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip()
    text += "\n\n#シン・対話篇 #生成AI #ソフトウェア #プログラミング #API\n"
    article.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
