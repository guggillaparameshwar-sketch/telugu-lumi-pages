import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
r = subprocess.run([FF,"-y","-i","/workspace/clips/master.mp4","-vf","fade=t=out:st=215:d=3",
    "-c:v","libx264","-preset","veryfast","-crf","23","-maxrate","730k","-bufsize","1460k",
    "-pix_fmt","yuv420p","-movflags","+faststart","-an","/workspace/vandanalu_sync_1080p.mp4"],
    capture_output=True, text=True)
print("exit", r.returncode)
tail=[l for l in r.stderr.splitlines() if "Lsize" in l or "kb/s" in l]
print("\n".join(tail[-2:]))
if r.returncode!=0: print(r.stderr[-600:])
