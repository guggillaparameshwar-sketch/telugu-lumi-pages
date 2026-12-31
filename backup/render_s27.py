import subprocess
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
T = 19*24 - 1
cmd = [FF, "-y", "-i", "s01.png", "-filter_complex",
       f"[0:v]scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350,"
       f"zoompan=z='min(1+0.0004*on,1.07)':x='iw/2-(iw/zoom/2)':y='(ih-ih/zoom)/2':d=456:s=1920x1080:fps=24,format=yuv420p",
       "-t", "19.0", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
       "-pix_fmt", "yuv420p", "-an", "/workspace/clips/seg27.mp4"]
r = subprocess.run(cmd, capture_output=True, text=True)
print("seg27 exit", r.returncode)
