#!/bin/bash
# ChatGPT の共有ページを人がブラウザで保存する前の下準備をする。
#   1. Windows 側の受け渡し先 C:\Temp\chatgpt_static_htmls\<今日>_<次の連番>\ を作る
#      (Windows の Chrome は WSL の中へ保存できないため。連番はリポジトリの
#      chatgpt_static_htmls/ と受け渡し先の両方を見て決める)
#   2. そのフォルダーの Windows パスをクリップボードへ入れる(保存ダイアログに貼る)
#   3. <share_url> を Chrome のシークレットウィンドウで開く(ログインしていない
#      窓なので、保存したページにトークンが入らない。知識ベース KB-000013)
# 作った受け渡し先の(WSL から見た)パスを stdout へ出す。保存した後は
# chatgpt_saved_page_collect.sh <そのパス> でリポジトリへ移し、
# chatgpt_saved_page_check.sh で検査する。
# 人がやること(スクロール・Ctrl+S・画像の↓)は自動化しない(利用規約と、
# AI にブラウザを操作させない規則のため)。
# --dry-run: フォルダーを作らず、クリップボードもブラウザも触らない。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SAVE_ROOT="$REPO_DIR/chatgpt_static_htmls"
STAGE_ROOT="/mnt/c/Temp/chatgpt_static_htmls"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <share_url> [--dry-run]"
    echo "example: $BASENAME https://chatgpt.com/share/6b1dd51f-30c4-83e8-9a47-a4e3b3ad4537"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

DRY_RUN=0
ARGS=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    --*) usage "Unknown option: $arg"; exit 1 ;;
    *) ARGS+=("$arg") ;;
  esac
done
if [ "${#ARGS[@]}" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi
url="${ARGS[0]}"
# Only a plain share URL: it is passed to cmd.exe, so nothing cmd could parse.
if ! [[ "$url" =~ ^https://chatgpt\.com/share/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$ ]]; then
  usage "Not a ChatGPT share URL: $url"
  exit 1
fi
for cmd in cmd.exe clip.exe wslpath; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "$BASENAME: $cmd not found -- this only works inside WSL with interop enabled" >&2
    echo "Next: check WSL interop (cmd.exe /c ver)" >&2
    exit 1
  fi
done

today="$(date +%F)"
last=0
for d in "$SAVE_ROOT/${today}"_*/ "$STAGE_ROOT/${today}"_*/; do
  [ -d "$d" ] || continue
  n="$(basename "$d")"; n="${n##*_}"
  [[ "$n" =~ ^[0-9]+$ ]] && [ "$n" -gt "$last" ] && last="$n"
done
name="${today}_$((last + 1))"
save_dir="$STAGE_ROOT/$name"
win_path="C:\\Temp\\chatgpt_static_htmls\\$name"

{
  echo "=== $BASENAME"
  echo "share URL   : $url (Chrome, incognito)"
  echo "save folder : $save_dir (Windows side; collected into $SAVE_ROOT/$name later)"
  echo "clipboard   : $win_path"
  [ "$DRY_RUN" -eq 1 ] && echo "mode        : --dry-run (nothing is created or opened)"
} >&2

if [ "$DRY_RUN" -eq 1 ]; then
  echo "$save_dir"
  exit 0
fi

mkdir -p "$save_dir"
printf '%s' "$win_path" | clip.exe
if ! cmd.exe /c start chrome --incognito "$url" >/dev/null 2>&1; then
  echo "$BASENAME: failed to open Chrome (cmd.exe returned non-zero); $save_dir was created" >&2
  echo "Next: open $url in an incognito window by hand (Ctrl+Shift+N), then save into the folder above" >&2
  exit 1
fi
echo "$save_dir"
echo "$BASENAME: Next: scroll to the top and back, Ctrl+S (Web page, complete) and paste the folder path," >&2
echo "  save each generated image with its download button into the same folder," >&2
echo "  then run $SCRIPT_DIR/chatgpt_saved_page_collect.sh $save_dir" >&2
