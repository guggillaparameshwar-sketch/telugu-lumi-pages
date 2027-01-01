import subprocess, json
from concurrent.futures import ThreadPoolExecutor
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
frames = dict(json.load(open("/workspace/segframes.json")))  # name -> frames
# rebuild full ordered list with actual frame counts
order = ["s01","s03","s04","s01","s01","s02","s05","s03","s06","s06","s02","s07","s07","s08","s08","s02","s09","s09","s10","s10","s02","s03","s11","s04","s12","s02","s12","s01"]
durs = [14.0]+[5.25]*4+[12.0]+[5.25]*4+[12.0]+[5.25]*4+[12.0]+[5.25]*4+[12.0]+[5.25]*4+[12.0]+[20.0,19.0]
segs = list(zip(range(28), order, durs))
def build(args):
    i, img, dur = args
    D = int(round(dur*24))
    fo = D/24 - 0.6
    if i == 27: fo = D/24 - 3.0; fd = 3.0
    else: fd = 0.6
    cmd = [FF, "-y", "-i", f"/workspace/clips/seg{i:02d}.mp4",
           "-vf", f"fade=t=in:st=0:d=0.6,fade=t=out:st={fo:.3f}:d={fd}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
           "-maxrate", "730k", "-bufsize", "1460k",
           "-pix_fmt", "yuv420p", "-an", f"/workspace/clips/f{i:02d}.mp4"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return (i, r.returncode, D/24)
with ThreadPoolExecutor(max_workers=4) as ex:
    for i, rc, d in ex.map(build, segs):
        print(f"f{i:02d} exit {rc} ({d:.2f}s)", flush=True)
# concat
with open("/workspace/clips/list.txt", "w") as f:
    for i in range(28):
        f.write(f"file 'f{i:02d}.mp4'\n")
r = subprocess.run([FF, "-y", "-f", "concat", "-safe", "0", "-i", "/workspace/clips/list.txt",
    "-c", "copy", "-movflags", "+faststart", "/workspace/vandanalu_sync_1080p.mp4"],
    capture_output=True, text=True)
print("concat exit", r.returncode)
