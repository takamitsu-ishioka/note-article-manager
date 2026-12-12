#!/usr/bin/env python3
"""Apply only formatting cleanup to the archived shared conversation."""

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
    text, count = re.subn(r"\n```genui\n.*?\n```", "", text, flags=re.DOTALL)
    if count != 1:
        raise ValueError(f"Expected one UI diagram, found {count}")
    text = re.sub(r"</?WritingBlock\b[^>]*>", "", text)
    text = re.sub(r"<MemoryCite\s*/>", "", text)
    lines = text.splitlines()
    lines[0] = "# シン・幸福論"
    for index in range(1, len(lines)):
        if lines[index].startswith("# "):
            lines[index] = "#" + lines[index]
    text = "\n".join(lines).rstrip() + "\n\n#シン・対話篇 #演繹 #幸福論\n"
    article.write_text(text, encoding="utf-8")
    print(f"Prepared {article}: one UI diagram, presentation tags removed")


if __name__ == "__main__":
    main()
