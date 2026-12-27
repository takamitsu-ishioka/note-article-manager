#!/usr/bin/env python3
"""ChatGPT が書いた記事案の HTML(stdin) を、note 用の article.md の形(stdout) にする。chatgpt_draft_html_convert.sh から呼ぶ。"""
import html
import re
import sys
from html.parser import HTMLParser

IGNORED = {"article", "header", "footer", "section", "div", "span", "thead", "tbody"}


class DraftError(ValueError):
    pass


class Draft(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.quote, self.items, self.rows, self.row = [], [], [], [], []
        self.text, self.css, self.href, self.kind = "", "", "", "ul"
        self.inside = self.quoted = self.pre = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.inside = True
        if not self.inside or tag in IGNORED:
            return
        if tag in {"p", "h1", "h2", "h3", "li", "th", "td", "pre"}:
            self.text, self.css, self.pre = "", attrs.get("class") or "", tag == "pre"
        elif tag == "br":
            self.text += "\n"
        elif tag in {"strong", "b"}:
            self.text += "**"
        elif tag == "code":
            self.text += "" if self.pre else "`"
        elif tag == "a":
            self.href = attrs.get("href") or ""
            self.text += "["
        elif tag == "blockquote":
            self.quoted, self.quote = True, []
        elif tag == "table":
            self.rows = []
        elif tag == "tr":
            self.row = []
        elif tag in {"ul", "ol"}:
            self.kind, self.items = tag, []
        elif tag == "hr":
            self.out.append("---")
        else:                                              # 知らない部品を黙って落とさない(img や svg など)
            raise DraftError(f"unknown tag <{tag}> at line {self.getpos()[0]}")

    def handle_endtag(self, tag):
        if tag == "article":
            self.inside = False
        if not self.inside:
            return
        text = self.text if self.pre else re.sub(r"[ \t]+", " ", self.text).strip()
        if tag in {"strong", "b"}:
            self.text += "**"
        elif tag == "code":
            self.text += "" if self.pre else "`"
        elif tag == "a":
            start = self.text.rindex("[")
            label = self.text[start + 1:]
            self.text = self.text[:start] + (self.href if label == self.href else f"[{label}]({self.href})")
        elif tag == "p":
            if self.css in {"subtitle", "closing"}:
                text = f"**{text}**"
            if self.quoted:
                self.quote.append(("― " if self.css == "caption" else "") + text)
            else:
                self.out.append(text)
        elif tag in {"h1", "h2", "h3"}:
            self.out.append("#" * int(tag[1]) + " " + text)
        elif tag == "li":
            self.items.append((f"{len(self.items) + 1}. " if self.kind == "ol" else "- ") + text)
        elif tag in {"ul", "ol"}:
            self.out.append("\n".join(self.items))
        elif tag == "pre":
            self.out.append("```\n" + text.strip("\n") + "\n```")
            self.pre = False
        elif tag == "blockquote":
            self.quoted = False
            self.out.append("\n>\n".join("\n".join("> " + line for line in part.split("\n")) for part in self.quote))
        elif tag in {"th", "td"}:
            self.row.append(text)
        elif tag == "tr":
            self.rows.append(self.row)
        elif tag == "table":
            rows = [self.rows[0], ["---"] * len(self.rows[0])] + self.rows[1:]
            self.out.append("\n".join("| " + " | ".join(row) + " |" for row in rows))

    def handle_data(self, data):
        if self.inside:
            self.text += data


def letters(value):
    """Markdown の記号・空白・URL・番号付きの一覧の番号を除いた、文の文字だけ"""
    value = re.sub(r"^\d+\. ", "", value, flags=re.MULTILINE)
    return re.sub(r"https?://[^\s)<]+|[\s*`>#|\-―\[\]()]", "", value)


def convert(source):
    found = re.search(r"<article\b[^>]*>(.*?)</article>", source, re.DOTALL)
    if not found:
        raise DraftError("no <article>: this is not a finished draft (for a conversation, use chatgpt_saved_page_convert.sh)")
    draft = Draft()
    draft.feed(source)
    draft.close()
    if not draft.out or not draft.out[0].startswith("# "):
        raise DraftError("the draft does not begin with <h1>")
    result = "\n\n\n".join(draft.out) + "\n"               # 空行 2 つ = 段落の切れ目(export_note_import.py の決まり)
    plain = html.unescape(re.sub(r"<[^>]+>", "\n", re.sub(r"<!--.*?-->", "", found.group(1), flags=re.DOTALL)))
    if letters(plain) != letters(result):                  # 変換とは別のやり方で文字を取り出して比べる
        raise DraftError("some words were lost or added in the conversion; nothing was written")
    return result


if __name__ == "__main__":
    try:
        sys.stdout.write(convert(sys.stdin.read()))
    except DraftError as error:
        sys.exit(f"chatgpt_draft_html_convert: {error}")
