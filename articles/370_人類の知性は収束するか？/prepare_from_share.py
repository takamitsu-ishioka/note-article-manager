#!/usr/bin/env python3
"""Prepare article 370 from its archived ChatGPT share conversation."""

from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NEWS_URL = "https://news.tv-asahi.co.jp/news_politics/articles/900205974.html"


def main() -> None:
    article = HERE / "article.md"
    subprocess.run([sys.executable, str(ROOT / "tools/prepare_note_article.py"),
                    str(HERE / "backup/source.md"), str(article)], check=True)
    body = article.read_text(encoding="utf-8")
    # The first prompt pasted a whole news page including hundreds of lines of
    # navigation, advertising, unrelated headlines and a repeated cookie prompt.
    opening = (
        "## 私：\n\nこのニュースを解説してください。\n\n"
        f'<a href="{NEWS_URL}" target="_blank">'
        "5.4億円の行政相談システム　AI活用1時間で作成できたと問題提起"
        "（テレ朝NEWS、2026年12月5日）</a>\n\n"
        "政府の行政相談チャットボット『Govbot』に対し、安野貴博氏がAIを使って"
        "約1時間で代替案を作り、使い勝手と費用について問題を提起した。\n\n"
    )
    body, count = re.subn(r"## 私：\n.*?(?=## ChatGPT:)",
                          lambda _: opening, body, count=1, flags=re.DOTALL)
    if count != 1:
        raise ValueError("First prompt not found")
    body = re.sub(r"\*\*([^*\n]+)\n([^*\n]+)\*\*",
                  r"<strong>\1\n\2</strong>", body)
    body, components = re.subn(r"\n```genui\n.*?\n```", "", body, flags=re.DOTALL)
    if components != 9:
        raise ValueError(f"Expected nine GenUI components, found {components}")
    body, suggestions = re.subn(r"\n---\n\nIf you want, I can:.*\Z", "", body, flags=re.DOTALL)
    if suggestions != 1:
        raise ValueError(f"Expected one closing suggestion block, found {suggestions}")
    body = body.replace(
        "# 人類の知性は収束するか？\n",
        "# 人類の知性は収束するか？\n\n――5.4億円のチャットボットから文明脳ネットワークへ\n", 1)
    body = body.replace(
        "国家DXの基本方針転換に関する提言",
        '<a href="https://note.com/kisaburo_y/n/n97c2041965fe" target="_blank">'
        "国家DXの基本方針転換に関する提言</a>", 1)
    djc_note = ("> DJC（収束性中心主義）：同じ目的への独立した実装を比較し、"
                "一致を暫定採用、差異を調査する設計検証哲学。"
                "ここではGovbotの実装比較と、税制に対する独立した分析の比喩として使われている。")
    body = body.replace("## 6. DJC（収束性中心主義）の実践例",
                        "## 6. DJC（収束性中心主義）の実践例\n\n" + djc_note, 1)
    body = body.replace("まさかの<strong>国家規模のDJC（収束性中心主義）</strong>（笑）。",
                        "まさかの<strong>国家規模のDJC（収束性中心主義）</strong>（笑）。\n\n" + djc_note, 1)
    body = re.sub(r"\n{3,}", "\n\n", body).rstrip()
    body += "\n\n\n#シン・対話篇 #生成AI #行政DX #国家DX #Ghost\n"
    article.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
