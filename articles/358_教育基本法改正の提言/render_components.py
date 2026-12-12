#!/usr/bin/env python3
"""Render the five diagrams preserved in article 358's source conversation."""

from __future__ import annotations

import html
import subprocess
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
STYLE = """
body { width: 684px; box-sizing: border-box; margin: 0; padding: 18px;
       background: #fff; color: #1f2937;
       font: 21px/1.5 'Noto Sans CJK JP', sans-serif; }
.frame { border: 2px solid #a8b4c3; border-radius: 15px; padding: 20px; }
.box { border: 2px solid #cbd5e1; border-radius: 11px; padding: 13px 15px;
       margin: 7px 0; text-align: center; background: #fff; }
.soft { background: #f1f5f9; }
.blue { background: #eef5fb; border-color: #648eb6; }
.green { background: #eef7f3; border-color: #599c87; }
.title { font-size: 23px; font-weight: bold; text-align: center; margin: 7px 0 13px; }
.small { color: #64748b; font-size: 17px; text-align: center; }
.arrow { color: #64748b; font-size: 29px; line-height: 1.1; text-align: center; }
.cols { display: table; width: 100%; table-layout: fixed; border-spacing: 8px 0; }
.cell { display: table-cell; vertical-align: top; }
.row { display: table; width: 100%; margin: 9px 0; }
.label { display: table-cell; width: 180px; vertical-align: middle; font-size: 17px; }
.track { display: table-cell; background: #edf0f3; height: 21px; border-radius: 6px; }
.bar { background: #648eb6; height: 21px; border-radius: 6px; }
.rule { border-top: 2px solid #d5dde5; margin: 18px 0; }
.mini { display: inline-block; box-sizing: border-box; width: 24%; margin: 5px 0.5%;
        border: 2px solid #b47a65; border-radius: 6px; background: #f8f0ed;
        color: #b47a65; text-align: center; font-size: 22px; }
"""


def box(value: str, kind: str = "") -> str:
    return f'<div class="box {kind}">{html.escape(value)}</div>'


def arrow() -> str:
    return '<div class="arrow">↓</div>'


def cols(*values: str) -> str:
    return '<div class="cols">' + ''.join(f'<div class="cell">{value}</div>' for value in values) + '</div>'


def frame(value: str) -> str:
    return f'<div class="frame">{value}</div>'


def component1() -> str:
    values = [("諾否の自由", .8), ("遂行の自由", .9), ("時間の自由", .3),
              ("代替の自由", .5), ("報酬の成果依存性", .7), ("取引先の多様性", .2)]
    bars = ''.join('<div class="row"><span class="label">' + html.escape(label)
                   + '</span><span class="track"><span class="bar" style="display:block;width:'
                   + str(int(value * 100)) + '%"></span></span></div>' for label, value in values)
    return frame('<div class="title">現実の取引関係</div>' + bars + arrow()
                 + box('総合判断（情報の圧縮）') + arrow()
                 + cols(box('雇用', 'blue'), box('非雇用', 'blue'))
                 + '<p class="small">概念図。数値は説明用の仮定。</p>')


def component2() -> str:
    stages = ['現実の問題を解決したい', '道具としてカテゴリを作る',
              'カテゴリの不備が観測される', '定義の精緻化・例外規定・補助カテゴリ',
              '専門家・審査機関・管理組織の成立', 'カテゴリの維持管理が目的になる']
    content = arrow().join(box(value, 'soft' if index in (0, 5) else '')
                           for index, value in enumerate(stages))
    return frame(content + '<p class="small">当初の問題が解決されたかどうかは、いつしか問われなくなる。</p>')


def component3() -> str:
    old = box('労働者', 'soft') + arrow() + cols(*[box(value) for value in ('時間規制', '報酬規制', '災害補償')])
    new = cols(*[box(cause, 'blue') + arrow() + box(effect)
                 for cause, effect in (('時間拘束', '時間規制'), ('報酬の不公正', '報酬規制'),
                                       ('業務上の危険', '災害補償'))])
    return frame('<div class="title">モノによる分類</div>' + old + '<div class="rule"></div>'
                 + '<div class="title">コトによる分類</div>' + new
                 + '<p class="small">中間カテゴリを解体し、観測される事象と制度目的を直接対応させる。</p>')


def component4() -> str:
    combinations = ''.join(f'<span class="mini">{index:04b}</span>' for index in range(16))
    left = '<div class="title">組み合わせを管理</div>' + combinations + '<p class="small">2ⁿ 通りを個別に定義</p>'
    right = '<div class="title">関係を独立に管理</div>'
    right += ''.join(box(f'関係 {letter}', 'green') for letter in 'ABCD')
    right += '<p class="small">n 個の関係を定義</p>'
    return frame(cols(left, right))


def component5() -> str:
    stages = ['労働者の福祉', '労働者を定義する', '適用範囲を定義する',
              '例外・補助カテゴリを作る', '分類体系が肥大化する']
    return frame(arrow().join(box(value, 'soft' if index == 0 else '')
                              for index, value in enumerate(stages)))


def main() -> None:
    with tempfile.TemporaryDirectory(prefix='note358-') as temp:
        page = Path(temp) / 'diagram.html'
        for number, diagram in enumerate((component1, component2, component3, component4, component5), 1):
            output = HERE / f'component{number}.png'
            if output.exists():
                raise SystemExit(f'Existing image will not be overwritten: {output}')
            page.write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><style>'
                            + STYLE + '</style><body>' + diagram() + '</body></html>', encoding='utf-8')
            subprocess.run(['wkhtmltoimage', '--quiet', '--format', 'png', '--width', '720',
                            '--disable-smart-width', str(page), str(output)], check=True)
            print(output)

        svg = (HERE / 'figure1.svg').read_text(encoding='utf-8')
        page.write_text('<!doctype html><html lang="ja"><meta charset="utf-8">'
                        '<body style="margin:0">' + svg + '</body></html>', encoding='utf-8')
        rendered = Path(temp) / 'figure1.png'
        subprocess.run(['wkhtmltoimage', '--quiet', '--format', 'png', '--width', '640',
                        '--height', '316', '--disable-smart-width', str(page), str(rendered)], check=True)
        (HERE / 'figure1.png').write_bytes(rendered.read_bytes())
        print(HERE / 'figure1.png')


if __name__ == '__main__':
    main()
