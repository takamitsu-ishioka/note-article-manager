import sys
from statistics import median
from PIL import Image,ImageDraw,ImageFont
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); px=im.load(); d=ImageDraw.Draw(im)
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def ring(x0,y0,x1,y1):
    pts=[(x,y0) for x in range(x0,x1)]+[(x,y1) for x in range(x0,x1)]+[(x0,y) for y in range(y0,y1)]+[(x1,y) for y in range(y0,y1)]
    c=[px[x,y] for x,y in pts]; return tuple(int(median(v[i] for v in c)) for i in range(3))
def fit(lines,w,h,maxs,sp=1.15):
    s=maxs
    while s>8:
        f=ImageFont.truetype(B,s)
        ws=[d.textlength(l,font=f) for l in lines]
        if max(ws)<=w and s*sp*len(lines)<=h: return f,s
        s-=1
    return ImageFont.truetype(B,8),8
def put(box,text,color,maxs,fill=None,align='c',sp=1.15,stroke=0):
    x0,y0,x1,y1=box
    if fill is None: fill=ring(x0,y0,x1,y1)
    if fill: d.rectangle(box,fill=fill)
    lines=text.split('\n'); f,s=fit(lines,x1-x0-6,y1-y0-4,maxs,sp)
    th=s*sp*len(lines); y=y0+(y1-y0-th)/2
    for l in lines:
        w=d.textlength(l,font=f); x=x0+(x1-x0-w)/2 if align=='c' else x0+3
        d.text((x,y+s*sp/2),l,font=f,fill=color,anchor='lm',stroke_width=stroke,stroke_fill=(255,255,255)); y+=s*sp
DARK=(30,38,52); GRAY=(70,70,72); WHITE=(255,255,255); GREEN=(35,110,45)
put((396,3,1330,124),"",None,10)
put((396,3,1330,124),"Self-Replicating Ideas",DARK,100,fill=False,stroke=7)
put((350,136,1388,197),"A memetic virus that spawns environments where order emerges spontaneously",DARK,36)
put((78,252,596,300),"One-way infection (typical AI adoption)",WHITE,30)
put((46,430,204,566),"Existing\nideas\n(premises,\nways of\nworking)",DARK,26)
put((452,484,620,566),"Existing work,\njust faster",DARK,28)
put((203,594,605,715),"",None,10)
for y,t in ((612,"Reinforces old premises"),(652,"Speeds up wasteful work, too"),(692,"More control, rules, workload")):
    put((205,y-18,605,y+18),t,GRAY,28,fill=False,align='l')
put((946,246,1432,298),"Mutual infection (what JibunDev aims for)",WHITE,30)
put((852,334,1030,448),"Human\nworld model\n(views, premises,\ngoals)",DARK,22)
d.rectangle((1250,412,1266,448),fill=ring(1250,412,1266,448))
put((1264,334,1436,448),"AI\nworld model\n(knowledge,\nreasoning, search)",DARK,22)
put((916,530,1346,590),"New world models emerge",DARK,36)
for box,t in (((722,664,868,712),"Work vanishes"),((905,664,1050,712),"New roles"),((1086,664,1278,712),"Your own tools"),((1316,664,1462,712),"Order emerges")):
    put(box,t,DARK,19)
put((1508,308,1658,340),"Keywords",WHITE,26)
put((1518,354,1708,612),"",None,10)
for y,t in ((372,"Mutual infection"),(410,"World models"),(449,"Elimination (step 1)"),(488,"Emerge & evolve"),(526,"DARP"),(591,"Virus of ideas")):
    put((1520,y-16,1708,y+16),t,DARK,19,fill=False,align='l')
put((1520,538,1712,578),"(Distributed, Autonomous,\nRecursive, Parallel)",GRAY,17,fill=False,align='l',sp=1.05)
put((442,770,1302,884),"We don't multiply the ideas we already have.\nWe multiply environments where new order emerges.",DARK,40,sp=1.3)
im.save(out)
