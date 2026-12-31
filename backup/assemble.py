import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
with open("/workspace/clips/list.txt","w") as f:
    for i in range(28):
        f.write(f"file 'seg{i:02d}.mp4'\n")
r = subprocess.run([FF,"-y","-f","concat","-safe","0","-i","/workspace/clips/list.txt",
    "-c","copy","/workspace/clips/master.mp4"], capture_output=True, text=True)
print("concat exit", r.returncode)
p = subprocess.run([FF,"-i","/workspace/clips/master.mp4"], capture_output=True, text=True)
print([l for l in p.stderr.splitlines() if "Duration" in l])
