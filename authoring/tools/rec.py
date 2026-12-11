#!/usr/bin/env python3
"""rec.py NAME SECONDS CROP(y0:y1 in full-res px, or 'full'|'kb') TOKENS... -> anim/NAME.mp4 + NAME-poster.png
Tokens are k.py tokens; 'p:S' pauses S seconds between steps."""
import subprocess, sys, time, os
G = os.path.dirname(os.path.abspath(__file__)) + "/.."
A = G + "/a.sh"; K = G + "/tools/k.py"
name, secs, crop, toks = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
rec = subprocess.Popen([A, "shell", "screenrecord", "--time-limit", str(secs), "--bit-rate", "8000000", "/sdcard/rec.mp4"])
time.sleep(1.2)
t0 = time.time()
for t in toks:
    if t.startswith("p:"): time.sleep(float(t[2:])); continue
    subprocess.run([K, t], check=True)
rec.wait()
subprocess.run([A, "pull", "/sdcard/rec.mp4", G + "/anim/raw.mp4"], check=True, stdout=subprocess.DEVNULL)
subprocess.run([A, "shell", "rm", "/sdcard/rec.mp4"])
y0, y1 = (130, 840) if crop == "disp" else ((130, 2330) if crop == "full" else map(int, crop.split(":")))
h = y1 - y0
vf = f"crop=1080:{h}:0:{y0},scale=720:-2,fps=15"
out = G + f"/anim/{name}.mp4"
subprocess.run(["env", "-u", "LD_LIBRARY_PATH", "ffmpeg", "-y", "-loglevel", "error", "-ss", "0.9", "-i", G + "/anim/raw.mp4", "-vf", vf, "-an",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "28", "-preset", "slow", "-movflags", "+faststart", out], check=True)
subprocess.run(["env", "-u", "LD_LIBRARY_PATH", "ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.3", "-i", out, "-frames:v", "1", G + f"/anim/{name}-poster.png"], check=True)
print(out, os.path.getsize(out))
