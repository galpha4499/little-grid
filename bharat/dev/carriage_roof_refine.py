"""Source-geometry-guided material refinement of the existing authorized carriage atlas.

Modifies only visible opaque roof-board interiors from the original sprite.
No new geometry, animation, anchors, shadows, scale or third-party inputs.
The derived atlas remains CC BY-SA 3.0, same credit as CARRIAGE-CREDITS.md.
"""
import math
import argparse
from pathlib import Path
import json
import hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# Existing wagon.py roof coordinates and original packed orthographic camera.
SOURCE_SHA256="647dac42179af1cd603a2e26918bc904a301bf76b39a07c2d00516fb52b84e94"
META_SHA256="2046d81183543bb40e83d126f529d803a2b73cef3136a4bb14fba71e4a334633"
K=4.3
PX=2.0
EL=math.radians(35)
Y0=-.7-.35
Y1=5.6+.32
EAVE_X=2.08
EAVE_Z=5.18
RIDGE_Z=6.51

def point(x,y,z,bearing,fx,fy):
    a=math.pi-bearing*math.pi/8
    X=math.cos(a)*x-math.sin(a)*y
    Y=math.sin(a)*x+math.cos(a)*y
    return (fx+K*PX*X,fy+K*PX*(-math.sin(EL)*Y-math.cos(EL)*z))

def roof_polygons(bearing,fx,fy):
    # Pull in slightly from the original eaves/ends, retaining original
    # bright timber/brass edging and every original geometry edge.
    # This is a material treatment of the panels, not an added silhouette.
    y0=Y0+.09;y1=Y1-.09;xx=EAVE_X-.075
    ze=EAVE_Z+(RIDGE_Z-EAVE_Z)*(.075/EAVE_X)
    return [[point(x,y,z,bearing,fx,fy) for x,y,z in [(0,y0,RIDGE_Z),(s*xx,y0,ze),(s*xx,y1,ze),(0,y1,RIDGE_Z)]] for s in (-1,1)]

def panel_mask(w,h,bearing,fx,fy):
    # Subpixel antialiasing at the material boundary; no alpha change.
    factor=4
    m=Image.new('L',(int(w)*factor,int(h)*factor));d=ImageDraw.Draw(m)
    for poly in roof_polygons(bearing,fx,fy):
        d.polygon([(round(x*factor),round(y*factor)) for x,y in poly],fill=255)
    return np.asarray(m.resize((w,h),Image.Resampling.LANCZOS),dtype=np.float32)/255

def refine_rgba(src,meta):
    a=np.array(src,dtype=np.uint8);out=a.copy();total=0;counts=[]
    for j,cell in enumerate(meta['cells']):
        x,y,w,h,fx,fy=cell;x,y,w,h=map(int,(x,y,w,h))
        q=a[y:y+h,x:x+w];rgb=q[...,:3].astype(np.float32)
        r,g,b=rgb.transpose(2,0,1)
        mask=panel_mask(w,h,j%meta['bearings'],fx,fy)
        # Warm opaque surface gate. Excludes horse greys, cloth, original
        # ground shadow and low-alpha silhouette pixels.
        warm=(r>g+5)&(g>b+2)&(q[...,3]>=235)&(r>45)
        mask*=warm
        # Weathered red-brown lacquer, preserving the original lighting,
        # fine plank ribs, seams and dark material contrast. Deliberately
        # retain brightness on the source's sunlit warm upper boards.
        target=np.stack([np.minimum(255,r*1.015+2),g*.74+2,b*.82+1],axis=-1)
        v=np.rint(rgb+(target-rgb)*mask[...,None]*.88).clip(0,255).astype(np.uint8)
        out[y:y+h,x:x+w,:3]=v
        n=int(np.count_nonzero(np.any(v!=q[...,:3],axis=-1)));counts.append(n);total+=n
    return out,total,counts

def main():
    p=argparse.ArgumentParser()
    p.add_argument('input',type=Path);p.add_argument('meta',type=Path);p.add_argument('output',type=Path)
    args=p.parse_args()
    if hashlib.sha256(args.input.read_bytes()).hexdigest()!=SOURCE_SHA256 or hashlib.sha256(args.meta.read_bytes()).hexdigest()!=META_SHA256:
        raise SystemExit("Use the exact approved v51 carriage atlas and metadata; refusing to recolour an unknown or already-refined source.")
    src=Image.open(args.input).convert('RGBA');meta=json.loads(args.meta.read_text())
    out,n,counts=refine_rgba(src,meta)
    Image.fromarray(out,'RGBA').save(args.output,format='WEBP',lossless=True,method=6)
    print(f'{n} roof interior pixels refined across {len(counts)} frames; min/max per frame: {min(counts)}/{max(counts)}; {args.output.stat().st_size:,} bytes')
if __name__=='__main__':main()
