#!/bin/bash
# article.md の図(_fig*.png)を、図の定義 figures_make.py から作り直す。
# 図は二次情報なので "_" 始まりの名前で出力する(消しても再生成できる)。
# 出力先は <out_dir>。ふつうはこのスクリプトと同じディレクトリを渡す。
set -euo pipefail

BASENAME="$(basename "$0")"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <out_dir>"
    echo "example: $BASENAME $SCRIPT_DIR"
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

echo "Input:  $SCRIPT_DIR/figures_make.py" >&2
echo "Output: $1/_fig*.png (overwritten)" >&2
python3 "$SCRIPT_DIR/figures_make.py" "$1"
echo "Next: open $1/article.md in a Markdown viewer to check the figures." >&2
