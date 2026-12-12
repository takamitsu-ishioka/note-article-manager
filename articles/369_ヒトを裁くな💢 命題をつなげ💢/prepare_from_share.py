#!/usr/bin/env python3
"""Prepare article 369 from the archived ChatGPT share conversation."""

from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

LINKS = [
    ("以前の教育基本法改正の提言",
     '以前の<a href="https://note.com/kisaburo_y/n/nc1d418fba3c4" target="_blank">'
     "教育基本法改正の提言</a>"),
]

# (段落に含まれる一意の文字列, その段落の直後に置く解説)
ANNOTATIONS = [
    ("という命題が、ここでつながります。",
     "「事実とは、簡潔で説明力の高い物語である」は、筆者の設計ノウハウ集「空の呼吸」の壱ノ型。"
     "「カテゴリの本質はウソ」は同じく番外「段差」の命題で、カテゴリとは現実という連続体に"
     "ヒトが恣意的に引いた境界線である、という意味。"),
    ("物理モノリス・論理マイクロ！（笑）",
     "物理モノリス・論理マイクロ：筆者の設計思想の一つ。物理的には一つにまとめて置き、"
     "論理的には責務ごとに小さく分ける。ここでは、同じLLMを、意味を扱う役と論理を扱う役に"
     "分けて使うことを指す。"),
    ("ここに独立した関係判定器によるDJCを適用できそうです。",
     "DJC（収束性中心主義）：同じ目的への独立した試みを比較し、一致を暫定採用、差異だけを"
     "ヒトが調査する設計検証哲学。ここでは、命題間の関係を独立した複数の判定器で判定し、"
     "判定が食い違ったエッジだけを調べることを指す。"),
    ("そこから再生成可能な命題グラフは二次情報になります。",
     "一次情報・二次情報：筆者の用語。消したら再生成できない情報が一次情報、消しても"
     "再生成できる情報（計算量のキャッシュにすぎないもの）が二次情報。"),
    ("主観的幸福への経路探索。",
     "主観的幸福への経路探索：筆者がAIに与えている定義では、ヒトが「考える」とは主観的幸福への"
     "道を探索することであり、その道は命題遷移網上の経路である。"),
    ("共通化せざるを得なくなった命題を共通化せよ。</strong>",
     "筆者の設計原則「共通化『できる』ものを共通化するな。共通化『せざるを得ない』ものを"
     "共通化せよ」の応用。ここでは、命題を同一視してシンボルにまとめる作業を、探索に"
     "必要になるまで行わないことに当てはめている。"),
    ("しかも、ここでDJCが威力を発揮する。",
     "DJC（収束性中心主義）：同じ目的への独立した試みを比較し、一致を暫定採用、差異だけを"
     "ヒトが調査する設計検証哲学。ここでは、独立した複数のAIが作った命題グラフを比較し、"
     "食い違った部分だけをヒトが調べることを指す。"),
]

HASHTAGS = ("#シン・対話篇 #因果推論 #論理推論 #LLM #LLint #世界モデル #教育 "
            "#カテゴリ")


def expect(count: int, wanted: int, what: str) -> None:
    if count != wanted:
        raise ValueError(f"Expected {wanted} {what}, found {count}")


def main() -> None:
    article = HERE / "article.md"
    subprocess.run([sys.executable, str(ROOT / "tools/prepare_note_article.py"),
                    str(HERE / "backup/source.md"), str(article)], check=True)
    body = article.read_text(encoding="utf-8")
    body = re.sub(r"\*\*([^*\n]+)\n([^*\n]+)\*\*",
                  r"<strong>\1\n\2</strong>", body)
    body, n = re.subn(r"\n```genui\n.*?\n```", "", body, flags=re.DOTALL)
    expect(n, 4, "GenUI components")
    body, n = re.subn(r"\n<MemoryCite />\n", "\n", body)
    expect(n, 4, "MemoryCite tags")
    body, n = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", body, flags=re.DOTALL)
    expect(n, 1, "closing suggestion block")
    for old, new in LINKS:
        expect(body.count(old), 1, f"occurrence of {old!r}")
        body = body.replace(old, new, 1)
    for anchor, note in ANNOTATIONS:
        expect(body.count(anchor), 1, f"occurrence of {anchor!r}")
        start = body.index(anchor)
        end = body.find("\n\n", start)
        if end < 0:
            raise ValueError(f"No paragraph end after {anchor!r}")
        body = body[:end] + f"\n\n> {note}" + body[end:]
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip()
    body += f"\n\n\n{HASHTAGS}\n"
    article.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
