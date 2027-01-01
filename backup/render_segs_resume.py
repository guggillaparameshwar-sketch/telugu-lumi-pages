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
def zinup(dur, r=0.0011, mx=1.16): return mk(dur, "min(1+%.4f*on,%.2f)" % (r, mx), None, "(ih-ih/zoom)*(1-on/@T@)")
def zin(dur, r=0.0011, mx=1.16): return mk(dur, "min(1+%.4f*on,%.2f)" % (r, mx))
segs = [
    (5,  "s02", zinup(12.0, 0.0006, 1.10)),
    (25, "s02", zinup(12.0, 0.0006, 1.10)),
    (26, "s12", zinup(20.0, 0.0004, 1.08)),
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
    print(f"seg{i:02d} exit {r.returncode}")
    if r.returncode != 0: print(r.stderr[-500:])
