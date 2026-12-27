#!/bin/bash
# ChatGPT が書いた記事案の HTML（stdin。<article> の中が本文）を、note 用の Markdown（stdout）にする。
# 文は変えない。元の HTML と文字単位で比べ、違えば何も出さない。知らない部品（画像など）があれば、止まって知らせる。
# 会話を保存したページは対象外（chatgpt_saved_page_convert.sh を使う）。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ "$#" -ne 0 ] || [ -t 0 ]; then
  {
    [ "$#" -eq 0 ] && echo "$BASENAME: No input on stdin" || echo "$BASENAME: Too many arguments"
    echo "usage: $BASENAME < draft.html > article.md"
    echo "example: $BASENAME < /mnt/c/Temp/chatgpt_static_htmls/2026-12-27_1/draft.html"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
  exit 1
fi
exec python3 "$SCRIPT_DIR/chatgpt_draft_html_convert.py"
