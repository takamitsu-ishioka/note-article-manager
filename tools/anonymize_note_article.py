#!/usr/bin/env python3
"""Apply an article's name substitutions and external-link policy, then rebuild WXR.

Usage: python3 tools/anonymize_note_article.py articles/355_チームの開発効率の向上
The mapping lives in anonymization.json beside article.md. The source backup is untouched.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\((https?://[^\s)]+)\)")
HTML_TAG = re.compile(r"(<[^>]+>)")
ANCHOR_OPEN = re.compile(r"<a\b[^>]*>", re.IGNORECASE)
TARGET = re.compile(r"\s+target\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+)", re.IGNORECASE)


def replace_visible_html(source: str, mapping: dict[str, str]) -> str:
    # Tags and their attributes (including image and link URLs) stay untouched.
    fragments = HTML_TAG.split(source)
    for index in range(0, len(fragments), 2):
        for old, new in mapping.items():
            fragments[index] = fragments[index].replace(old, new)
    return "".join(fragments)


def open_in_new_tab(match: re.Match[str]) -> str:
    tag = TARGET.sub("", match.group())
    return tag[:-1] + ' target="_blank">'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article_dir", type=Path)
    args = parser.parse_args()
    article_dir = args.article_dir.resolve()
    mapping = json.loads((article_dir / "anonymization.json").read_text(encoding="utf-8"))
    if not mapping or any(not old or not new for old, new in mapping.items()):
        parser.error("anonymization.json must contain non-empty original and replacement strings")

    markdown_path = article_dir / "article.md"
    html_path = article_dir / "article.html"
    markdown = markdown_path.read_text(encoding="utf-8")
    html = html_path.read_text(encoding="utf-8")

    # Keep URL destinations verbatim; only the visible label is substituted.
    markdown = MARKDOWN_LINK.sub(r'<a href="\2" target="_blank">\1</a>', markdown)
    markdown = replace_visible_html(markdown, mapping)
    html = replace_visible_html(html, mapping)
    html = ANCHOR_OPEN.sub(open_in_new_tab, html)

    markdown_path.write_text(markdown, encoding="utf-8")
    html_path.write_text(html, encoding="utf-8")

    metadata = json.loads((article_dir / "backup/source_metadata.json").read_text(encoding="utf-8"))
    issue_date = datetime.fromisoformat(metadata["issue_created_at"].replace("Z", "+00:00"))
    local_date = issue_date.astimezone(ZoneInfo("Asia/Tokyo")).strftime("%Y-%m-%d %H:%M:%S")
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/export_note_import.py"),
            str(article_dir),
            "-o", str(article_dir / "note_import.xml"),
            "--format", "wxr",
            "--html-source", str(html_path),
            "--date", local_date,
        ],
        check=True,
        cwd=ROOT,
    )


if __name__ == "__main__":
    main()
