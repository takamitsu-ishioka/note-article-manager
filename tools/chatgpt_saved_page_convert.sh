#!/bin/bash
# ブラウザで保存した ChatGPT の共有ページ(<saved_dir>、chatgpt_saved_page_check.sh で
# ok のもの)から会話を取り出し、source.md を stdout へ出す。形式は既存の記事と同じ
# ChatGPT Exporter 互換(# 題名、**Link:**、## Prompt: / ## Response:)。
# 生成画像だけの発言は「TODO: <保存した画像のファイル名>」の行にする。
# ページに埋め込まれた JSON と、表示用 HTML の発言数を突き合わせ、
# 食い違えば何も出さずに exit 2。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <saved_dir>"
    echo "example: $BASENAME chatgpt_static_htmls/2026-12-13_3 > /tmp/source.md"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
if [ ! -d "$1" ]; then
  usage "Not a directory: $1"
  exit 1
fi

exec python3 "$SCRIPT_DIR/chatgpt_saved_page_convert.py" "$1"
