#!/usr/bin/env python3
# mont.py out.png cols img... : tile images with labels
import sys
from PIL import Image, ImageDraw
out, cols, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f).convert("RGB") for f in files]
w = max(i.width for i in ims); h = max(i.height for i in ims) + 18
rows = (len(ims) + cols - 1) // cols
M = Image.new("RGB", (w*cols, h*rows), "white"); d = ImageDraw.Draw(M)
for k, (im, f) in enumerate(zip(ims, files)):
    x, y = (k % cols)*w, (k//cols)*h
    M.paste(im, (x, y+18)); d.text((x+4, y+3), f.split("/")[-1], fill="black")
M.save(out)
