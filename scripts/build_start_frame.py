#!/usr/bin/env python3
"""Build the feed-crossover start frame: scene still + real bar screenshot.
usage: build_start_frame.py scene.png bar.png out.png [--y 880]
The scene is resized/center-cropped to 1080x1920; the bar is pasted at y,
full width, opaque. Prints the bar's bottom edge so you can check staging."""
import sys
from PIL import Image
argv=sys.argv[1:]
y=880
if '--y' in argv:
    i=argv.index('--y'); y=int(argv[i+1]); del argv[i:i+2]
scene,bar,out=argv
W,H=1080,1920
im=Image.open(scene).convert('RGB')
s=max(W/im.width,H/im.height)
im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
l=(im.width-W)//2; t=(im.height-H)//2
im=im.crop((l,t,l+W,t+H))
b=Image.open(bar).convert('RGB')
if b.width!=W: b=b.resize((W,round(b.height*W/b.width)),Image.LANCZOS)
im.paste(b,(0,y))
im.save(out)
print(f"start frame {W}x{H}, bar y={y}..{y+b.height}. Subject must be above {y}, landing below {y+b.height+90}.")
