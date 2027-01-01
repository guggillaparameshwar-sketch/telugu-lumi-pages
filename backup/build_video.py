import subprocess, os
FF = "/workspace/.local/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
D = 144  # frames per scene (6s @ 24fps)
T = 143.0

# per-scene movement: (z_expr, x_expr, y_expr)
ZC = "iw/2-(iw/zoom/2)"
YC = "(ih-ih/zoom)/2"
moves = [
    ("min(1+0.0011*on,1.16)", ZC, YC),                                   # s01 zoom in
    ("min(1+0.0011*on,1.16)", ZC, "(ih-ih/zoom)*(1-on/%.0f)" % T),       # s02 zoom in + rise
    ("1.12", "(iw-iw/zoom)*on/%.0f" % T, YC),                            # s03 pan L->R
    ("min(1+0.0009*on,1.13)", ZC, YC),                                   # s04 slow zoom in
    ("max(1.16-0.0011*on,1.0)", ZC, YC),                                 # s05 zoom out
    ("1.12", "(iw-iw/zoom)*(1-on/%.0f)" % T, YC),                        # s06 pan R->L
    ("1.12", "(iw-iw/zoom)*on/%.0f" % T, YC),                            # s07 pan L->R
    ("min(1+0.0010*on,1.15)", ZC, YC),                                   # s08 zoom in
    ("max(1.14-0.0010*on,1.0)", ZC, YC),                                 # s09 zoom out
    ("1.12", "(iw-iw/zoom)*on/%.0f" % T, YC),                            # s10 pan L->R (farmer->soldier)
    ("min(1+0.0011*on,1.16)", ZC, YC),                                   # s11 zoom in
    ("min(1+0.0008*on,1.12)", ZC, "(ih-ih/zoom)*(1-on/%.0f)" % T),       # s12 rise finale
]

inputs, chains = [], []
for i, (z, x, y) in enumerate(moves):
    inputs += ["-i", f"s{i+1:02d}.png"]
    chains.append(
        f"[{i}:v]scale=4800:2700:force_original_aspect_ratio=increase,crop=4800:2700,"
        f"zoompan=z='{z}':x='{x}':y='{y}':d={D}:s=3840x2160:fps=24,"
        f"unsharp=5:5:0.4:5:5:0.0,format=yuv420p,settb=AVTB[v{i}]"
    )

# xfade chain: each scene 6s, 1s crossfade; offsets 5,10,15,...
cur = "v0"
filt = ";".join(chains)
for k in range(1, 12):
    out = f"x{k}"
    filt += f";[{cur}][v{k}]xfade=transition=fade:duration=1:offset={5*k}[{out}]"
    cur = out

cmd = [FF, "-y"] + inputs + [
    "-filter_complex", filt,
    "-map", f"[{cur}]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
    "-maxrate", "2400k", "-bufsize", "4800k",
    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
    "/workspace/vandanalu_16x9_uhd.mp4",
]
print(" ".join(cmd[:6]), "...")
r = subprocess.run(cmd, capture_output=True, text=True)
print("exit", r.returncode)
print(r.stderr[-2500:])
