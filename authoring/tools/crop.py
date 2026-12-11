#!/usr/bin/env python3
# crop.py in.png out.png x0 y0 x1 y1 [scale]
import sys
from PIL import Image
im = Image.open(sys.argv[1]); box = tuple(int(v) for v in sys.argv[3:7])
im = im.crop(box)
if len(sys.argv) > 7:
    s = float(sys.argv[7]); im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
im.save(sys.argv[2])
