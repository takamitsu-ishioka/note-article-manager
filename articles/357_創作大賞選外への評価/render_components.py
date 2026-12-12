#!/usr/bin/env python3
"""Render the ten diagrams extracted from the shared conversation for note."""

from __future__ import annotations

import html
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STYLE = """
body { width: 684px; margin: 0; padding: 18px; box-sizing: border-box;
       background: white; color: #1f2937; font: 21px/1.5 'Noto Sans CJK JP', sans-serif; }
.frame { border: 2px solid #a8b4c3; border-radius: 15px; padding: 20px; }
.box { border: 2px solid #cbd5e1; border-radius: 11px; padding: 13px 17px;
       margin: 7px 0; text-align: center; background: white; }
.soft { background: #f1f5f9; }
.green { background: #edf7f2; border-color: #72a38b; }
.title { font-weight: 700; font-size: 23px; text-align: center; margin-bottom: 10px; }
.small { font-size: 16px; color: #64748b; }
.arrow { font-size: 28px; line-height: 1.1; color: #94a3b8; text-align: center; }
.cols { display: table; width: 100%; table-layout: fixed; border-spacing: 8px 0; }
.cell { display: table-cell; vertical-align: top; }
.rule { border-top: 2px solid #d5dde5; margin: 19px 0; }
.barbg { height: 27px; background: #e5e7eb; border-radius: 5px; }
.bar { height: 27px; background: #468478; border-radius: 5px; }
.bargray { background: #9ca3af; }
.barblue { background: #648eae; }
.barrow { margin: 12px 0 18px; }
.barlabel { margin-bottom: 4px; font-size: 18px; }
svg text { font-family: 'Noto Sans CJK JP', sans-serif; }
"""


def esc(value: str) -> str:
    return html.escape(value)


def box(title: str, subtitle: str = "", kind: str = "") -> str:
    body = f"<b>{esc(title)}</b>"
    if subtitle:
        body += f'<br><span class="small">{esc(subtitle)}</span>'
    return f'<div class="box {kind}">{body}</div>'


def arrow() -> str:
    return '<div class="arrow">↓</div>'


def frame(body: str) -> str:
    return f'<div class="frame">{body}</div>'


def cols(*cells: str) -> str:
    return '<div class="cols">' + ''.join(f'<div class="cell">{x}</div>' for x in cells) + '</div>'


def bar(label: str, value: float, maximum: float, suffix: str, kind: str = "") -> str:
    width = round(value / maximum * 100, 2)
    return (f'<div class="barrow"><div class="barlabel">{esc(label)}　<b>{value:g}{esc(suffix)}</b></div>'
            f'<div class="barbg"><div class="bar {kind}" style="width:{width}%"></div></div></div>')


def diagram_1() -> str:
    stages = [
        ('日常の観測：眼鏡店で待たされる', '12:51'),
        ('社会の同期プロトコルに疑義', '12:54'),
        ('2/7非同期休業方式の発案', '12:56'),
        ('教育・家庭生活への一般化', '13:18〜13:27'),
        ('DARPによる理論的統合', '13:30'),
        ('都市構造・物流・国民経済への波及', '13:38〜14:19'),
        ('そもそも人間はなぜ集まるのか？', '14:23'),
    ]
    return frame((arrow().join(box(a, b, 'soft' if i == 0 else '') for i, (a, b) in enumerate(stages)))
                 + '<p class="small" style="text-align:center">記事中のタイムスタンプに基づく思考の展開</p>')


def diagram_2() -> str:
    return frame(box('MIELOGOS', '賞の創設・統治を担う組織的枠組み。人間とAIの共生的著作活動を推進')
                 + arrow() + box('MIELOGOS Literary Prize', '文学賞事業。運営責任者・創設審査員：Navi Musaget')
                 + cols(box('FFRI-NM', '組織的支援。Foundation for Relational Inquiry', 'soft'),
                        box('AI審査機構', '独立・比較・批判的分析。最終決定責任は人間', 'soft')))


def diagram_3() -> str:
    old = box('大学・研究所・企業', '組織の内部で知的活動を行う人々', 'soft')
    new = cols(box('日本', '●　●'), box('米国', '●　●')) + box('思想や問題意識による結合', '所属や地理的近接性を必須としない', 'green')
    return frame('<div class="title">従来：組織が知的活動を生む</div>' + old + '<div class="rule"></div>'
                 + '<div class="title">今：知的活動が自らネットワークを形成する</div>' + new)


def diagram_4() -> str:
    return frame(box('過去の自分', '問題を観測し、考察し、思想を形成する') + arrow()
                 + box('GitHub：思想のSSoT', 'note原本　／　Zenn原本', 'soft') + arrow()
                 + '<div class="small" style="text-align:center">検索・解釈・現在の問題への適用</div>'
                 + box('Claude', '過去の思想を現在の設計上の選択肢に変換する') + arrow()
                 + box('現在の自分', '「2で」'))


def diagram_5() -> str:
    old = box('組織を作る', kind='soft') + arrow() + box('人材を集める') + arrow() + box('知的生産を行う')
    new = cols(*(box(f'個人{x}', '知的生産') for x in 'ABC')) + arrow() + box('成果を公開し、互いを発見する') + arrow() + box('組織が発生する', kind='soft')
    return frame('<div class="title">束ね相</div>' + old + '<div class="rule"></div><div class="title">解き相</div>' + new)


def diagram_6() -> str:
    steps = [('モデルの生成・改良', '人間＋AI'),
             ('独立した複数のシミュレーション', '計算機上で仮説の帰結を比較'),
             ('不一致・未知・計算不能領域の抽出', ''),
             ('物理的な実験・観測', '計算機だけでは取得できない情報を取得'),
             ('観測データの公開', 'モデルの生成・改良へフィードバック')]
    return frame(arrow().join(box(a, b, 'soft' if i == 3 else '') for i, (a, b) in enumerate(steps)))


def diagram_7() -> str:
    return frame('<div class="title">競合製品登場前後の年間売上高</div>'
                 + '<div class="small" style="text-align:center">バイアグラ単体・世界売上</div>'
                 + bar('2003年', 18, 22, '億ドル', 'barblue')
                 + bar('2012年', 20.51, 22, '億ドル', 'barblue'))


def diagram_8() -> str:
    return frame('<div class="title">人口100万人当たりの出品数</div>'
                 + bar('スイス（特許制度なし）', 110, 110, '件')
                 + bar('参加国平均（概数）', 55, 110, '件', 'bargray')
                 + bar('参加国中央値', 36, 110, '件', 'bargray')
                 + '<div class="rule"></div><div class="title">人口100万人当たりの受賞数</div>'
                 + bar('スイス', 47, 47, '件') + bar('参加国平均', 20, 47, '件', 'bargray')
                 + '<p class="small">出典：Petra Moser, Patents and Innovation in Economic History (2016)</p>')


def diagram_9() -> str:
    svg = '''<svg width="210" height="210" viewBox="0 0 120 120">
<circle cx="60" cy="60" r="48" stroke="#a1a1aa" stroke-width="13" fill="none"/>
<circle cx="60" cy="60" r="48" stroke="#468478" stroke-width="13" fill="none" stroke-dasharray="268.42 301.59" transform="rotate(-90 60 60)"/>
<text x="60" y="59" text-anchor="middle" font-size="25" font-weight="bold" fill="#1f2937">89%</text>
<text x="60" y="75" text-anchor="middle" font-size="11" fill="#1f2937">特許なし</text></svg>'''
    return frame(cols(svg, '<p>🟩 特許なし：89％</p><p>⬜ 特許あり：11％</p>')
                 + '<div class="small" style="text-align:center">1851年ロンドン万博・英国出品物</div>')


def diagram_10() -> str:
    sources = cols(box('思想家Aのリポジトリ'), box('思想家Bのリポジトリ'))
    sources += cols(box('自分の思想リポジトリ'), box('現在直面している問題'))
    return frame(sources + arrow() + box('AI', kind='soft') + arrow()
                 + box('関連思想の抽出') + arrow() + box('一致点・相違点の提示') + arrow()
                 + box('人間による意思決定') + arrow() + box('新たな思想の形成')
                 + '<div class="small" style="text-align:center">自分の思想リポジトリへ還流</div>')


def main() -> None:
    diagrams = [diagram_1, diagram_2, diagram_3, diagram_4, diagram_5,
                diagram_6, diagram_7, diagram_8, diagram_9, diagram_10]
    with tempfile.TemporaryDirectory(prefix='note357-') as tmp:
        page = Path(tmp) / 'diagram.html'
        for number, diagram in enumerate(diagrams, 1):
            content = '<!doctype html><html lang="ja"><meta charset="utf-8"><style>' + STYLE + '</style><body>' + diagram() + '</body></html>'
            page.write_text(content, encoding='utf-8')
            output = ROOT / f'component{number}.png'
            if output.exists():
                raise SystemExit(f'Existing image will not be overwritten: {output}')
            subprocess.run(['wkhtmltoimage', '--quiet', '--format', 'png', '--width', '720',
                            '--disable-smart-width', str(page), str(output)], check=True)
            print(output)


if __name__ == '__main__':
    main()
