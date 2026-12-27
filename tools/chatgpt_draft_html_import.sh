#!/bin/bash
# ChatGPT が書いた記事案の HTML を、次の番号の記事にする: articles/<番号>_<タイトル>/。タイトルは記事案の <h1>。
# 作る物: backup/source.html（原本の写し）、article.md、表の画像、publication.yml、title_image.md。
# 表の画像は docs/note-assets/<番号>/ にも置き、index.md に 1 行足す。同じタイトルの記事があれば止まる。commit はしない。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <draft.html> [--dry-run]"
    echo "example: $BASENAME /mnt/c/Temp/chatgpt_static_htmls/2026-12-27_1/draft.html"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
  exit 1
}

dry_run=false
args=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) dry_run=true ;;
    -*) usage "Unknown option: $arg" ;;
    *) args+=("$arg") ;;
  esac
done
[ "${#args[@]}" -eq 1 ] || usage "Expected exactly one draft"
source_file="${args[0]}"
[ -f "$source_file" ] || usage "No such file: $source_file"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
"$SCRIPT_DIR/chatgpt_draft_html_convert.sh" < "$source_file" > "$work/article.md"
title="$(head -n 1 "$work/article.md")"; title="${title#\# }"
case "$title" in ""|.|..|*[/\\\<\>]*) echo "$BASENAME: the title cannot be a folder name: $title. Next: change <h1> in the draft." >&2; exit 1 ;; esac
for d in "$REPO_ROOT"/articles/[0-9][0-9][0-9]_*; do
  last="$(basename "$d")"
  [ "${last#*_}" != "$title" ] || { echo "$BASENAME: already an article: $last. Next: edit that one, or change <h1> in the draft." >&2; exit 1; }
done
number="$(printf '%03d' $((10#${last%%_*} + 1)))"
article="articles/${number}_$title"; assets="docs/note-assets/$number"
written="$(date -r "$source_file" '+%Y-%m-%d %H:%M:%S')"
echo "Input:  $source_file" >&2
echo "Output: $article/ (new), $assets/ (new, if there are tables), index.md (1 line added)" >&2
if [ "$dry_run" = true ]; then
  echo "$BASENAME: dry run, nothing written. Next: run without --dry-run." >&2
  exit 0
fi
[ ! -e "$REPO_ROOT/$assets" ] || { echo "$BASENAME: already there: $assets. Next: see what it is." >&2; exit 1; }

mkdir "$work/backup"
cp "$source_file" "$work/backup/source.html"
printf 'platform: note\nstatus: draft\nslug: ""\nurl: ""\n' > "$work/publication.yml"
cp "$REPO_ROOT/templates/title_image.md" "$work/title_image.md"
if grep -q '^| --- ' "$work/article.md"; then
  python3 "$SCRIPT_DIR/render_markdown_tables.py" "$work/article.md" >&2
fi
cp -r "$work" "$REPO_ROOT/$article"; chmod 755 "$REPO_ROOT/$article"
for image in "$work"/table*.png; do
  [ -e "$image" ] || continue
  mkdir -p "$REPO_ROOT/$assets"; cp "$image" "$REPO_ROOT/$assets/"
done
echo "$((10#$number)). $written — [$title](<$article/article.md>)" >> "$REPO_ROOT/index.md"
echo "$article"
echo "$BASENAME: done. Next: add links, notes and hashtags to article.md, and the motif to title_image.md." >&2
