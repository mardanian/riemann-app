#!/usr/bin/env python3
"""v.py NAME [full] : view shots/NAME.png -> /tmp view png small (display crop by default)."""
import sys
from PIL import Image
import os
G=os.path.dirname(os.path.abspath(__file__))+"/../"
ims=[]
for n in sys.argv[1:]:
    if n=="full": continue
    im=Image.open(G+"shots/"+n+".png").convert("RGB")
    if "full" not in sys.argv: im=im.crop((0,130,1080,840))
    im=im.resize((540, round(im.height*540/1080)))
    ims.append(im)
w=540*min(2,len(ims)); rows=(len(ims)+1)//2; h=max(i.height for i in ims)
M=Image.new("RGB",(w,h*rows),"white")
for k,im in enumerate(ims): M.paste(im,((k%2)*540,(k//2)*h))
M.save(G+"view.png")
