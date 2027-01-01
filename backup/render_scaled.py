import subprocess, sys, os
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
FPS = 24
SCALE = 154.0/218.0
ZC = "iw/2-(iw/zoom/2)"; YC = "(ih-ih/zoom)/2"

def motion(kind, dur, p1, p2):
    F = int(round(dur * SCALE * FPS)); T = F - 1
    if kind == "zin":   z = f"min(1+{p1}*on,{p2})"; y = YC
    elif kind == "zout": z = f"max({p2}-{p1}*on,1.0)"; y = YC
    elif kind == "zinup": z = f"min(1+{p1}*on,{p2})"; y = f"(ih-ih/zoom)*(1-on/{T})"
    elif kind == "panlr": z = f"{p1}"; x = f"(iw-iw/zoom)*on/{T}"; y = YC
    elif kind == "panrl": z = f"{p1}"; x = f"(iw-iw/zoom)*(1-on/{T})"; y = YC
    x = x if kind in ("panlr","panrl") else ZC
    return F, z, x, y

SEGS = [
    ("s01","zin",14.0,0.0006,1.10),
    ("s03","panlr",5.25,1.12,None),
    ("s04","zin",5.25,0.0010,1.14),
    ("s01","panrl",5.25,1.12,None),
    ("s01","zout",5.25,0.0011,1.16),
    ("s02","zinup",12.0,0.0006,1.10),
    ("s05","zout",5.25,0.0010,1.14),
    ("s03","zin",5.25,0.0012,1.18),
    ("s06","panlr",5.25,1.12,None),
    ("s06","zin",5.25,0.0011,1.16),
    ("s02","panrl",12.0,1.10,None),
    ("s07","panlr",5.25,1.14,None),
    ("s07","panrl",5.25,1.14,None),
    ("s08","zin",5.25,0.0012,1.18),
    ("s08","zout",5.25,0.0011,1.16),
    ("s02","zin",12.0,0.0005,1.08),
    ("s09","zin",5.25,0.0012,1.18),
    ("s09","panrl",5.25,1.12,None),
    ("s10","panlr",5.25,1.12,None),
    ("s10","zin",5.25,0.0010,1.14),
    ("s02","zout",12.0,0.0005,1.08),
    ("s03","panrl",5.25,1.12,None),
    ("s11","zin",5.25,0.0011,1.16),
    ("s04","panlr",5.25,1.12,None),
    ("s12","zin",5.25,0.0012,1.18),
    ("s02","zinup",12.0,0.0006,1.10),
    ("s12","zinup",20.0,0.0004,1.08),
    ("s01","zin",19.0,0.0004,1.07),
]
frames = [motion(k,d,p1,p2)[0] for (img,k,d,p1,p2) in SEGS]
tot = sum(frames)
frames[-1] += (3696 - tot)   # exact 154.00 s
print("frames:", frames, "total", sum(frames), flush=True)

a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
b = int(sys.argv[2]) if len(sys.argv) > 2 else len(SEGS)
for i in range(a, min(b, len(SEGS))):
    img, kind, d, p1, p2 = SEGS[i]
    out = f"/workspace/clips/seg{i:02d}.mp4"
    if os.path.exists(out):
        print(f"seg{i:02d} exists", flush=True); continue
    F, z, x, y = motion(kind, d, p1, p2)
    T = F - 1
    if kind == "panlr": x = f"(iw-iw/zoom)*on/{T}"
    elif kind == "panrl": x = f"(iw-iw/zoom)*(1-on/{T})"
    if kind == "zinup": y = f"(ih-ih/zoom)*(1-on/{T})"
    vf = (f"scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350,"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={F}:s=1920x1080:fps={FPS},"
          f"format=yuv420p,settb=AVTB")
    cmd = [FF,"-y","-loop","1","-i",f"/workspace/{img}.png","-vf",vf,
           "-frames:v",str(F),"-c:v","libx264","-preset","veryfast","-crf","12",
           "-pix_fmt","yuv420p",out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"seg{i:02d} exit {r.returncode}", flush=True)
    if r.returncode != 0: print(r.stderr[-500:]); break
