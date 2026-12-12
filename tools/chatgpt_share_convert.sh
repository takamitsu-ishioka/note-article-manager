#!/bin/bash
# ChatGPT共有ページのHTMLまたは共有APIのJSON(stdin)から対話を取り出し、<output_dir>へ保存する。
#   source.md          : ChatGPT Exporter互換の ## Prompt: / ## Response: 形式
#   figureN.svg / .png : 回答中のSVG図(テンプレート展開済み)とそのPNG
#   _conversation.json : 共有ページから取り出した会話データ(再変換用の原本)
# SVG以外のUI部品(grid/box等)は図にできないため、TODO行と原文の genui ブロックを残す。
# 既存の<output_dir>は上書きしない。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <output_dir> [--dry-run] [--confirm] < share_page.html"
    echo "example: tools/chatgpt_share_fetch.sh https://chatgpt.com/share/<id> | $BASENAME tmp/AI課金問題の整理"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

OPTS=()
ARGS=()
for arg in "$@"; do
  case "$arg" in
    --dry-run|--confirm) OPTS+=("$arg") ;;
    --*) usage "Unknown option: $arg"; exit 1 ;;
    *) ARGS+=("$arg") ;;
  esac
done
if [ "${#ARGS[@]}" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
if [ -t 0 ]; then
  usage "No input on stdin"
  exit 1
fi
if [ -e "${ARGS[0]}" ]; then
  echo "$BASENAME: output_dir already exists, refusing to overwrite: ${ARGS[0]}" >&2
  echo "$BASENAME: Next: 別の出力先を指定するか、既存ディレクトリを退避してから再実行してください" >&2
  exit 1
fi
if ! command -v convert >/dev/null; then
  echo "$BASENAME: ImageMagick (convert) not found" >&2
  echo "$BASENAME: Next: sudo apt install imagemagick を実行してください" >&2
  exit 1
fi

exec python3 "$SCRIPT_DIR/chatgpt_share_convert.py" "${ARGS[0]}" "${OPTS[@]}"
