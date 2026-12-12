#!/usr/bin/env python3
"""Prepare article 368 from the archived ChatGPT share conversation."""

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
    body = re.sub(r"\*\*([^*\n]+)\n([^*\n]+)\*\*",
                  r"<strong>\1\n\2</strong>", body)
    body, components = re.subn(r"\n```genui\n.*?\n```", "", body, flags=re.DOTALL)
    if components != 1:
        raise ValueError(f"Expected one GenUI component, found {components}")
    body, suggestions = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", body, flags=re.DOTALL)
    if suggestions != 1:
        raise ValueError(f"Expected one closing suggestion block, found {suggestions}")
    body = body.replace(
        "年金機構が受給者に年金の額を聞くな💢の件",
        '<a href="https://note.com/kisaburo_y/n/n7c9cb74e5c20" target="_blank">'
        "年金機構が受給者に年金の額を聞くな💢の件</a>", 1)
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip()
    body += "\n\n\n#シン・対話篇 #交通 #自動運転 #システム設計 #UI\n"
    article.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
