#!/usr/bin/env python3
"""Detect CLAUDE.md references without an adjacent explanatory blockquote.

The relationship between a principle and the article is editorial judgment;
this checker deliberately never invents or inserts an explanation.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REFERENCES = {
    "空の呼吸": "空（クウ）の呼吸",
    "DJC": "収束性中心主義（DJC）",
}
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def missing_annotations(markdown: str, claude_md: str) -> list[tuple[int, str]]:
    active = {term for term, original in REFERENCES.items() if original in claude_md}
    lines = markdown.splitlines()
    issues: list[tuple[int, str]] = []
    fenced: tuple[str, int] | None = None
    for index, line in enumerate(lines):
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if fenced is None:
                fenced = (marker[0], len(marker))
            elif marker[0] == fenced[0] and len(marker) >= fenced[1]:
                fenced = None
            continue
        if fenced or line.lstrip().startswith((">", "<blockquote>")):
            continue
        terms = [term for term in active if term in line]
        if not terms:
            continue
        next_line = next((later.strip() for later in lines[index + 1:] if later.strip()), "")
        if not next_line.startswith((">", "<blockquote>")):
            issues.extend((index + 1, term) for term in terms)
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="CLAUDE.mdへの言及に解説blockquoteがあるか確認する")
    parser.add_argument("article", type=Path)
    parser.add_argument("--claude-md", type=Path, required=True)
    args = parser.parse_args()
    if not args.article.is_file() or not args.claude_md.is_file():
        parser.error("article.md または CLAUDE.md が見つかりません")
    try:
        article_text = args.article.read_text(encoding="utf-8")
        claude_text = args.claude_md.read_text(encoding="utf-8")
        missing_sources = [term for term, original in REFERENCES.items() if term in article_text and original not in claude_text]
        if missing_sources:
            print(f"error: CLAUDE.md に対応する原文がありません: {', '.join(missing_sources)}", file=sys.stderr)
            return 2
        issues = missing_annotations(
            article_text,
            claude_text,
        )
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for line, term in issues:
        print(f"{args.article}:{line}: {term} の直後に解説blockquoteがありません", file=sys.stderr)
    if issues:
        return 2
    print(f"CLAUDE.mdへの既知の言及に解説blockquoteを確認しました: {args.article}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
