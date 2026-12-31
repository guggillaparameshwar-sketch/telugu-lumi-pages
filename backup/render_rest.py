import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
FPS = 24
ZC = "iw/2-(iw/zoom/2)"; YC = "(ih-ih/zoom)/2"
def mk(dur, z, x=None, y=None):
    D = int(round(dur * FPS)); T = D - 1
    z = z.replace("@T@", str(T))
    if x: x = x.replace("@T@", str(T))
    if y: y = y.replace("@T@", str(T))
    return (dur, z, x or ZC, y or YC, D)
def zin(dur, r=0.0011, mx=1.16): return mk(dur, "min(1+%.4f*on,%.2f)" % (r, mx))
def zout(dur, r=0.0011, mx=1.16): return mk(dur, "max(%.2f-%.4f*on,1.0)" % (mx, r))
def panlr(dur, sp=1.12): return mk(dur, "%.2f" % sp, "(iw-iw/zoom)*on/@T@")
def panrl(dur, sp=1.12): return mk(dur, "%.2f" % sp, "(iw-iw/zoom)*(1-on/@T@)")
segs = [
    (6,  "s05", zout(5.25, 0.0010, 1.14)),
    (7,  "s03", zin(5.25, 0.0012, 1.18)),
    (8,  "s06", panlr(5.25)),
    (9,  "s06", zin(5.25)),
    (10, "s02", panrl(12.0, 1.10)),
    (11, "s07", panlr(5.25, 1.14)),
    (12, "s07", panrl(5.25, 1.14)),
    (13, "s08", zin(5.25, 0.0012, 1.18)),
    (14, "s08", zout(5.25)),
    (15, "s02", zin(12.0, 0.0005, 1.08)),
    (16, "s09", zin(5.25, 0.0012, 1.18)),
    (17, "s09", panrl(5.25)),
    (18, "s10", panlr(5.25)),
    (19, "s10", zin(5.25, 0.0010, 1.14)),
    (20, "s02", zout(12.0, 0.0005, 1.08)),
    (21, "s03", panrl(5.25)),
    (22, "s11", zin(5.25)),
    (23, "s04", panlr(5.25)),
    (24, "s12", zin(5.25, 0.0012, 1.18)),
]
for i, img, (_, z, x, y, D) in segs:
    out = f"/workspace/clips/seg{i:02d}.mp4"
    cmd = [FF, "-y", "-i", f"{img}.png",
           "-filter_complex",
           f"[0:v]scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350,"
           f"zoompan=z='{z}':x='{x}':y='{y}':d={D}:s=1920x1080:fps={FPS},format=yuv420p",
           "-t", f"{D/FPS:.4f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
           "-pix_fmt", "yuv420p", "-an", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"seg{i:02d} exit {r.returncode}", flush=True)
    if r.returncode != 0: print(r.stderr[-400:]); break
