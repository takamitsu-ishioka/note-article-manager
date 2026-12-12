#!/bin/bash
# Windows 側の受け渡し先(chatgpt_saved_page_prepare.sh が作った
# /mnt/c/Temp/chatgpt_static_htmls/<名前>)に人が保存したファイルを、リポジトリの
# chatgpt_static_htmls/<名前>/ (.gitignore 対象)へコピーする。コピーが元と
# 一致したら受け渡し先を消す(Windows 側に写しを残さない)。
# 移した先のパスを stdout へ出す。次は chatgpt_saved_page_check.sh で検査する。
# 移し先が既にあれば上書きせずに止まる。
# --dry-run: コピーも削除もしない。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SAVE_ROOT="$REPO_DIR/chatgpt_static_htmls"
STAGE_ROOT="/mnt/c/Temp/chatgpt_static_htmls"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <stage_dir> [--dry-run]"
    echo "example: $BASENAME /mnt/c/Temp/chatgpt_static_htmls/2026-12-13_3"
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
stage_dir="${ARGS[0]%/}"
# Only a folder that prepare made: this script deletes it afterwards.
if [ "$(dirname "$stage_dir")" != "$STAGE_ROOT" ] || [ ! -d "$stage_dir" ]; then
  usage "Not a folder under $STAGE_ROOT: $stage_dir"
  exit 1
fi
name="$(basename "$stage_dir")"
dest="$SAVE_ROOT/$name"
if [ -e "$dest" ]; then
  echo "$BASENAME: $dest already exists, refusing to overwrite" >&2
  echo "Next: check what is in $dest, move it away if it is not needed, then run again" >&2
  exit 1
fi
if [ -z "$(ls -A "$stage_dir")" ]; then
  echo "$BASENAME: $stage_dir is empty: nothing was saved there" >&2
  echo "Next: save the page (Ctrl+S) and the images into C:\\Temp\\chatgpt_static_htmls\\$name, then run again" >&2
  exit 1
fi

{
  echo "=== $BASENAME"
  echo "from   : $stage_dir ($(find "$stage_dir" -type f | wc -l) files; deleted after a verified copy)"
  echo "to     : $dest"
  [ "$DRY_RUN" -eq 1 ] && echo "mode   : --dry-run (nothing is copied or deleted)"
} >&2
if [ "$DRY_RUN" -eq 1 ]; then
  echo "$dest"
  exit 0
fi

cp -r "$stage_dir" "$dest"
# Files from the Windows side arrive as 777; make them plain data.
find "$dest" -type d -exec chmod 755 {} +
find "$dest" -type f -exec chmod 644 {} +
if ! diff -r -q "$stage_dir" "$dest" >&2; then
  echo "$BASENAME: the copy differs from $stage_dir; both are left as they are" >&2
  echo "Next: compare the two folders, remove $dest, then run again" >&2
  exit 1
fi
rm -r "$stage_dir"
echo "$dest"
echo "$BASENAME: Next: run $SCRIPT_DIR/chatgpt_saved_page_check.sh $dest tsv" >&2
