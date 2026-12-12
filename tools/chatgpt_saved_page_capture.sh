#!/bin/bash
# ChatGPT の共有ページを、トークンの入らない形で記事の材料として保存する一本道。
# 自分では何も判断せず、次の部品を順に呼んで人の作業を待つだけ:
#   chatgpt_saved_page_prepare.sh <share_url>  Windows 側に受け渡し先を作り、シークレットウィンドウで開く
#   (人) スクロール → Ctrl+S → 生成画像を↓で保存 → Enter
#   chatgpt_saved_page_collect.sh <stage_dir>   リポジトリの chatgpt_static_htmls/ へ移す
#   chatgpt_saved_page_check.sh <saved_dir> tsv 検査。ng なら直してもらい、Enter で再検査
# すべて ok なら保存先のパスを stdout へ出す。
# exit code: 0 ok / 1 使い方の誤り・準備の失敗 / 2 人が中断した(q)
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <share_url>"
    echo "example: $BASENAME https://chatgpt.com/share/6b1dd51f-30c4-83e8-9a47-a4e3b3ad4537"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
if ! { : < /dev/tty; } 2>/dev/null; then
  echo "$BASENAME: needs a terminal to wait for you" >&2
  exit 1
fi

stage_dir="$("$SCRIPT_DIR/chatgpt_saved_page_prepare.sh" "$1")"

while true; do
  echo >&2
  read -r -p "Enter = collect the saved files, q = stop: " answer < /dev/tty
  if [ "$answer" = "q" ]; then
    echo "$BASENAME: stopped. $stage_dir is left as it is." >&2
    exit 2
  fi
  if save_dir="$("$SCRIPT_DIR/chatgpt_saved_page_collect.sh" "$stage_dir")"; then
    break
  fi
done

while true; do
  echo >&2
  read -r -p "Enter = check the saved files, q = stop: " answer < /dev/tty
  if [ "$answer" = "q" ]; then
    echo "$BASENAME: stopped. $save_dir is left as it is." >&2
    echo "Next: rmdir or rm -r it if you do not need it, or run $SCRIPT_DIR/chatgpt_saved_page_check.sh $save_dir tsv later" >&2
    exit 2
  fi
  if "$SCRIPT_DIR/chatgpt_saved_page_check.sh" "$save_dir" tsv >&2; then
    echo "$save_dir"
    echo "$BASENAME: Next: read the beginning and the end of the conversation in the saved page, then make the article material from $save_dir" >&2
    exit 0
  fi
  echo "$BASENAME: fix what is ng above in $save_dir (images: copy the missing ones into it; credentials/login_state: remove it and start again), then press Enter" >&2
done
