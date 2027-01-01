import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
FADE = 0.8
starts = [0, 29.75, 57.5, 85.25, 113, 134, 161.75]
inputs = []
for ci in range(7): inputs += ["-thread_queue_size", "4096", "-i", f"/workspace/clips/chunk{ci}.mp4"]
filt = []; cur = "[0:v]"
for k in range(1, 7):
    out = f"[x{k}]"
    filt.append(f"{cur}[{k}:v]xfade=transition=fade:duration={FADE}:offset={starts[k]-FADE}{out}")
    cur = out
filt.append(f"{cur}fade=t=out:st=215:d=3,format=yuv420p[out]")
cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(filt), "-map", "[out]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
    "-maxrate", "730k", "-bufsize", "1460k",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
    "/workspace/vandanalu_sync_1080p.mp4"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("exit", r.returncode)
tail = [l for l in r.stderr.splitlines() if "Lsize" in l or "kb/s" in l or "drop=" in l]
print("\n".join(tail[-3:]))
if r.returncode != 0: print(r.stderr[-800:])
