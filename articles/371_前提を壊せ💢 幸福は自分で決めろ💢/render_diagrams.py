#!/usr/bin/env python3
"""Render the two Mermaid and two SVG source diagrams as note images."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK, BORDER, MUTED = "#1f2937", "#cbd5e1", "#64748b"
RED, GREEN = "#dc6666", "#27966d"


def font(size=26, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def label(d, x, y, s, size=26, color=INK, bold=False):
    d.text((x,y),s,font=font(size,bold),fill=color,anchor="mm")


def canvas(width,height):
    im=Image.new("RGB",(width,height),"white")
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((2,2,width-3,height-3),radius=18,outline=BORDER,width=3)
    return im,d


def box(d,xy,text,fill="#f8fafc",edge=BORDER,size=25):
    d.rounded_rectangle(xy,radius=12,fill=fill,outline=edge,width=3)
    label(d,(xy[0]+xy[2])//2,(xy[1]+xy[3])//2,text,size)


def arrow(d,points,color=MUTED,width=4,dashed=False):
    if dashed:
        for a,b in zip(points[:-1],points[1:]):
            if a[0]==b[0]:
                for y in range(min(a[1],b[1]),max(a[1],b[1]),20):
                    d.line((a[0],y,a[0],min(y+10,max(a[1],b[1]))),fill=color,width=width)
            else:
                for x in range(min(a[0],b[0]),max(a[0],b[0]),20):
                    d.line((x,a[1],min(x+10,max(a[0],b[0])),a[1]),fill=color,width=width)
    else:
        d.line(points,fill=color,width=width,joint="curve")
    a,b=points[-2:]
    if b[0]==a[0]:
        sign=1 if b[1]>a[1] else -1
        d.line((b[0]-9,b[1]-sign*10,b[0],b[1],b[0]+9,b[1]-sign*10),fill=color,width=width)
    else:
        sign=1 if b[0]>a[0] else -1
        d.line((b[0]-sign*10,b[1]-9,b[0],b[1],b[0]-sign*10,b[1]+9),fill=color,width=width)


def diagram1():
    im,d=canvas(1000,710)
    rows=[("研究：知識を発見する",55),("開発：実現方法を発見する",260),
          ("製造：実現方法を適用する",465)]
    for text,y in rows: box(d,(200,y,800,y+90),text,size=29)
    arrow(d,[(500,145),(500,260)])
    arrow(d,[(500,350),(500,465)])
    arrow(d,[(200,510),(105,510),(105,100),(200,100)],GREEN,3,True)
    label(d,105,35,"新たな未知の発見",20,GREEN)
    arrow(d,[(800,510),(895,510),(895,305),(800,305)],GREEN,3,True)
    label(d,825,605,"未解決問題の発見",20,GREEN)
    im.save(HERE/"diagram1.png",optimize=True)


def diagram2():
    im,d=canvas(1100,710)
    for x,title,sub in ((40,"製造モード","前提を固定"),(560,"開発モード","前提も探索対象")):
        d.rounded_rectangle((x,30,x+500,670),radius=18,fill="#f8fafc",outline=BORDER,width=3)
        label(d,x+250,85,title,32,bold=True)
        label(d,x+250,130,sub,25,MUTED)
        root=(x+250,215)
        nodes=[root,(x+125,325),(x+375,325),
               (x+65,455),(x+185,455),(x+315,455),(x+435,455)]
        for a,b in ((0,1),(0,2),(1,3),(1,4),(2,5),(2,6)):
            d.line((nodes[a],nodes[b]),fill="#94a3b8",width=3)
        for nx,ny in nodes: d.ellipse((nx-8,ny-8,nx+8,ny+8),fill="#94a3b8")
    arrow(d,[(290,215),(165,325),(225,455),(225,510)],RED,6)
    d.line((205,505,245,545),fill=RED,width=7)
    d.line((245,505,205,545),fill=RED,width=7)
    label(d,290,610,"袋小路で苦闘する",25,RED)
    arrow(d,[(875,455),(815,325),(810,215),(935,325),(995,455)],GREEN,6)
    d.ellipse((985,445,1005,465),fill=GREEN)
    label(d,810,610,"前提まで戻って枝を変える",25,GREEN)
    im.save(HERE/"diagram2.png",optimize=True)


def diagram3():
    im,d=canvas(1200,1000)
    nodes=[
        ("苦しみを観測する",(350,35,850,105)),
        ("既存の前提の下で解を探索する",(280,155,920,225)),
        ("苦しみは減ったか？",(380,290,820,370)),
        ("現在の前提を暫定採用",(35,445,440,515)),
        ("長期化・悪化しているか？",(560,445,1130,515)),
        ("暗黙の前提を列挙する",(625,585,1080,655)),
        ("前提を一つ外してみる",(625,710,1080,780)),
        ("新たな探索空間で解を探す",(625,835,1080,905)),
    ]
    for text,xy in nodes: box(d,xy,text,size=27)
    arrow(d,[(600,105),(600,155)])
    arrow(d,[(600,225),(600,290)])
    arrow(d,[(380,330),(235,330),(235,445)],GREEN)
    label(d,225,300,"Yes",20,GREEN)
    arrow(d,[(820,330),(845,330),(845,445)],RED)
    label(d,930,370,"No",20,RED)
    arrow(d,[(845,515),(845,585)],RED)
    label(d,935,550,"Yes",20,RED)
    arrow(d,[(845,655),(845,710)])
    arrow(d,[(845,780),(845,835)])
    arrow(d,[(1080,870),(1180,870),(1180,330),(820,330)],GREEN,3)
    arrow(d,[(1130,480),(1145,480),(1145,190),(920,190)],MUTED,3)
    label(d,1060,245,"No：探索を続ける",19,MUTED)
    im.save(HERE/"diagram3.png",optimize=True)


def diagram4():
    im,d=canvas(1100,690)
    d.rounded_rectangle((30,180,400,545),radius=15,fill="#f8fafc",outline=BORDER,width=3)
    label(d,215,210,"袋小路",28,bold=True)
    d.line((115,270,280,270,280,400,115,400,115,270),fill=MUTED,width=6)
    d.ellipse((145,320,170,345),fill=INK)
    arrow(d,[(280,335),(450,335),(525,335)],GREEN,5,True)
    label(d,550,390,"発見した出口",24,GREEN)
    d.ellipse((516,326,534,344),fill=GREEN)
    endpoints=[(825,90),(935,190),(985,335),(935,480),(825,590)]
    for x,y in endpoints:
        d.line((525,335,x,y),fill="#90cbb7",width=3)
        d.ellipse((x-9,y-9,x+9,y+9),fill=GREEN)
    label(d,825,42,"出て初めて見える世界",27,bold=True)
    label(d,780,648,"出口の先で、選択肢が増える",23,MUTED)
    im.save(HERE/"diagram4.png",optimize=True)


if __name__=="__main__":
    diagram1();diagram2();diagram3();diagram4()
