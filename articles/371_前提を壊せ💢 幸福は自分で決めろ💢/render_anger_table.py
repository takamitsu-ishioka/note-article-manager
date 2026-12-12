#!/usr/bin/env python3
"""Render table 4 with vector anger symbols for missing emoji glyphs."""

from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import render_markdown_tables as tables  # noqa: E402


def anger(draw,x,y):
    color="#be1931"
    for points in (((x+13,y+12),(x+8,y+6),(x+2,y+7)),
                   ((x+17,y+12),(x+22,y+6),(x+28,y+7)),
                   ((x+13,y+16),(x+8,y+22),(x+2,y+21)),
                   ((x+17,y+16),(x+22,y+22),(x+28,y+21))):
        draw.line(points,fill=color,width=4,joint="curve")


def main():
    source=(HERE/"backup/source.md").read_text(encoding="utf-8").splitlines()
    blocks=tables.table_blocks(source)
    if len(blocks)!=4: raise ValueError(f"Expected 4 tables, got {len(blocks)}")
    rows=[[cell.replace("\U000e0100", "") for cell in row] for row in blocks[3][2]]
    f=ImageFont.truetype(tables.FONT_PATH,tables.FONT_SIZE)
    probe=ImageDraw.Draw(Image.new("RGB",(1,1)))
    def width(s):
        return sum(34 if c=="💢" else probe.textbbox((0,0),c,font=f)[2] for c in s)
    widths=[max(width(row[col]) for row in rows)+2*tables.CELL_PADDING_X for col in range(2)]
    height=f.getbbox("あ")[3]-f.getbbox("あ")[1]+2*tables.CELL_PADDING_Y
    im=Image.new("RGB",(sum(widths)+2*tables.BORDER,len(rows)*height+2*tables.BORDER),"white")
    d=ImageDraw.Draw(im)
    for ri,row in enumerate(rows):
        x=0;y=ri*height
        for ci,value in enumerate(row):
            d.rectangle((x,y,x+widths[ci],y+height),
                        fill="#f1f3f5" if ri==0 else "white",outline="#343a40",width=tables.BORDER)
            tx=x+tables.CELL_PADDING_X
            for c in value:
                if c=="💢":
                    anger(d,tx,y+14);tx+=34
                else:
                    d.text((tx,y+tables.CELL_PADDING_Y),c,font=f,fill="#111827")
                    tx+=probe.textbbox((0,0),c,font=f)[2]
            x+=widths[ci]
    im.save(HERE/"table4.png")


if __name__=="__main__":main()
