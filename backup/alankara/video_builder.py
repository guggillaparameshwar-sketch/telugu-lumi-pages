# -*- coding: utf-8 -*-
import json, sys, os
sys.path.insert(0,'/workspace/alankara')
from telugu_render import Shaper, render_word, FONTS
from scenes import SCENES
from PIL import Image, ImageDraw
from mutagen.mp3 import MP3

W,H = 1080,1920
FPS = 24
BG   = (250,243,227)
INK  = (26,35,126)
HEAD = (146,36,44)
EXBG = (255,243,196)
EXBD = (224,160,32)
TEAL = (0,105,92)
ORNG = (230,81,0)
NODEF= (255,255,255)
TAIL = 4.0

def tokens(s): return s.split()

def norm(tok):
    for c in '.,:;()!?\'"\u200c।':
        tok=tok.replace(c,'')
    return tok.strip()

def get_shaper(px):
    return Shaper(FONTS+"NTR.ttf", px)

_sc={}
def shaper(px):
    if px not in _sc: _sc[px]=get_shaper(px)
    return _sc[px]

_sprite_cache={}
def sprite(word,px,color):
    key=(word,px,color)
    if key not in _sprite_cache:
        s,w,base=render_word(shaper(px),word,color)
        _sprite_cache[key]=(s,w,base)
    return _sprite_cache[key]

def measure(wtext,px):
    return sum(g[4] for g in shaper(px).shape(wtext))

def wrap_line(toks,px,x0,maxw):
    space=px*0.30
    rows=[];cur=[];cw=0
    for t in toks:
        gw=measure(t,px)
        add=gw if not cur else space+gw
        if cur and cw+add>maxw:
            rows.append(cur);cur=[(t,gw)];cw=gw
        else:
            cur.append((t,gw));cw+=add
    if cur: rows.append(cur)
    out=[];y=0
    for row in rows:
        x=x0
        for t,gw in row:
            out.append((t,x,y));x+=gw+space
        y+=int(px*1.75)
    return out,y

def base_bg():
    im=Image.new("RGB",(W,H),BG)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([30,30,W-30,H-30],radius=36,outline=(214,196,160),width=4)
    return im

def make_node(text,px,fill,fg,boxw,boxh,cap=None):
    pw=ph=30
    sw=Image.new("RGBA",(boxw+pw*2,boxh+ph*2+(110 if cap else 0)),(0,0,0,0))
    d=ImageDraw.Draw(sw)
    d.rounded_rectangle([pw,ph,pw+boxw,ph+boxh],radius=22,fill=fill+(255,),
                        outline=(fill if fill!=NODEF else fg)+(255,),width=5)
    sp,w,base=sprite(text,px,fg)
    sw.alpha_composite(sp,(pw+(boxw-w)//2, ph+(boxh-sp.height)//2))
    if cap:
        cs,cw2,cb=sprite(cap,36,fg)
        sw.alpha_composite(cs,(pw+(boxw-cw2)//2, ph+boxh+16))
    return sw

def build_all():
    durs=[]; 
    for i in range(len(SCENES)):
        durs.append(MP3(f"s{i:02d}.mp3").info.length)
    t0=0.0; scenes=[]
    for i,sc in enumerate(SCENES):
        D=durs[i]
        wt=json.load(open(f"s{i:02d}.words.json"))
        L=build_scene(i,sc,wt,D,t0)
        scenes.append(dict(L=L,t0=t0,t1=t0+D,D=D))
        t0+=D
    total=t0+TAIL
    return scenes,total

def word_times(wt,D,n_screen):
    """map screen word j -> time"""
    if len(wt)==n_screen:
        return [float(w["s"]) for w in wt]
    m=min(len(wt),n_screen)
    times=[float(w["s"]) for w in wt[:m]]
    if n_screen>m:
        last=times[-1] if times else 0.2
        span=max(D-0.6-last,0.4)
        for j in range(m,n_screen):
            times.append(last+span*(j-m+1)/(n_screen-m))
    return times

def build_scene(idx,sc,wt,D,abs0):
    ev=[]; nodes=[]; boxes=[]; banner=None; special=[]
    if sc["kind"]=="title":
        hs,_,_=sprite(sc["heading"],84,HEAD)
        ev.append(dict(t=abs0+0.1,e=0.9,sp=hs,x=(W-hs.width)//2,y=260))
        bs,_,_=sprite(sc["big"],190,INK)
        ev.append(dict(t=abs0+0.3,e=1.7,sp=bs,x=(W-bs.width)//2,y=540))
        ss,_,_=sprite("శబ్దాలంకారాలు & అర్థాలంకారాలు",56,HEAD)
        ev.append(dict(t=abs0+1.5,e=2.4,sp=ss,x=(W-ss.width)//2,y=1060))
        toks=tokens(" ".join(sc["body"]))
        placed,yy=wrap_line(toks,54,90,900)
        times=word_times(wt,D,len(placed))
        for j,(t,x,dy) in enumerate(placed):
            sp,w,base=sprite(t,54,INK)
            ev.append(dict(t=abs0+times[j],e=abs0+times[j]+min(max(float(wt[j]["d"])*0.7 if j<len(wt) else 0.2,0.12),0.30),
                           sp=sp,x=x,y=1120+dy-base-6,w=w))
    elif sc["kind"]=="text":
        hs,_,_=sprite(sc["heading"],78,HEAD)
        ev.append(dict(t=abs0+0.1,e=0.85,sp=hs,x=(W-hs.width)//2,y=175))
        px=60
        # first pass to measure height
        hpx=78; hh=int(hpx*1.3)+120
        tot=hh
        for style,text in sc["lines"]:
            pxs=64 if style=="sanskrit" else px
            toks=tokens(text)
            placed,_=wrap_line(toks,pxs,90,880)
            tot+=placed[-1][2]+int(pxs*1.55)
        yy=max(430,(H-tot)//2+40)
        groups=[]
        for style,text in sc["lines"]:
            pxs=64 if style=="sanskrit" else px
            toks=tokens(text)
            x0=90
            if style=="sanskrit":
                tot=sum(measure(t,62)+26 for t in toks)-26
                x0=max(60,(W-int(sum(measure(t,64)+26 for t in toks)-26))//2)
            placed,_=wrap_line(toks,pxs,x0,900)
            abs_placed=[(t,x,yy+dy) for (t,x,dy) in placed]
            groups.append((style,abs_placed,pxs))
            yy=yy+placed[-1][2]+int(pxs*1.55)
        flat=[]
        for style,placed,pxs in groups:
            for (t,x,yb) in placed:
                flat.append((style,t,x,yb))
        times=word_times(wt,D,len(flat))
        j0=0
        for style,placed,pxs in groups:
            if style=="example":
                sps=[sprite(t,pxs,INK) for t,_,_ in placed]
                x0=min(p[1] for p in placed)-42
                x1=max(p[1]+sps[k][1] for k,p in enumerate(placed))+46
                y0=min(p[2]-sps[0][2]-8 for p in placed)-12
                y1=max(p[2]-sps[0][2]-8+sps[0][0].height for p in placed)+18
                boxes.append(dict(t=abs0+times[j0],rect=(x0,y0,x1,y1)))
            j0+=len(placed)
        for j,(style,t,x,yb) in enumerate(flat):
            pxs=62 if style=="sanskrit" else px
            sp,w,base=sprite(t,pxs,HEAD if style=="sanskrit" else INK)
            wd=float(wt[j]["d"]) if j<len(wt) else 0.25
            ev.append(dict(t=abs0+times[j],e=abs0+times[j]+min(max(wd*0.7,0.12),0.30),
                           sp=sp,x=x,y=yb-base-6,w=w))
    else:
        hs,_,_=sprite(sc["heading"],66,HEAD)
        ev.append(dict(t=abs0+0.1,e=0.85,sp=hs,x=(W-hs.width)//2,y=160))
        toks=[norm(w["t"]) for w in wt]
        def t_of(word):
            for i,t in enumerate(toks):
                if t==word: return abs0+float(wt[i]["s"])
            return abs0+0.4
        if sc.get("mini"):
            nodes.append(dict(t=t_of("అలంకారాలు"),sp=make_node("అలంకారాలు",64,INK,NODEF,430,120),cx=W//2,cy=700,parent=None))
            nodes.append(dict(t=t_of("శబ్దాలంకారాలు"),sp=make_node("శబ్దాలంకారాలు",46,TEAL,NODEF,440,100,cap="ధ్వనిపై ఆధారపడినవి"),cx=280,cy=1230,parent=0))
            nodes.append(dict(t=t_of("అర్థాలంకారాలు"),sp=make_node("అర్థాలంకారాలు",46,ORNG,NODEF,440,100,cap="అర్థంపై ఆధారపడినవి"),cx=800,cy=1230,parent=0))
        else:
            nodes.append(dict(t=t_of("అలంకారాలు"),sp=make_node("అలంకారాలు",64,INK,NODEF,440,120),cx=W//2,cy=470,parent=None))
            nodes.append(dict(t=t_of("శబ్దాలంకారాలు"),sp=make_node("శబ్దాలంకారాలు",44,TEAL,NODEF,420,95),cx=280,cy=790,parent=0))
            nodes.append(dict(t=t_of("అర్థాలంకారాలు"),sp=make_node("అర్థాలంకారాలు",44,ORNG,NODEF,420,95),cx=800,cy=790,parent=0))
            y=1010
            for lv in ["అనుప్రాస","చేకానుప్రాస","యమకం"]:
                nodes.append(dict(t=t_of(lv),sp=make_node(lv,42,NODEF,TEAL,350,85),cx=205,cy=y,parent=1)); y+=160
            y=975
            for lv in ["ఉపమా","రూపక","ఉత్ప్రేక్ష","అర్థాంతరన్యాస","అతిశయోక్తి","శ్లేష"]:
                nodes.append(dict(t=t_of(lv),sp=make_node(lv,40,NODEF,ORNG,370,80),cx=845,cy=y,parent=2)); y+=138
            bs,_,_=sprite("ఈ చార్టు పరీక్షకు పనికొస్తుంది!",44,HEAD)
            banner=dict(t=t_of(norm("స్క్రీన్‌షాట్")) if norm("స్క్రీన్‌షాట్") in toks else abs0+D-3.0,
                        sp=bs,x=(W-bs.width)//2,y=1810-bs.height)
    return dict(ev=ev,nodes=nodes,boxes=boxes,banner=banner)

def render_preview():
    scenes,total=build_all()
    import math
    def frame_at(t):
        sc=[s for s in scenes if s["t0"]<=t<s["t1"]]
        sc=sc[-1] if sc else scenes[-1]
        img=base_bg()
        d=ImageDraw.Draw(img)
        L=sc["L"]
        for b in L["boxes"]:
            if t>=b["t"]:
                d.rounded_rectangle(b["rect"],radius=24,fill=EXBG,outline=EXBD,width=4)
        for e in L["ev"]:
            if t>=e["e"]:
                img.paste(e["sp"],(int(e["x"]),int(e["y"])),e["sp"])
            elif t>=e["t"]:
                p=(t-e["t"])/max(e["e"]-e["t"],0.01)
                cut=int(e["sp"].width*p)
                part=e["sp"].crop((0,0,cut,e["sp"].height))
                img.paste(part,(int(e["x"]),int(e["y"])),part)
                d.ellipse([int(e["x"]+cut-4),int(e["y"]+e["sp"].height*0.55-7),int(e["x"]+cut+10),int(e["y"]+e["sp"].height*0.55+7)],fill=(120,30,30))
        revealed=[nd for nd in L["nodes"] if t>=nd["t"]]
        for nd in revealed:
            par=L["nodes"][nd["parent"]] if nd["parent"] is not None else None
            if par is not None:
                p=min((t-nd["t"])/0.3,1.0)
                x0,y0=par["cx"],par["cy"]+par["sp"].height//2-40
                x1,y1=nd["cx"],nd["cy"]-nd["sp"].height//2+26
                d.line([x0,y0,x0+(x1-x0)*p,y0+(y1-y0)*p],fill=(140,125,95),width=5)
        for nd in revealed:
            s_=nd["sp"]
            if t<nd["t"]+0.45:
                p=min((t-nd["t"]-0.2)/0.25,1.0)
                if p>0:
                    sc2=0.85+0.15*p; nw,nh=int(s_.width*sc2),int(s_.height*sc2)
                    s2=s_.resize((nw,nh))
                    img.paste(s2,(int(nd["cx"]-nw//2),int(nd["cy"]-nh//2)),s2)
            else:
                img.paste(s_,(int(nd["cx"]-s_.width//2),int(nd["cy"]-s_.height//2)),s_)
        bnr=L["banner"]
        if bnr and t>=bnr["t"]:
            img.paste(bnr["sp"],(int(bnr["x"]),int(bnr["y"])),bnr["sp"])
        return img
    picks=[(0.9,"p_title"),(scenes[0]["t1"]-0.3,"p_title_end"),
           (scenes[1]["t1"]-0.3,"p_def"),(scenes[2]["t0"]+5.0,"p_mini"),
           (scenes[3]["t1"]-0.3,"p_anuprasa"),(scenes[8]["t1"]-0.3,"p_utpreksha"),
           (scenes[12]["t0"]+10.0,"p_mid_map"),(total-0.5,"p_final")]
    for t,name in picks:
        frame_at(t).save(f"{name}.png")
    print("durs",[round(s["D"],1) for s in scenes]); print("total",round(total,1))
    json.dump([[s["t0"],s["t1"]] for s in scenes],open("timeline.json","w"))
    print("preview saved")

if __name__=="__main__":
    render_preview()
