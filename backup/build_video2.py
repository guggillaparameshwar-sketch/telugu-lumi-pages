import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
FPS = 24
FADE = 0.8
ZC = "iw/2-(iw/zoom/2)"; YC = "(ih-ih/zoom)/2"
def mk(dur, z, x=None, y=None):
    D = int(round(dur * FPS)); T = D - 1
    z = z.replace("@T@", str(T))
    if x: x = x.replace("@T@", str(T))
    if y: y = y.replace("@T@", str(T))
    return (img_dur := (dur, z, x or ZC, y or YC))

def zin(dur, r=0.0011, mx=1.16): return mk(dur, "min(1+%.4f*on,%.2f)" % (r, mx))
def zout(dur, r=0.0011, mx=1.16): return mk(dur, "max(%.2f-%.4f*on,1.0)" % (mx, r))
def zinup(dur, r=0.0011, mx=1.16): return mk(dur, "min(1+%.4f*on,%.2f)" % (r, mx), None, "(ih-ih/zoom)*(1-on/@T@)")
def panlr(dur, sp=1.12): return mk(dur, "%.2f" % sp, "(iw-iw/zoom)*on/@T@")
def panrl(dur, sp=1.12): return mk(dur, "%.2f" % sp, "(iw-iw/zoom)*(1-on/@T@)")

segs = [
    ("s01", zin(14.0, 0.0006, 1.10)),
    ("s03", panlr(5.25)),
    ("s04", zin(5.25, 0.0010, 1.14)),
    ("s01", panrl(5.25)),
    ("s01", zout(5.25)),
    ("s02", zinup(12.0, 0.0006, 1.10)),
    ("s05", zout(5.25, 0.0010, 1.14)),
    ("s03", zin(5.25, 0.0012, 1.18)),
    ("s06", panlr(5.25)),
    ("s06", zin(5.25)),
    ("s02", panrl(12.0, 1.10)),
    ("s07", panlr(5.25, 1.14)),
    ("s07", panrl(5.25, 1.14)),
    ("s08", zin(5.25, 0.0012, 1.18)),
    ("s08", zout(5.25)),
    ("s02", zin(12.0, 0.0005, 1.08)),
    ("s09", zin(5.25, 0.0012, 1.18)),
    ("s09", panrl(5.25)),
    ("s10", panlr(5.25)),
    ("s10", zin(5.25, 0.0010, 1.14)),
    ("s02", zout(12.0, 0.0005, 1.08)),
    ("s03", panrl(5.25)),
    ("s11", zin(5.25)),
    ("s04", panlr(5.25)),
    ("s12", zin(5.25, 0.0012, 1.18)),
    ("s02", zinup(12.0, 0.0006, 1.10)),
    ("s12", zinup(20.0, 0.0004, 1.08)),
    ("s01", zin(19.0, 0.0004, 1.07)),
]

inputs, chains, starts, t = [], [], [], 0.0
for i, (img, (_, z, x, y)) in enumerate(segs):
    dur, z_, x_, y_ = segs[i][1]
    d = int(round(dur * FPS))
    starts.append(t); t += dur
    inputs += ["-i", f"{img}.png"]
    chains.append(
        f"[{i}:v]scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350,"
        f"zoompan=z='{z_}':x='{x_}':y='{y_}':d={d}:s=1920x1080:fps={FPS},"
        f"format=yuv420p,settb=AVTB[v{i}]"
    )
total = t
print("total %.2fs, segments %d" % (total, len(segs)))

cur = "v0"; filt = ";".join(chains)
for k in range(1, len(segs)):
    off = round(starts[k] - FADE, 3)
    out = f"x{k}"
    filt += f";[{cur}][v{k}]xfade=transition=fade:duration={FADE}:offset={off}[{out}]"
    cur = out
filt += f";[{cur}]fade=t=out:st={total-3:.2f}:d=3,format=yuv420p[out]"

cmd = [FF, "-y"] + inputs + [
    "-filter_complex", filt, "-map", "[out]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
    "-maxrate", "730k", "-bufsize", "1460k",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
    "/workspace/vandanalu_sync_1080p.mp4",
]
r = subprocess.run(cmd, capture_output=True, text=True)
print("exit", r.returncode)
tail = [l for l in r.stderr.splitlines() if "bitrate=" in l or "Lsize" in l or "kb/s" in l]
print("\n".join(tail[-6:]))
if r.returncode != 0: print(r.stderr[-1200:])
