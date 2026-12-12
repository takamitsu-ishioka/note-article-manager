#!/bin/bash
# ChatGPTの共有リンク(https://chatgpt.com/share/<id>)を取得し、stdoutへ
# HTMLまたは共有APIのJSONをそのまま出力する。変換は chatgpt_share_convert.sh が担当する。
# 共有ページは削除され得る不変の一次情報なので、必要ならリダイレクトで保存する。
set -euo pipefail

BASENAME="$(basename "$0")"

usage() {
  {
    echo "$BASENAME: $1"
    echo "usage: $BASENAME <share_url>"
    echo "example: $BASENAME https://chatgpt.com/share/6b07b23d-b01c-83e8-8346-c2bcfa857f88 | tools/chatgpt_share_convert.sh tmp/foo"
    echo
    awk 'NR>1 && /^#/{sub(/^# ?/,""); print; next} NR>1{exit}' "$0"
  } >&2
}

for arg in "$@"; do
  case "$arg" in
    --*) usage "Unknown option: $arg"; exit 1 ;;
  esac
done
if [ "$#" -ne 1 ]; then
  usage "Wrong number of arguments"
  exit 1
fi

URL="$1"
if [[ ! "$URL" =~ ^https://(chatgpt\.com|chat\.openai\.com)/share/[0-9a-fA-F-]+/?$ ]]; then
  usage "Not a ChatGPT share URL: $URL"
  exit 1
fi

echo "$BASENAME: input: $URL" >&2
  echo "$BASENAME: output: stdout (HTML or JSON)" >&2

TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT
STATUS="$(curl -sSL --max-time 60 \
  -A 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36' \
  -o "$TMP" -w '%{http_code}' "$URL")" || {
  echo "$BASENAME: curl failed" >&2
  echo "$BASENAME: Next: ネットワーク接続を確認して再実行してください" >&2
  exit 1
}
if [ "$STATUS" != "200" ]; then
  echo "$BASENAME: HTTP $STATUS" >&2
  echo "$BASENAME: Next: 共有リンクが削除・非公開になっていないかブラウザで確認してください" >&2
  exit 1
fi
if ! grep -q 'streamController.enqueue' "$TMP"; then
  SHARE_ID="${URL%/}"
  SHARE_ID="${SHARE_ID##*/}"
  API_URL="https://chatgpt.com/backend-api/share/$SHARE_ID"
  STATUS="$(curl -sSL --max-time 60 \
    -A 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36' \
    -o "$TMP" -w '%{http_code}' "$API_URL")" || {
    echo "$BASENAME: shared conversation API request failed" >&2
    exit 1
  }
  if [ "$STATUS" != "200" ] || ! python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); assert d.get("conversation_id") and isinstance(d.get("linear_conversation"),list)' "$TMP"; then
    echo "$BASENAME: conversation data unavailable from page and API" >&2
    echo "$BASENAME: Next: ブラウザでページを保存し、そのHTMLを chatgpt_share_convert.sh へ渡してください" >&2
    exit 1
  fi
  echo "$BASENAME: using shared conversation API JSON" >&2
fi
cat "$TMP"
echo "$BASENAME: fetched $(wc -c < "$TMP") bytes" >&2
echo "$BASENAME: Next: 出力を tools/chatgpt_share_convert.sh <output_dir> へパイプしてください" >&2
