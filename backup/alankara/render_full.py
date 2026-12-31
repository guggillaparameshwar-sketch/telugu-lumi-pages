# -*- coding: utf-8 -*-
import sys, subprocess, json
sys.path.insert(0,'/workspace/alankara')
import video_builder as V
from PIL import ImageDraw
import imageio_ffmpeg

scenes,total=V.build_all()
FF=imageio_ffmpeg.get_ffmpeg_exe()

# concat audio
with open("full.mp3","wb") as out:
    for i in range(len(scenes)):
        out.write(open(f"s{i:02d}.mp3","rb").read())

cmd=[FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-',
     '-i','full.mp3','-af','apad','-t',str(total),
     '-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','128k','-movflags','+faststart','alankaralu.mp4']
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)

BGIMG=V.base_bg()
nframes=int(total*V.FPS)
for f in range(nframes):
    t=f/V.FPS
    img=BGIMG.copy()
    d=ImageDraw.Draw(img)
    sc=[s for s in scenes if s["t0"]<=t<s["t1"]]
    sc=sc[-1] if sc else scenes[-1]
    L=sc["L"]
    for b in L["boxes"]:
        if t>=b["t"]: d.rounded_rectangle(b["rect"],radius=24,fill=V.EXBG,outline=V.EXBD,width=4)
    for e in L["ev"]:
        if t>=e["e"]:
            img.paste(e["sp"],(int(e["x"]),int(e["y"])),e["sp"])
        elif t>=e["t"]:
            p=(t-e["t"])/max(e["e"]-e["t"],0.01)
            cut=int(e["sp"].width*p)
            part=e["sp"].crop((0,0,cut,e["sp"].height))
            img.paste(part,(int(e["x"]),int(e["y"])),part)
            d.ellipse([int(e["x"]+cut-4),int(e["y"]+e["sp"].height*0.55-7),int(e["x"]+cut+10),int(e["y"]+e["sp"].height*0.55+7)],fill=(120,30,30))
    rev=[nd for nd in L["nodes"] if t>=nd["t"]]
    for nd in rev:
        par=L["nodes"][nd["parent"]] if nd["parent"] is not None else None
        if par is not None:
            p=min((t-nd["t"])/0.3,1.0)
            x0,y0=par["cx"],par["cy"]+par["sp"].height//2-40
            x1,y1=nd["cx"],nd["cy"]-nd["sp"].height//2+26
            d.line([x0,y0,x0+(x1-x0)*p,y0+(y1-y0)*p],fill=(140,125,95),width=5)
    for nd in rev:
        s_=nd["sp"]
        if t<nd["t"]+0.45:
            p=min((t-nd["t"]-0.2)/0.25,1.0)
            if p>0:
                sc2=0.85+0.15*p; nw,nh=int(s_.width*sc2),int(s_.height*sc2)
                s2=s_.resize((nw,nh))
                img.paste(s2,(int(nd["cx"]-nw//2),int(nd["cy"]-nh//2)),s2)
        else:
            img.paste(s_,(int(nd["cx"]-s_.width//2),int(nd["cy"]-s_.height//2)),s_)
    if L["banner"] and t>=L["banner"]["t"]:
        img.paste(L["banner"]["sp"],(int(L["banner"]["x"]),int(L["banner"]["y"])),L["banner"]["sp"])
    proc.stdin.write(img.convert("RGB").tobytes())
    if f%600==0: print("frame",f,"/",nframes,flush=True)
proc.stdin.close()
err=proc.stderr.read().decode(errors="replace")
rc=proc.wait()
print("rc",rc)
if rc!=0: print(err[-1500:])
