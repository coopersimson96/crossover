#!/usr/bin/env python3
"""Evaluate one crossover take. Prints numbers and PASS/FAIL per check.
usage: eval_take.py take.mp4 start_frame.png [--y 880] [--bar-h 317]
       [--target x0,y0,x1,y1]   # region that must MOVE (a mouth, a doughnut top)
Checks (all frame-by-frame, 1080x1920):
  contact    first frame where subject pixels touch the bar top row band
  presence   fraction of frames with subject pixels in the frame (>=0.90)
  width      stream width just above vs just below the bar, per frame; max
             ratio change (<=1.20) once the stream is through the bar
  bar        mean abs diff of the bar's text zone vs the start frame in
             frames where no subject is over it (<6)
  target     if --target given: mean abs frame-to-frame change inside it
             (>=4 means the target is animated, not a still)
Subject = pixels that differ from the start frame by >40 (max channel).
Limit: contact and bar are diff-based and assume a flat, low-texture
background. On a textured scene (rock, sandstone, canyon) frame-to-frame
shimmer/compression noise can trip the subject mask before the subject is
near the bar, giving a false early contact PASS; and the bar check's fixed
crop can false-positive FAIL on a thin or sparse subject that never reaches
that patch. stage_check.py documents the same limitation for staging
checks. There, measure by eye: step through the crossing frame by frame."""
import sys, subprocess, numpy as np
from PIL import Image
a=sys.argv[1:]; y=880; barh=317; target=None
def pop(flag,cast):
    global a
    if flag in a:
        i=a.index(flag); v=cast(a[i+1]); del a[i:i+2]; return v
y=pop('--y',int) or y; barh=pop('--bar-h',int) or barh
t=pop('--target',str); target=tuple(int(v) for v in t.split(',')) if t else None
vid,sf=a[0],a[1]
W,H=1080,1920
ref=np.asarray(Image.open(sf).convert('RGB').resize((W,H))).astype(np.int16)
cmd=['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-']
raw=subprocess.run(cmd,capture_output=True).stdout
n=len(raw)//(W*H*3); frames=np.frombuffer(raw,np.uint8).reshape(n,H,W,3)
contact=None; present=0; widths=[]; bardiffs=[]; tgt=[]; hits=0
top=y; bot=y+barh
prev=None
for i in range(n):
    f=frames[i].astype(np.int16); d=np.abs(f-ref).max(axis=2)
    sub=d>40
    if (d[:top]>70).sum()>400: present+=1
    strong=(d>70)
    hit=strong[top:top+6].sum()>40 and strong[top-40:top].sum()>150
    hits=hits+1 if hit else 0
    if contact is None and hits>=3: contact=i-2
    # width above/below
    ra=sub[top-12:top-2].any(axis=0); rb=sub[bot+2:bot+12].any(axis=0)
    wa=np.count_nonzero(ra); wb=np.count_nonzero(rb)
    if wa>4 and wb>4: widths.append((wa,wb))
    # bar text zone stability (left 60% of bar, subject-free columns)
    zone=slice(top+40,bot-40); cols=~sub[zone].any(axis=0)
    if cols.sum()>W*0.5:
        bardiffs.append(np.abs(frames[i][zone][:,cols].astype(np.int16)-ref[zone][:,cols]).mean())
    if target and prev is not None:
        x0,y0,x1,y1=target; tgt.append(np.abs(frames[i][y0:y1,x0:x1].astype(np.int16)-prev[y0:y1,x0:x1]).mean())
    prev=frames[i].astype(np.int16)
fps=24
print(f"frames {n}")
c=(contact/fps) if contact is not None else None
print(f"contact: {c if c is not None else 'never'}s  -> {'PASS' if c is not None and c<=2.0 else 'FAIL'}")
pr=present/n; print(f"presence: {pr:.2f} -> {'PASS' if pr>=0.90 else 'FAIL (subject missing/parked off-screen)'}")
if widths:
    ratios=[max(wa,wb)/max(1,min(wa,wb)) for wa,wb in widths]
    mr=float(np.median(ratios)); print(f"width above/below bar median ratio: {mr:.2f} (max {max(ratios):.2f}) -> {'PASS' if mr<=1.20 else 'FAIL (stream changes size at the bar)'}")
else: print("width: no frames with stream both above and below the bar -> n/a")
if bardiffs: b=float(np.mean(bardiffs)); print(f"bar stability: {b:.1f} -> {'PASS' if b<6 else 'FAIL'}")
if target: m=float(np.mean(tgt)); print(f"target motion: {m:.1f} -> {'PASS' if m>=4 else 'FAIL (target is a still)'}")
