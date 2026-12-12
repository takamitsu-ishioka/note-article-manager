#!/usr/bin/env python3
"""Prepare article 358 from its archived ChatGPT share conversation.

Run before rendering tables. The untouched source stays in backup/source.md.
"""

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
    text, components = re.subn(r"\n```genui\n.*?\n```", "", text, flags=re.DOTALL)
    if components != 4:
        raise ValueError(f"Expected four UI diagrams, found {components}")
    text, mermaid = re.subn(r"```mermaid\n.*?\n```", "TODO: component5.png", text, flags=re.DOTALL)
    if mermaid != 1:
        raise ValueError(f"Expected one Mermaid diagram, found {mermaid}")
    text = re.sub(r"</?WritingBlock\b[^>]*>", "", text)
    # Search-result titles in the shared page can contain newlines or truncation.
    for url, label in (
        ("https://www.mhlw.go.jp/content/12200000/001514702.pdf", "発達障害者支援法の支援対象に関する資料"),
        ("https://jsite.mhlw.go.jp/kyoto-roudoukyoku/content/contents/002599817.pdf", "京都労働局の資料"),
    ):
        pattern = r"\[[^\]]*\]\(" + re.escape(url) + r"\)"
        text, count = re.subn(pattern, f"[{label}]({url})", text, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"Expected one citation to {url}, found {count}")
    text = re.sub(r"\n---\n\nIf you want, I can:.*\Z", "", text, flags=re.DOTALL)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = text.rstrip() + "\n\n#シン・対話篇 #モノとコト #精神医学 #分類 #労働法 #制度設計\n"
    article.write_text(text, encoding="utf-8")
    print(f"Prepared {article}: four UI diagrams and one Mermaid diagram")


if __name__ == "__main__":
    main()
