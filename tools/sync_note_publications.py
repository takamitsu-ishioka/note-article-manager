#!/usr/bin/env python3
"""Fill publication.yml URLs from the owner's public note article list.

The note endpoint used here is public but undocumented. Run without --apply to
review matches before changing local metadata.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
INDEX_RE = re.compile(r"^\d+\. (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) — \[.*\]\(<(articles/[^>]+/article\.md)>\)$")
# 値の後ろの「# 公開後に記入」のようなコメントを許す(手順書の見本どおりに作ると付く)。
COMMENT = r"[ \t]*(?:#.*)?$"
URL_RE = re.compile(r'^url: (?:"([^"]*)"|([^\s#]+))' + COMMENT, re.MULTILINE)
STATUS_RE = re.compile(r"^status: (\w+)" + COMMENT, re.MULTILINE)
TITLE_SUFFIXES = ("―", "—", "-", "（", "(")


def normalize(title: str) -> str:
    return re.sub(r"\s+", " ", title.replace("\u200b", "")).strip()


def article_dates() -> dict[str, datetime]:
    dates = {}
    for line in (ROOT / "index.md").read_text(encoding="utf-8").splitlines():
        if match := INDEX_RE.match(line):
            dates[str(ROOT / match.group(2)).removesuffix("/article.md")] = datetime.fromisoformat(match.group(1))
    return dates


def fetch_public_articles(account: str) -> list[dict]:
    articles = []
    for page in range(1, 201):
        url = f"https://note.com/api/v2/creators/{account}/contents?kind=note&page={page}"
        request = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        for attempt in range(3):
            try:
                with urlopen(request, timeout=20) as response:
                    data = json.load(response)["data"]
                break
            except (OSError, ValueError, KeyError):
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)
        articles.extend(item for item in data["contents"] if item.get("status") == "published")
        if data["isLastPage"]:
            return articles
    raise RuntimeError("note記事一覧が200ページを超えました。処理を中止します。")


def match_article(title: str, created: datetime | None, public: list[dict]) -> tuple[dict | None, str]:
    title = normalize(title)
    exact = [item for item in public if normalize(item["name"]) == title]
    if len(exact) == 1:
        return exact[0], "exact"
    if exact:
        return None, "ambiguous exact title"

    prefixes = []
    for item in public:
        name = normalize(item["name"])
        if not name.startswith(title) or not name[len(title):].startswith(TITLE_SUFFIXES):
            continue
        published = datetime.fromisoformat(item["publishAt"]).replace(tzinfo=None)
        if created is None or published >= created:
            prefixes.append(item)
    if len(prefixes) == 1:
        return prefixes[0], "unique title prefix"
    if prefixes:
        return None, "ambiguous title prefix"

    similar = []
    for item in public:
        published = datetime.fromisoformat(item["publishAt"]).replace(tzinfo=None)
        if created is not None and published < created:
            continue
        score = SequenceMatcher(None, title, normalize(item["name"])).ratio()
        similar.append((score, item))
    similar.sort(key=lambda match: match[0], reverse=True)
    if similar and similar[0][0] >= 0.9 and (len(similar) == 1 or similar[0][0] - similar[1][0] >= 0.15):
        return similar[0][1], "strong title similarity"
    return None, "unmatched"


def main() -> int:
    parser = argparse.ArgumentParser(description="公開済みnote記事のURLをpublication.ymlへ同期する")
    parser.add_argument("--account", default="kisaburo_y", help="noteのアカウント名")
    parser.add_argument("--cache", type=Path, help="保存した公開記事一覧JSONを使う（APIが一時的に失敗する場合）")
    parser.add_argument("--apply", action="store_true", help="一致した記事のpublication.ymlを更新する")
    args = parser.parse_args()

    public = json.loads(args.cache.read_text(encoding="utf-8")) if args.cache else fetch_public_articles(args.account)
    dates = article_dates()
    updated = 0
    unresolved = []
    for path in sorted((ROOT / "articles").glob("*/publication.yml")):
        source = path.read_text(encoding="utf-8")
        if not re.search(r"^platform: note" + COMMENT, source, re.MULTILINE):
            continue
        title = path.parent.name.split("_", 1)[1]
        item, method = match_article(title, dates.get(str(path.parent)), public)
        if item is None:
            unresolved.append((path.parent.name, method))
            continue
        url = item.get("noteUrl", "")
        if not re.fullmatch(rf"https://note\.com/{re.escape(args.account)}/n/n[a-f0-9]+", url):
            unresolved.append((path.parent.name, "invalid URL"))
            continue
        old_url = URL_RE.search(source)
        if old_url is None:
            unresolved.append((path.parent.name, "missing url field"))
            continue
        existing = old_url.group(1) or old_url.group(2) or ""
        if existing and existing != url:
            unresolved.append((path.parent.name, f"existing URL differs: {existing}"))
            continue
        if existing == url and (STATUS_RE.search(source) or [None, None])[1] == "published":
            continue
        print(f"{method}: {path.parent.name} -> {url}")
        if args.apply:
            source = STATUS_RE.sub("status: published", source, count=1)
            source = URL_RE.sub(f'url: "{url}"', source, count=1)
            path.write_text(source, encoding="utf-8")
        updated += 1

    print(f"public={len(public)} {'updated' if args.apply else 'would_update'}={updated} unresolved={len(unresolved)}")
    for name, reason in unresolved:
        print(f"UNRESOLVED {name}: {reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
