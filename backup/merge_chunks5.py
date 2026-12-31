import subprocess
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
for ci, (segs, offs) in enumerate(chunks):
    inputs = []
    for s in segs: inputs += ["-thread_queue_size", "256", "-i", f"/workspace/clips/{s}.mp4"]
    pre = [f"[{k}:v]settb=AVTB[c{k}]" for k in range(len(segs))]
    filt = [";".join(pre)]
    cur = "[c0]"
    for k, off in enumerate(offs):
        filt.append(f"{cur}[c{k+1}]xfade=transition=fade:duration={FADE}:offset={off}[x{k}]")
        cur = f"[x{k}]"
    cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(filt), "-map", cur,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-an",
        f"/workspace/clips/chunk{ci}.mp4"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"chunk{ci} exit {r.returncode}", flush=True)
    if r.returncode != 0: print(r.stderr[-300:]); break
