import subprocess, os
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
FADE = 0.8
chunks = [
    (["seg00","seg01","seg02","seg03"], [13.2, 18.45, 23.7]),
    (["seg04","seg05","seg06","seg07"], [4.45, 16.45, 21.7]),
    (["seg08","seg09","seg10","seg11"], [4.45, 9.7, 21.7]),
    (["seg12","seg13","seg14","seg15"], [4.45, 9.7, 21.7]),
    (["seg16","seg17","seg18","seg19"], [4.45, 9.7, 14.95]),
    (["seg20","seg21","seg22","seg23"], [11.2, 16.45, 21.7]),
    (["seg24","seg25","seg26","seg27"], [4.45, 16.45, 36.45]),
]
todo = [c for ci, c in enumerate(chunks) if not os.path.exists(f"/workspace/clips/chunk{ci}.mp4")]
print("todo chunks:", [chunks.index(c) for c in todo])
procs = []
for ci, (segs, offs) in chunks:
    if (segs, offs) not in todo: continue
    inputs = []
    for s in segs: inputs += ["-i", f"/workspace/clips/{s}.mp4"]
    filt = []; cur = "[0:v]"
    for k, off in enumerate(offs):
        out = f"[x{k}]"
        filt.append(f"{cur}[{k+1}:v]xfade=transition=fade:duration={FADE}:offset={off}{out}")
        cur = out
    cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(filt), "-map", cur,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-an",
        f"/workspace/clips/chunk{ci}.mp4"]
    procs.append((ci, subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)))
for ci, p in procs:
    err = p.communicate()[1].decode()
    print(f"chunk{ci} exit {p.returncode}", flush=True)
    if p.returncode != 0: print(err[-400:])
