#!/usr/bin/env python3
"""Prepare article 364 from its archived ChatGPT share conversation."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def replace_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}, found {text.count(old)}")
    return text.replace(old, new)


def main() -> None:
    article = HERE / "article.md"
    subprocess.run(
        [sys.executable, str(ROOT / "tools/prepare_note_article.py"),
         str(HERE / "backup/source.md"), str(article)],
        check=True,
    )
    text = article.read_text(encoding="utf-8")
    text = replace_once(text, "# 生成AIによる変化加速", "# 文明のプラズマ化")
    text = replace_once(text, "![図1](figure1.png)", "TODO: figure1.png")
    text, count = re.subn(r"\n```genui\n.*?\n```", "", text, flags=re.DOTALL)
    if count != 1:
        raise ValueError(f"Expected one UI diagram, found {count}")
    text = replace_once(text, "## 文明の加熱装置", "### 文明の加熱装置")
    text, count = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", text, flags=re.DOTALL)
    if count != 1:
        raise ValueError(f"Expected one closing suggestion block, found {count}")
    text = re.sub(r"\n{3,}", "\n\n", text).rstrip()
    text += "\n\n#生成AI #AI #社会変化 #文明論\n"
    article.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
