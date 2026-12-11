#!/usr/bin/env python3
"""Phase 2 images: entries in imgs2.txt as `name src [x0,y0,x1,y1] [width]` (display crop, 720 px by default),
videos as `video name src`. Writes WebP shots / MP4 + poster into ~/code/riemann-app/docs/assets."""
import os, shutil, subprocess, sys
from PIL import Image
G = os.path.dirname(os.path.abspath(__file__)) + "/.."
S = G + "/shots/"; A = G + "/anim/"
OUT = os.path.join(G, "..", "docs/assets/shots/"); V = os.path.join(G, "..", "docs/assets/video/")
only = set(sys.argv[1:])
n = 0
for line in open(G + "/tools/imgs2.txt"):
    p = line.split()
    if not p or p[0].startswith("#"): continue
    if p[0] == "video":
        name, src = p[1], p[2]
        if only and name not in only: continue
        shutil.copy(A + src + ".mp4", V + name + ".mp4")
        subprocess.run(["env", "-u", "LD_LIBRARY_PATH", "ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.2", "-i", A + src + ".mp4",
                        "-frames:v", "1", "-vf", "scale=720:-2", A + src + "-poster.png"], check=True)
        Image.open(A + src + "-poster.png").convert("RGB").save(V + name + "-poster.webp", "WEBP", quality=80, method=6)
        n += 1; continue
    name, src = p[0], p[1]
    if only and name not in only: continue
    box = (0, 130, 1080, 840); w = 720
    if len(p) > 2: box = tuple(int(v) for v in p[2].split(","))
    if len(p) > 3: w = int(p[3])
    im = Image.open(S + src + ".png").convert("RGB").crop(box)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT + name + ".webp", "WEBP", quality=80, method=6); n += 1
print(n, "items")
