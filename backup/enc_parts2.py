import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
M = "/workspace/clips/master2.mp4"; A = "/workspace/param_vandanalu.mp3"
starts = [0.0, 38.5, 77.0, 115.5]
for k, st in enumerate(starts):
    out = f"/workspace/clips/fp{k}.mp4"
    dur = 154.02 - st
    cmd = [FF,"-y","-ss",f"{st:.2f}","-t",f"{dur:.2f}","-i",M,
           "-ss",f"{st:.2f}","-t",f"{dur:.2f}","-i",A,
           "-map","0:v","-map","1:a"]
    if k == 3:
        cmd += ["-vf","fade=t=out:st=35.5:d=3"]
    cmd += ["-c:v","libx264","-preset","superfast","-crf","23","-maxrate","650k","-bufsize","1300k",
            "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","48000",out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"fp{k} exit {r.returncode}", flush=True)
    if r.returncode != 0: print(r.stderr[-500:]); break
