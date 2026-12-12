#!/usr/bin/env python3
"""Prepare article 367 from its archived ChatGPT share conversation."""

from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main() -> None:
    article = HERE / "article.md"
    subprocess.run(
        [sys.executable, str(ROOT / "tools/prepare_note_article.py"),
         str(HERE / "backup/source.md"), str(article)], check=True,
    )
    body = article.read_text(encoding="utf-8")
    body = re.sub(r"\*\*([^*\n]+)\n([^*\n]+)\*\*",
                  r"<strong>\1\n\2</strong>", body)
    body, count = re.subn(r"\n```genui\n.*?\n```", "", body, flags=re.DOTALL)
    if count != 2:
        raise ValueError(f"Expected two genui blocks, got {count}")
    table_number = 0

    def replace_table(match: re.Match[str]) -> str:
        nonlocal table_number
        table_number += 1
        return f"TODO: table{table_number}.png\n"

    body = re.sub(r"(?m)^(?:\|.*\|\n)+", replace_table, body)
    if table_number != 2:
        raise ValueError(f"Expected two tables, got {table_number}")
    body, count = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", body, flags=re.DOTALL)
    if count != 1:
        raise ValueError(f"Expected one closing suggestion block, got {count}")
    # Keep the proposed instruction chapter intact, with uniform code indentation.
    start = body.index("<WritingBlock ")
    end = body.index("</WritingBlock>", start) + len("</WritingBlock>")
    excerpt = body[body.index(">", start) + 1:body.index("</WritingBlock>", start)]
    body = body[:start] + "```text\n" + excerpt.strip() + "\n```" + body[end:]
    body = body.replace("# 常識に従ったら、二分後に鍵を盗まれた（笑）\n",
                        "# 常識に従ったら、二分後に鍵を盗まれた（笑）\n\n"
                        "―― 対内的正しさと対外的正しさの相克\n", 1)
    djc_note = ("> DJC（収束性中心主義）：同じ目的への独立した試みを比較し、"
                "一致を暫定採用、差異を調査する設計検証哲学。"
                "ここでは、常識や自己評価を先に正解と決めず、結果を観測する姿勢につながる。")
    body = body.replace("これは収束性中心主義（DJC）にもつながる。",
                        "これは収束性中心主義（DJC）にもつながる。\n\n" + djc_note, 1)
    body = body.replace("ここでもDJCが使える。",
                        "ここでもDJCが使える。\n\n" + djc_note, 1)
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip()
    body += "\n\n\n#シン・対話篇 #生成AI #システム設計 #セキュリティ #試行錯誤\n"
    article.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
