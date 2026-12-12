#!/usr/bin/env python3
"""Convert simple LaTeX math in article.md to note-friendly plain text.

Handles display ``\\[...\\]`` and inline ``\\(...\\)`` outside fenced code.
Unknown TeX commands fail without changing the article; complex formulas need
manual rewriting or the existing image-rendering workflow.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


INLINE_RE = re.compile(r"\\\((.*?)\\\)")
COMMAND_RE = re.compile(r"\\([A-Za-z]+)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
COMMANDS = {
    "times": "×",
    "cdot": "·",
    "div": "÷",
    "pm": "±",
    "leq": "≤",
    "geq": "≥",
    "neq": "≠",
    "approx": "≈",
    "theta": "θ",
    "pi": "π",
}


def plain_math(expression: str) -> str:
    """Convert a deliberately small, unambiguous TeX subset."""
    def replace(match: re.Match[str]) -> str:
        command = match.group(1)
        if command not in COMMANDS:
            raise ValueError(f"未対応のTeXコマンド: \\{command}")
        return COMMANDS[command]

    result = COMMAND_RE.sub(replace, expression.strip())
    if "\\" in result or "{" in result or "}" in result or "^" in result or "_" in result:
        raise ValueError(f"手作業で確認が必要なTeX数式: {expression.strip()}")
    result = re.sub(r"[ \t]*=[ \t]*", " = ", result)
    result = re.sub(r"[ \t]*×[ \t]*", " × ", result)
    return re.sub(r"[ \t]+", " ", result)


def normalize(markdown: str) -> tuple[str, int]:
    lines = markdown.splitlines()
    output: list[str] = []
    changed = 0
    index = 0
    fence: tuple[str, int] | None = None
    while index < len(lines):
        line = lines[index]
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = (marker[0], len(marker))
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None
            output.append(line)
            index += 1
            continue
        if fence is not None:
            output.append(line)
            index += 1
            continue
        if line.strip() == r"\[":
            close = index + 1
            while close < len(lines) and lines[close].strip() != r"\]":
                close += 1
            if close == len(lines):
                raise ValueError(f"{index + 1}行目: \\[ に対応する \\] がありません")
            expression = "\n".join(lines[index + 1:close]).strip()
            if not expression:
                raise ValueError(f"{index + 1}行目: 空の表示数式です")
            output.extend(["```text", plain_math(expression), "```"])
            changed += 1
            index = close + 1
            continue
        if r"\[" in line or r"\]" in line:
            raise ValueError(f"{index + 1}行目: 行途中の表示数式は手作業で確認してください")
        replaced, count = INLINE_RE.subn(lambda match: plain_math(match.group(1)), line)
        if r"\(" in replaced or r"\)" in replaced:
            raise ValueError(f"{index + 1}行目: 対応しないインライン数式があります")
        output.append(replaced)
        changed += count
        index += 1
    suffix = "\n" if markdown.endswith("\n") else ""
    return "\n".join(output) + suffix, changed


def convert(article: Path) -> int:
    original = article.read_text(encoding="utf-8")
    normalized, changed = normalize(original)
    if normalized != original:
        article.write_text(normalized, encoding="utf-8", newline="\n")
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="article.md の単純な \\[...\\] と \\(...\\) を平文に変換する")
    parser.add_argument("article", type=Path)
    args = parser.parse_args()
    if not args.article.is_file():
        parser.error(f"article.md が見つかりません: {args.article}")
    try:
        count = convert(args.article)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"TeX表記を {count} 件変換しました: {args.article}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
