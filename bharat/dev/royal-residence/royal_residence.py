"""Original compact early-medieval Sindhi royal residence, existing house footprint.
Uses the user's original 35° Singularity orthographic camera and east-light helper.
No copied artwork/models. Set SINGULARITY_CAMERA_HELPER to repo little-front-v7/art/render.py.
"""
import sys,math,random,os
from pathlib import Path
out=Path(os.environ.get('ROYAL_RESIDENCE_OUTPUT',Path(__file__).resolve().parent));out.mkdir(parents=True,exist_ok=True)
sys.argv=['royal_residence.py','temple',str(out),'32']
source=Path(os.environ.get('SINGULARITY_CAMERA_HELPER',Path(__file__).resolve().parents[3]/'little-front-v7/art/render.py')).read_text()
exec(source.split('def windows(')[0]);exec('def camera('+source.split('def camera(')[1].split('# ===')[0])
C.use_denoising=False;C.samples=32;L.angle=.09;S.render.threads_mode='FIXED';S.render.threads=4
# Warm sandstone, dark recessed passages, muted dyed fabric, timeworn timber.
stone=mat('ad906a',vary=.25,scale=1.8);warm=mat('bc9f77',vary=.20,scale=1.6)
pale=mat('d2b68b',vary=.18,scale=2.0);mid=mat('987b58',vary=.23,scale=1.8)
dark=mat('674d36',vary=.19,scale=1.6);plaster=mat('b09a78',vary=.21,scale=1.25)
wood=mat('785536',vary=.25,scale=1.6);blue=mat('546b76',vary=.19,scale=2.5)
blue2=mat('76878b',vary=.15,scale=2.5);cloth=mat('af9668',vary=.13,scale=1.4)
door=mat('37291e',vary=.11);brass=mat('b18a48',.49,.29,vary=.15)
g=Mesh();at(g,22,37,-32)
# Original compact house plinth; no outbuildings beyond the old courtyard base.
g.box(0,0,0,22,17,.54,mid);g.box(0,0,.54,21.5,16.5,.43,pale)
g.box(0,0,.97,19.4,14.6,.36,stone)
for n in range(3):g.box(0,-8.3+n*.48,n*.42,6.9,1.55,.43,warm)
# Lower hall: genuinely recessed entry and open porch.
cy=1.8;w=15.8;d=10.2;z=1.33
g.box(0,cy,z,w+1.1,d+1.0,.66,mid);g.box(0,cy,z+.66,w+1.4,d+1.2,.41,pale)
z+=1.07
g.box(0,cy+2.5,z,w,5.2,7.7,plaster)
for side in (-1,1):g.box(side*4.75,cy-2.5,z,6.3,5.2,7.7,plaster)
g.box(0,cy-4.8,z+.1,3.55,.65,5.6,door);g.box(0,cy-4.0,z+5.8,w,2.4,1.9,plaster)
# Sandstone door jambs, carved shallow bands and exterior niches.
for side in (-1,1):
 for zz in (z+.6,z+2.8,z+5.3,z+7.2):
  g.box(side*7.95,cy,zz,.16,d,.12,dark)
  g.box(0,cy+side*5.15,zz,w,.16,.12,dark)
 for yy in (-1.7,2.0,5.3):
  g.box(side*8.00,yy,z+1.4,.22,1.55,3.35,mid)
  g.box(side*8.12,yy,z+1.65,.16,1.13,2.65,dark)
  g.box(side*8.1,yy,z+4.68,.35,2.1,.34,pale)
 for x in (-4.8,4.8):
  g.box(x,cy-5.16,z+1.5,1.30,.23,3.4,dark)
  for iz in range(3):
   g.box(x,cy-5.28,z+1.8+iz*.92,1.09,.15,.12,wood)
 g.box(side*2.08,cy-5.26,z,.64,.65,5.97,pale)
g.box(0,cy-5.44,z+5.85,5.05,.86,.52,mid);g.box(0,cy-5.48,z+6.37,5.7,1.02,.37,pale)
g.box(0,cy,z+7.65,w+1.5,d+1.5,.56,mid);g.box(0,cy,z+8.21,w+1.9,d+1.8,.42,pale)
# Upper royal domestic rooms and a low terrace parapet, same base envelope.
zz=z+8.63
g.box(0,cy+.65,zz,13.6,9.2,5.8,stone)
for side in (-1,1):
 for yy in (cy-2.2,cy+1.1,cy+3.8):
  g.box(side*6.83,yy,zz+1.0,.23,1.65,2.7,dark)
  for j in range(2):g.box(side*6.96,yy+(j-.5)*.55,zz+1.12,.18,.19,2.45,wood)
  g.box(side*7.05,yy,zz+3.73,.37,2.07,.34,pale)
 for x in (-4.05,0,4.05):
  g.box(x,cy+.65+side*4.65,zz+.92,1.8,.27,2.9,dark)
  for j in (-1,0,1):g.box(x+j*.43,cy+.65+side*4.82,zz+1.05,.15,.2,2.65,wood)
  g.box(x,cy+.65+side*4.88,zz+3.83,2.45,.41,.30,pale)
 for h in (zz+.35,zz+4.37,zz+5.18):
  g.box(side*6.95,cy+.65,h,.28,9.3,.16,warm)
  g.box(0,cy+.65+side*4.72,h,13.8,.28,.16,warm)
g.box(0,cy+.65,zz+5.8,14.9,10.8,.63,mid);g.box(0,cy+.65,zz+6.43,15.5,11.3,.45,pale)
roofz=zz+6.88
g.box(0,cy+.65,roofz,14.5,10.4,.30,stone)
for side in (-1,1):
 g.box(side*7.1,cy+.65,roofz+.30,.68,10.4,1.45,warm)
 g.box(0,cy+.65+side*5.02,roofz+.30,14.8,.68,1.45,warm)
 g.box(side*7.1,cy+.65,roofz+1.75,.85,10.6,.18,pale)
 g.box(0,cy+.65+side*5.02,roofz+1.75,15.1,.85,.18,pale)
# Minor rooftop shade pavilion, early timber-and-flat-stone form, not a later dome.
cx=1.2;ry=3.1
for x in (-1.8,4.0):
 for y in (.5,5.0):g.box(x,y,roofz+.30,.55,.55,2.4,wood);g.box(x,y,roofz+2.65,.9,.9,.28,pale)
g.box(cx,ry,roofz+2.93,7.1,5.7,.45,mid)
g.box(cx,ry,roofz+3.38,6.7,5.3,.27,pale)
# Open entrance veranda with a striped, weathered royal-blue fabric awning.
for x in (-5.4,5.4):
 g.box(x,-6.6,1.33,1.55,1.55,.5,mid);g.box(x,-6.6,1.83,1.1,1.1,.4,pale)
 g.cyl(x,-6.6,2.23,.43,4.75,warm,r2=.35,n=12)
 g.box(x,-6.6,6.98,1.05,1.05,.4,pale)
g.box(0,-6.8,7.38,12.1,.67,.47,wood)
for j in range(10):
 x0=-6.1+j*1.22;x1=x0+1.22
 g.add([(x0,-4.05,8.3),(x1,-4.05,8.3),(x1,-7.9,7.8),(x0,-7.9,7.8)],[(0,1,2,3)],blue if j%3 else blue2)
 g.add([(x0,-7.9,7.8),(x1,-7.9,7.8),(x1,-7.95,7.37),(x0,-7.95,7.37)],[(0,1,2,3)],cloth if j%3==0 else blue)
g.box(0,-7.88,7.32,12.2,.14,.12,brass)
# Textured compact forecourt paving, small side planter at the original edge.
for side in (-1,1):
 for j in range(5):
  for k in range(2):
   g.box(side*(8.1+k*1.0),-5+j*2.3,1.34,.92,2.18,.035,warm if (j+k)%3 else stone)
g.make('original_royal_residence',.058)
catcher();camera(22,30,44,60,6,'royal-residence-raw.png',True)
