"""Turn a ChatGPT share page saved with the browser (signed out, "Web page,
complete") into source.md on stdout, in the ChatGPT Exporter form the article
tools read: "# title", "**Link:**", then "## Prompt:" / "## Response:".
Not run directly: chatgpt_saved_page_convert.sh checks the arguments.

The page embeds every message as JSON: a user message has "text", an
assistant message has "messageId" and "fallbackMarkdown" (Markdown as
written). The same assistant messages appear up to three times; the first
occurrence of each messageId is kept. An assistant message without Markdown
is a generated image and becomes "TODO: <saved image file>".

A figure can live only in the message's DIL program ("code" and "constants"),
not in its fallbackMarkdown. chatgpt_dil_svg.py reads such figures without
running the program and inserts them as ```svg blocks (2026-12-13, article 388).

As a second, independent reading, the <li data-message-role> elements of the
rendered HTML are counted per role. If the two readings disagree, nothing is
written and the exit code is 2.
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chatgpt_dil_svg import add_missing_svgs  # noqa: E402

BASENAME = "chatgpt_saved_page_convert.sh"
TOKEN_RE = re.compile(r'"(role|messageId|text|fallbackMarkdown|code)":("(?:[^"\\]|\\.)*")|"(constants)":(?=\{)')
DECODER = json.JSONDecoder()
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")


def log(msg):
    print("%s: %s" % (BASENAME, msg), file=sys.stderr)


def read_messages(page):
    """Messages from the embedded JSON, in page order, duplicates dropped."""
    raw, cur = [], None
    for m in TOKEN_RE.finditer(page):
        key = m.group(1) or m.group(3)
        try:
            if key == "constants":
                value = DECODER.raw_decode(page, m.end())[0]
            else:
                value = json.loads(m.group(2))
        except ValueError:
            continue
        if key == "role":
            cur = {"role": value} if value in ("user", "assistant") else None
            if cur is not None:
                raw.append(cur)
        elif cur is not None and key not in cur:
            cur[key] = value
    messages, seen = [], set()
    for msg in raw:
        if msg["role"] == "user":
            if msg.get("text", "").strip():
                messages.append({"role": "user", "body": msg["text"]})
            continue
        mid = msg.get("messageId")
        if not mid or mid in seen:
            continue  # the composer (no id) or a repeated message
        seen.add(mid)
        body = msg.get("fallbackMarkdown", "")
        if body and isinstance(msg.get("code"), str) and isinstance(msg.get("constants"), dict):
            body, warnings = add_missing_svgs(body, msg["code"], msg["constants"])
            for w in warnings:
                log("message %s: %s" % (mid[:8], w))
        messages.append({"role": "assistant", "body": body})
    # A user message whose text equals an earlier one is the repeated copy.
    out, user_seen = [], set()
    for msg in messages:
        if msg["role"] == "user":
            if msg["body"] in user_seen:
                continue
            user_seen.add(msg["body"])
        out.append(msg)
    return out


def main():
    saved_dir = sys.argv[1]
    htmls = sorted(f for f in os.listdir(saved_dir) if f.lower().endswith(".html"))
    if len(htmls) != 1:
        log("expected exactly 1 .html in %s, found %d" % (saved_dir, len(htmls)))
        sys.exit(1)
    with open(os.path.join(saved_dir, htmls[0]), encoding="utf-8") as fh:
        page = fh.read()

    messages = read_messages(page)
    rendered = re.findall(r'<li\b[^>]*\bdata-message-role="(user|assistant)"', page)
    counts = {r: sum(1 for m in messages if m["role"] == r) for r in ("user", "assistant")}
    rendered_counts = {r: rendered.count(r) for r in ("user", "assistant")}
    log("embedded JSON: %(user)d user, %(assistant)d assistant messages" % counts)
    log("rendered HTML: %(user)d user, %(assistant)d assistant messages" % rendered_counts)
    if not messages or counts != rendered_counts:
        log("the two readings disagree (or found nothing); nothing written")
        log("Next: the page format may have changed; compare the HTML with this tool before using it")
        sys.exit(2)

    images = sorted(f for f in os.listdir(saved_dir) if f.lower().endswith(IMAGE_EXT))
    title = re.search(r"<title>([^<]*)</title>", page)
    title = title.group(1).strip() if title else os.path.splitext(htmls[0])[0]
    link = re.search(r"https://chatgpt\.com/share/[0-9a-f-]{36}", page)

    lines = ["# " + title, ""]
    if link:
        lines += ["**Link:** [%s](%s)  " % (link.group(0), link.group(0)), ""]
    image_iter = iter(images)
    for msg in messages:
        lines.append("## Prompt:" if msg["role"] == "user" else "## Response:")
        body = msg["body"].strip()
        if not body:
            name = next(image_iter, None)
            body = "TODO: %s" % (name or "generated image (not saved)")
        lines += [body, ""]
    sys.stdout.write("\n".join(lines))
    log("wrote %d messages (%d generated image(s) as TODO lines)" % (len(messages), sum(1 for m in messages if not m["body"].strip())))
    log("Next: save it as the source file and run tools/chatgpt_session_import.sh <source_file> <article_number> <article_title>")


if __name__ == "__main__":
    main()
