#!/usr/bin/env python3
"""Prepare article 371 from its archived ChatGPT share conversation."""

from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main() -> None:
    article = HERE / "article.md"
    subprocess.run([sys.executable, str(ROOT / "tools/prepare_note_article.py"),
                    str(HERE / "backup/source.md"), str(article)], check=True)
    body = article.read_text(encoding="utf-8")
    # The source has strong emphasis extending over several deliberate lines.
    body = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", body)
    diagram_number = 0
    def replace_diagram(match: re.Match[str]) -> str:
        nonlocal diagram_number
        diagram_number += 1
        return f"TODO: diagram{diagram_number}.png"
    body = re.sub(r"```mermaid\n.*?\n```|<svg\s.*?</svg>",
                  replace_diagram, body, flags=re.DOTALL)
    if diagram_number != 4:
        raise ValueError(f"Expected four diagrams, found {diagram_number}")
    body, suggestions = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", body,
                                flags=re.DOTALL)
    if suggestions != 1:
        raise ValueError(f"Expected one closing suggestion block, found {suggestions}")
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip()
    body += "\n\n\n#シン・対話篇 #研究開発 #問題解決 #幸福論 #試行錯誤\n"
    article.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
