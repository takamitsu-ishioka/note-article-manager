#!/usr/bin/env python3
"""Synchronize an edited note article's title from article.html.

The NOTE_TITLE markers are authoritative. The archived source is never changed.
If note_import.xml exists, rebuild it from the edited HTML as well.
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from datetime import datetime
from pathlib import Path

from export_note_import import editable_html_parts, wxr_document, wxr_item_from_html


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_DIR_RE = re.compile(r"^(\d{3})_(.+)$")
HTML_TITLE_RE = re.compile(r"<title\b[^>]*>.*?</title>", re.IGNORECASE | re.DOTALL)
MD_TITLE_RE = re.compile(r"^# .+$", re.MULTILINE)
IMAGE_TITLE_RE = re.compile(r"^タイトル[：:].*$", re.MULTILINE)


def replace_exactly_one(source: str, pattern: re.Pattern[str], replacement: str,
                        label: str) -> str:
    result, count = pattern.subn(lambda _match: replacement, source, count=2)
    if count != 1:
        raise ValueError(f"{label} は1箇所必要です（検出: {count}）")
    return result


def replace_first(source: str, pattern: re.Pattern[str], replacement: str,
                  label: str) -> str:
    match = pattern.search(source)
    if not match:
        raise ValueError(f"{label} が見つかりません")
    return source[:match.start()] + replacement + source[match.end():]


def sync(article_dir: Path, index_path: Path, check: bool = False) -> int:
    article_dir = article_dir.resolve()
    index_path = index_path.resolve()
    root = index_path.parent
    if article_dir.parent != root / "articles":
        raise ValueError(f"記事は {root / 'articles'} の直下に置いてください: {article_dir}")
    match = ARTICLE_DIR_RE.fullmatch(article_dir.name)
    if not match:
        raise ValueError(f"記事ディレクトリ名が <3桁番号>_<タイトル> ではありません: {article_dir.name}")
    number = match.group(1)
    html_path = article_dir / "article.html"
    md_path = article_dir / "article.md"
    if not html_path.is_file() or not md_path.is_file():
        raise ValueError("article.html と article.md が必要です")
    title, body = editable_html_parts(html_path)
    if any(char in title for char in "/\\<>\r\n\0") or any(ord(char) < 32 for char in title):
        raise ValueError(f"ディレクトリ名に使えないタイトルです: {title!r}")
    if title in (".", "..") or title != title.strip():
        raise ValueError(f"ディレクトリ名に使えないタイトルです: {title!r}")
    new_dir = article_dir.with_name(f"{number}_{title}")
    if new_dir != article_dir and new_dir.exists():
        raise ValueError(f"移動先が既に存在します: {new_dir}")

    index = index_path.read_text(encoding="utf-8")
    old_relative = f"articles/{article_dir.name}/article.md"
    index_line_re = re.compile(
        rf"^(?P<prefix>{re.escape(str(int(number)))}\. "
        rf"(?P<date>\d{{4}}-\d{{2}}-\d{{2}} \d{{2}}:\d{{2}}:\d{{2}}) — )"
        rf"\[.*\]\(<{re.escape(old_relative)}>\)$",
        re.MULTILINE,
    )
    index_matches = list(index_line_re.finditer(index))
    if len(index_matches) != 1:
        raise ValueError(f"index.md に記事 {number} の現在のパスが1件必要です（検出: {len(index_matches)}）")
    date = datetime.strptime(index_matches[0].group("date"), "%Y-%m-%d %H:%M:%S")
    new_relative = f"articles/{new_dir.name}/article.md"
    label = title.replace("\\", "\\\\").replace("]", "\\]")
    new_index_line = f'{index_matches[0].group("prefix")}[{label}](<{new_relative}>)'
    new_index = index_line_re.sub(lambda _match: new_index_line, index, count=1)

    html_source = html_path.read_text(encoding="utf-8")
    new_html = replace_exactly_one(
        html_source, HTML_TITLE_RE, f"<title>{html.escape(title)}</title>", "HTMLのtitleタグ"
    )
    md_source = md_path.read_text(encoding="utf-8")
    new_md = replace_first(md_source, MD_TITLE_RE, f"# {title}", "MarkdownのH1")
    updates = {html_path: new_html, md_path: new_md}

    image_path = article_dir / "title_image.md"
    if image_path.is_file():
        image_source = image_path.read_text(encoding="utf-8")
        updates[image_path] = replace_first(
            image_source, IMAGE_TITLE_RE, f"タイトル：{title}", "title_image.mdのタイトル"
        )

    xml_path = article_dir / "note_import.xml"
    if xml_path.is_file():
        updates[xml_path] = wxr_document([wxr_item_from_html(number, title, body, date)])

    changed = [path.name for path, content in updates.items()
               if path.read_text(encoding="utf-8") != content]
    if new_dir != article_dir:
        changed.append(f"directory: {article_dir.name} → {new_dir.name}")
    if index != new_index:
        changed.append("index.md")
    if check:
        if changed:
            print("要同期: " + ", ".join(changed))
            return 1
        print(f"同期済み: {new_dir}")
        return 0

    for path, content in updates.items():
        if path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
    if new_dir != article_dir:
        article_dir.rename(new_dir)
    if index != new_index:
        index_path.write_text(new_index, encoding="utf-8")
    print(f"同期しました: {new_dir} ({', '.join(changed) if changed else '変更なし'})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article_dir", type=Path, help="articles/<番号>_<旧タイトル> または新タイトル>")
    parser.add_argument("--index", type=Path, default=ROOT / "index.md", help="記事索引")
    parser.add_argument("--check", action="store_true", help="変更せず整合性だけ確認する")
    args = parser.parse_args()
    try:
        return sync(args.article_dir, args.index, args.check)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
