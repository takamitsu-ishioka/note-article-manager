#!/usr/bin/env python3
"""Add target="_blank" to links in an editable note article HTML file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ANCHOR_RE = re.compile(r"<a\b(?:\"[^\"]*\"|'[^']*'|[^'\">])*>", re.IGNORECASE)
ATTRIBUTE_RE = re.compile(r"\s+([^\s=/>]+)(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+))?")


def normalize(html: str) -> tuple[str, int]:
    changed = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal changed
        tag = match.group(0)
        attributes = list(ATTRIBUTE_RE.finditer(tag[2:-1]))
        if not any(attribute.group(1).lower() == "href" for attribute in attributes):
            return tag
        target = next((attribute for attribute in attributes if attribute.group(1).lower() == "target"), None)
        if target:
            original = target.group(0)
            whitespace = original[:original.find(target.group(1))]
            start, end = target.start() + 2, target.end() + 2
            updated = tag[:start] + whitespace + 'target="_blank"' + tag[end:]
        else:
            updated = tag[:-1] + ' target="_blank">'
        changed += updated != tag
        return updated

    return ANCHOR_RE.sub(replace, html), changed


def main() -> int:
    parser = argparse.ArgumentParser(description="記事HTMLのリンクへ target=\"_blank\" を付ける")
    parser.add_argument("html", type=Path)
    parser.add_argument("--check", action="store_true", help="変更せず、不足があれば終了コード2で報告する")
    args = parser.parse_args()
    if not args.html.is_file():
        parser.error(f"HTMLが見つかりません: {args.html}")
    try:
        original = args.html.read_text(encoding="utf-8")
        updated, changed = normalize(original)
        if changed and not args.check:
            args.html.write_text(updated, encoding="utf-8", newline="\n")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"target=\"_blank\" が不足していたリンク: {changed} 件 ({args.html})")
    return 2 if args.check and changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
