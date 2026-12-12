#!/usr/bin/env python3
"""Render the nine archived GenUI diagrams for the note article."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK, MUTED, BORDER = "#1f2937", "#64748b", "#cbd5e1"
GREEN, AMBER, TEAL = "#16a34a", "#d97706", "#0d9488"


def font(size=26, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def canvas(height):
    im = Image.new("RGB", (1000, height), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, 997, height-3), radius=20, outline=BORDER, width=3)
    return im, d


def label(d, x, y, value, size=26, color=INK, bold=False):
    d.text((x, y), value, font=font(size, bold), fill=color, anchor="mm")


def box(d, coords, title, subtitle="", fill="#f8fafc", edge=BORDER, size=27):
    d.rounded_rectangle(coords, radius=12, fill=fill, outline=edge, width=3)
    x=(coords[0]+coords[2])//2
    y=(coords[1]+coords[3])//2
    label(d,x,y-16 if subtitle else y,title,size,bold=True)
    if subtitle: label(d,x,y+23,subtitle,21,MUTED)


def arrow(d, x1,y1,x2,y2,color=MUTED):
    d.line((x1,y1,x2,y2), fill=color, width=4)
    if x1==x2:
        d.line((x2-10,y2-11,x2,y2,x2+10,y2-11),fill=color,width=4)
    else:
        d.line((x2-11,y2-10,x2,y2,x2-11,y2+10),fill=color,width=4)


def save(im, number):
    im.save(HERE/f"component{number}.png", optimize=True)


def component1():
    im,d=canvas(1090)
    label(d,500,55,"政府版 Govbot",34,bold=True)
    label(d,500,95,"事前に回答を生成・蓄積する方式",23,MUTED)
    rows=[("行政制度・公式情報", "#f8fafc",BORDER),
          ("官僚がFAQを作成・更新", "#fff7ed",AMBER),
          ("FAQデータベース", "#fff7ed",AMBER),
          ("キーワード検索", "#f8fafc",BORDER),
          ("既存の回答を返す", "#f8fafc",BORDER)]
    for i,(s,fill,edge) in enumerate(rows):
        y=130+i*102
        box(d,(255,y,745,y+66),s,fill=fill,edge=edge)
        if i<4: arrow(d,500,y+66,500,y+100)
    box(d,(25,435,210,501),"住民の質問",size=22)
    arrow(d,210,468,255,468)
    label(d,830,280,"人件費",21,AMBER)
    label(d,835,385,"陳腐化リスク",21,AMBER)
    d.line((40,683,960,683),fill=BORDER,width=2)
    label(d,500,725,"安野版 mirai-gbot",34,bold=True)
    label(d,500,765,"質問を受けてから回答を生成する方式",23,MUTED)
    box(d,(40,810,310,880),"住民の質問")
    box(d,(690,810,960,880),"Web上の情報")
    box(d,(300,905,700,975),"AIによる検索・推論",fill="#ecfdf5",edge=GREEN)
    d.line((175,880,175,890,400,890,400,905),fill=MUTED,width=3)
    d.line((825,880,825,890,600,890,600,905),fill=MUTED,width=3)
    arrow(d,500,975,500,1005)
    box(d,(300,1005,700,1060),"その場で回答を生成",fill="#ecfdf5",edge=GREEN,size=24)
    save(im,1)


def component2():
    im,d=canvas(485)
    label(d,500,50,"Govbot 初期契約3件の内訳",31,bold=True)
    data=[("当初の設計・開発",9378),("2024年度の運用・保守",6105),
          ("2024年度の機能拡充",9993)]
    for i,(name,value) in enumerate(data):
        y=112+i*105
        label(d,280,y,name,25)
        label(d,840,y,f"約{value:,}万円",27,bold=True)
        d.rounded_rectangle((75,y+25,925,y+48),radius=7,fill="#e2e8f0")
        d.rounded_rectangle((75,y+25,75+int(850*value/10000),y+48),radius=7,fill=MUTED)
    label(d,500,445,"初期の契約3件。その後も機能拡充・運用保守契約が継続。",23,MUTED)
    save(im,2)


def component3():
    im,d=canvas(540)
    box(d,(310,35,690,105),"同一の住民の質問")
    d.line((500,105,500,140,250,140,250,170),fill=MUTED,width=3)
    d.line((500,140,750,140,750,170),fill=MUTED,width=3)
    box(d,(70,170,430,285),"実装A","政府版 Govbot")
    box(d,(570,170,930,285),"実装B","安野版 mirai-gbot")
    d.line((250,285,250,320,500,320,500,350),fill=MUTED,width=3)
    d.line((750,285,750,320,500,320),fill=MUTED,width=3)
    box(d,(210,350,790,430),"出力・費用・運用負荷の比較",fill="#e9f7f5",edge=TEAL)
    label(d,500,468,"Don't judge. Compare.",26,TEAL,True)
    label(d,500,506,"独立した処理モデルを同一入力で比較する。",23,MUTED)
    save(im,3)


def component4():
    im,d=canvas(1050)
    services=["戸籍","年金","健康保険","税務"]
    for offset,heading,central,fill,edge,footer,caption in [
        (0,"従来型の行政サービス","市民が制度を調べる","#fff7ed",AMBER,
         "市民が個別に手続きする","市民が行政のサブシステムを結合する"),
        (520,"ワンストップ型の行政サービス","行政サービス共通窓口","#ecfdf5",GREEN,
         "処理結果・必要な意思確認を市民に返す","責務分界を示す概念図")]:
        label(d,500,offset+45,heading,33,bold=True)
        box(d,(310,offset+85,690,offset+150),"父が亡くなった")
        arrow(d,500,offset+150,500,offset+175)
        box(d,(220,offset+175,780,offset+270),central,
            "← ここをチャットボットで支援" if offset==0 else "必要な処理の特定・連携",
            fill=fill,edge=edge)
        for i,s in enumerate(services):
            x=42+i*240
            box(d,(x,offset+325,x+195,offset+390),s,size=24)
            d.line((500,offset+270,500,offset+298,x+98,offset+298,x+98,offset+325),
                   fill=MUTED,width=2)
        label(d,500,offset+435,footer,25)
        label(d,500,offset+475,caption,22,AMBER if offset==0 else MUTED)
    save(im,4)


def component5():
    im,d=canvas(550)
    d.rounded_rectangle((155,45,845,360),radius=16,fill="#f8fafc",
                        outline=MUTED,width=3)
    label(d,500,80,"サービス提供者の責務",25,MUTED)
    box(d,(260,120,740,190),"サーバー")
    arrow(d,500,190,500,225)
    box(d,(260,225,740,295),"提供者が設計したUI",fill="#fff7ed",edge=AMBER)
    arrow(d,500,360,500,405)
    box(d,(330,405,670,475),"ユーザー")
    label(d,500,516,"ユーザーが提供者の想定した操作手順を学習する。",22,MUTED)
    save(im,5)


def component6():
    im,d=canvas(690)
    d.rounded_rectangle((35,25,965,265),radius=16,fill="#f8fafc",outline=MUTED,width=3)
    label(d,500,55,"サービス提供者の責務（AIを活用して内製）",26,MUTED)
    for i,s in enumerate(("機能A","機能B","機能C","機能D")):
        x=55+i*235
        box(d,(x,100,x+185,165),s,size=24)
        arrow(d,x+92,165,x+92,185)
        box(d,(x+35,185,x+150,235),"API",fill="#e9f7f5",edge=TEAL,size=22)
    d.rounded_rectangle((35,315,965,625),radius=16,fill="#f8fafc",outline=MUTED,width=3)
    label(d,500,350,"ユーザーの責務",26,MUTED)
    for i,s in enumerate(("自作UI","既存UI","AIに都度依頼")):
        x=90+i*305
        box(d,(x,385,x+220,455),s,fill="#e9f7f5",edge=TEAL,size=23)
        d.line((x+110,455,x+110,495,500,495,500,525),fill=MUTED,width=2)
    box(d,(350,525,650,590),"ユーザー")
    label(d,500,655,"目的に合わせて必要なサービスを選択・合成する。",22,MUTED)
    save(im,6)


def component7():
    im,d=canvas(940)
    data=[
        ("A. AIによる行政API利用を制限する",
         "本人確認、代理申請の資格制限、アクセス制限など。",
         "正当な権利の行使まで妨げるなら行政DXの目的と衝突する。"),
        ("B. 控除・特例・給付制度を縮減する",
         "制度を利用する国民が増えたことを受け、制度を改正する。",
         "既存の受益者や所管省庁との調整が必要。"),
        ("C. 基本税率を引き上げる",
         "財源不足を広く国民に負担してもらう。",
         "所得再分配や経済活動への影響が政治的争点になる。"),
        ("D. 税制と給付制度を根本から再設計する",
         "複雑な個別制度を減らし、税と給付を一体的に扱う。",
         "給付付き税額控除や負の所得税なども検討対象になる。"),
    ]
    for i,(title,first,second) in enumerate(data):
        top=30+i*225
        d.rounded_rectangle((32,top,968,top+200),radius=16,fill="#f8fafc",outline=BORDER,width=3)
        label(d,500,top+48,title,29,bold=True)
        label(d,500,top+110,first,23)
        label(d,500,top+150,second,22,MUTED)
    save(im,7)


def loop_diagram(number, names, caption):
    im,d=canvas(665)
    for i,s in enumerate(names):
        y=35+i*140
        box(d,(170,y,790,y+78),s,size=25)
        if i<3: arrow(d,480,y+78,480,y+125)
    d.line((790,535,895,535,895,74,806,74),fill=TEAL,width=4)
    d.line((816,62,803,74,816,86),fill=TEAL,width=4)
    label(d,500,625,caption,23,MUTED)
    save(im,number)


def component8():
    loop_diagram(8,["政府が法律を制定する","全国民のAIが最適経路を探索する",
                    "税収・給付金支出が変化する","政府が法律を改正する"],
                 "立法と分散型最適化のフィードバックループ")


def component9():
    loop_diagram(9,["観測","仮説・規則の生成（帰納）",
                    "行動の導出（演繹）","行動"],
                 "観測・思考・行動の循環")


if __name__ == "__main__":
    for i in range(1,10):
        globals()[f"component{i}"]()
