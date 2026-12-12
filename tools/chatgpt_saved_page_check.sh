#!/bin/bash
# ブラウザで「ウェブページ、完全」保存した ChatGPT のページ(<saved_dir>)を、
# 記事の材料にする前に検査し、結果を1項目1行で stdout へ出す。
#   credentials : ログイン中の資格情報(accessToken・セッションCookie名・ユーザーID・
#                 実在のメールアドレス)が、フォルダー内のどのファイルにも無いこと。値は出さない
#   login_state : 保存したページが logged_in ではないこと(シークレットウィンドウで保存したか)
#   images      : src="blob:" の画像(Ctrl+S では本体が保存されない)の数だけ、
#                 <saved_dir> 直下に画像ファイル(↓ボタンで保存したもの)があること
#   turns_*     : 会話の欠けの手がかり(info。合否には使わない)
# exit code: 0 すべて ok / 1 使い方の誤り / 2 ng がある
# 背景: 2026-12-13、ログインしたまま保存したページを公開リポジトリへ push し、
# トークンが漏れた(知識ベース KB-000013)。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <saved_dir> <tsv|json>"
    echo "example: $BASENAME chatgpt_static_htmls/2026-12-13_2 tsv"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 2 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
case "$2" in
  tsv|json) ;;
  *) usage "Unknown format: $2"; exit 1 ;;
esac
if [ ! -d "$1" ]; then
  usage "Not a directory: $1"
  exit 1
fi

exec python3 "$SCRIPT_DIR/chatgpt_saved_page_check.py" "$1" "$2"
