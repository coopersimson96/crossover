#!/usr/bin/env python3
"""Check a 1080x1920 scene still's staging against the bar line.
usage: stage_check.py scene.png [--y 880] [--bg auto]
Finds the subject as pixels that differ from the still's own background
(median colour of the outer 4% border) and reports the subject's lowest
row above the bar line and whether it is inside the 150px staging window.
Prints PASS or FAIL with the numbers. A subject that already extends past
the bar line in the still is a FAIL: restage, do not fix it in the prompt.
Limit: the detector assumes a plain background (wall, floor, sky). On a
textured scene (rock, canyon, crowd) it reports FAIL for the scenery; there,
measure by eye: open the still and read the subject's lowest pixel row."""
import sys
from PIL import Image, ImageFilter
argv=sys.argv[1:]; y=880
if '--y' in argv: i=argv.index('--y'); y=int(argv[i+1]); del argv[i:i+2]
im=Image.open(argv[0]).convert('RGB').resize((1080,1920))
px=im.load(); W,H=im.size
# background = median of border pixels
import statistics
border=[px[x,yy] for x in range(0,W,8) for yy in list(range(0,80,8))+list(range(H-80,H,8))]+[px[x,yy] for yy in range(0,H,8) for x in list(range(0,40,8))+list(range(W-40,W,8))]
bg=tuple(statistics.median(c[k] for c in border) for k in range(3))
def diff(p): return max(abs(p[k]-bg[k]) for k in range(3))
rows=[]
for yy in range(0,y):
    cnt=sum(1 for x in range(0,W,3) if diff(px[x,yy])>40)
    if cnt>=6: rows.append(yy)
low=max(rows) if rows else None
below=[yy for yy in range(y,y+60) if sum(1 for x in range(0,W,3) if diff(px[x,yy])>40)>=6]
print(f"background {bg}; subject lowest row above bar: {low}; bar line {y}")
if low is None: print("FAIL: no subject found above the bar line"); sys.exit(1)
if below and low>=y-2: print("FAIL: subject already crosses the bar line in the still; restage higher"); sys.exit(1)
if y-low>150: print(f"WARN: subject ends {y-low}px above the bar; contact will be late. Restage closer or accept a trim."); sys.exit(2)
print(f"PASS: subject ends {y-low}px above the bar (window 0-150)")
