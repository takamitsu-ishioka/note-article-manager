#!/usr/bin/env python3
"""Render the reviewed Markdown with nested lists and source line breaks."""

from pathlib import Path
import re
import sys

from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from export_note_import import html_preview  # noqa: E402

ASSETS = "https://takamitsu-ishioka.github.io/note-article-manager/note-assets/372"


def main() -> None:
    source = (HERE / "article.md").read_text(encoding="utf-8")
    first, _, body = source.partition("\n")
    if not first.startswith("# "):
        raise ValueError("Missing H1 title")
    title = first[2:].strip()
    count = 0

    def public_image(match: re.Match[str]) -> str:
        nonlocal count
        filename = match.group(1)
        if not (HERE / filename).is_file():
            raise FileNotFoundError(filename)
        count += 1
        return f"]({ASSETS}/{filename})"

    body = re.sub(r"\]\((_fig\d+_[^)]+\.png)\)", public_image, body)
    if count != 6:
        raise ValueError(f"Expected six images, found {count}")
    rendered = MarkdownIt("commonmark", {"breaks": True, "html": False}).render(body).rstrip()
    if rendered.count("<img ") != 6 or rendered.count("<ul>") < 2:
        raise ValueError("Image or list conversion failed")
    (HERE / "article.html").write_text(html_preview(title, rendered), encoding="utf-8")


if __name__ == "__main__":
    main()
