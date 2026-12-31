import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
r = subprocess.run([FF,"-y","-i","/workspace/clips/master.mp4","-c","copy","-f","segment",
    "-segment_time","60","-reset_timestamps","1","/workspace/clips/part%02d.mp4"],
    capture_output=True, text=True)
print("split exit", r.returncode)
import os
for i in range(4):
    if not os.path.exists(f"/workspace/clips/part{i:02d}.mp4"): break
    if os.path.exists(f"/workspace/clips/enc{i:02d}.mp4"): 
        print(f"enc{i} exists, skip"); continue
    cmd = [FF,"-y","-i",f"/workspace/clips/part{i:02d}.mp4"]
    if i == 3:
        cmd += ["-vf","fade=t=out:st=32:d=3"]
    cmd += ["-c:v","libx264","-preset","superfast","-crf","23","-maxrate","730k","-bufsize","1460k",
        "-pix_fmt","yuv420p","-an",f"/workspace/clips/enc{i:02d}.mp4"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"enc{i} exit {r.returncode}", flush=True)
    if r.returncode != 0:
        print(r.stderr[-400:]); break
