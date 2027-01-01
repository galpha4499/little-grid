"""Original early-medieval village shrine, rendered with existing Singularity light/camera. No external mesh or texture."""
import sys,math,random,os
from pathlib import Path
out=Path(os.environ.get('TEMPLE_OUTPUT_DIR',Path(__file__).resolve().parent));out.mkdir(parents=True,exist_ok=True)
sys.argv=['temple.py','temple',str(out),'48']
source=Path(os.environ.get('SINGULARITY_CAMERA_HELPER','/tmp/round-one-assets/w/lf.py')).read_text()
exec(source.split('def windows(')[0]);exec('def camera('+source.split('def camera(')[1].split('# ===')[0]);C.use_denoising=False;C.samples=48;L.angle=.09;S.render.threads_mode='FIXED';S.render.threads=4
# Own weathered material shades, adapted from the user's sandstone palette.
light=mat('aa9271',vary=.19,scale=1.3);mid=mat('9c7d58',vary=.21,scale=1.6);deep=mat('70583d',vary=.18,scale=1.4);pale=mat('c1a888',vary=.17,scale=1.55);roof=mat('a68a64',vary=.22,scale=1.6);wash=mat('af9879',vary=.28,scale=.8);door=mat('332a20',vary=.1);ochre=mat('9a6341',vary=.2);brass=mat('ad8240',.48,.46,vary=.17);brass2=mat('c5a05b',.43,.42,vary=.1);edge=mat('baa17d',vary=.19)
g=Mesh();at(g,22,37,-32)
# Low stepped stone plinth, softened sides, entrance stair to a small east-facing porch.
g.box(0,-1,0,28,27,.75,mid);g.box(0,-1,.75,27,26,.42,light);g.box(0,-1,1.17,22,22,.66,deep);g.box(0,-1,1,21,21,.7,mid);g.box(0,-1,1.7,19.2,19.2,.7,pale)
for i in range(4):g.box(0,-12.3+i*.75,i*.47,6.8,2.2,.5,mid)
# Square shrine, closed back/sides and a genuine recessed entry, not a painted doorway.
g.box(0,1,2.4,13.5,13.5,.75,mid);g.box(0,1,3.15,12.8,12.8,.65,pale)
g.box(0,3.5,3.8,12.4,7.3,10.2,wash)
for s in (-1,1):g.box(s*4.0,-3.3,3.8,4.4,6.3,10.2,wash)
g.box(0,-4.75,3.9,3.6,1.2,6.8,door);g.box(0,-4.9,10.6,12.4,3.4,3.4,wash)
# Sandstone jambs with a restrained cornice and paired pilasters.
for s in (-1,1):
 g.box(s*2.2,-6.0,3.8,.9,.8,7.0,mid);g.box(s*2.2,-6.2,3.8,.35,.5,7,pale)
 for u in (-1,1):g.box(s*5.75,u*5.5+1,3.8,1.05,1.0,10.1,light)
g.box(0,-6.2,10.55,5.8,1.0,.85,deep);g.box(0,-6.65,11.3,6.25,1.7,.75,pale)
# Carved shallow recessed side panels, horizontal masonry joints, weathered courses.
for s in (-1,1):
 g.box(s*6.32,1,6.15,.25,4,4.8,mid);g.box(s*6.47,1,6.15,.18,3.0,3.85,deep)
 for yy in (-1.3,3.1):g.box(s*6.45,yy,5.7,.35,.55,5.6,pale)
 for z in (5.3,8,12.4):g.box(s*6.23,1,z,.18,11.9,.12,mid)
# Shallow raised cornice and five modest, receding roof courses (incipient shikhara).
g.box(0,1,13.9,14.5,14.5,1.15,deep);g.box(0,1,15.05,15.2,15.2,.65,pale)
tiers=[(13.3,2.5),(11.8,2.4),(10.1,2.3),(8.5,2.1),(6.9,1.9),(5.2,1.75),(3.8,1.55)]
for i,(ww,h) in enumerate(tiers):
 z=15.7+sum(v for _,v in tiers[:i]);g.box(0,1,z,ww,ww,h-.5,roof,top=.88);g.box(0,1,z+h-.5,ww*.97,ww*.97,.36,edge);g.box(0,1,z+h-.14,ww*.85,ww*.85,.14,mid)
 for sign in (-1,1):
  # shallow raised ribs and warm carved accents along each cornice
  g.box(sign*ww*.43,1,z+.35,.41,ww*.71,.48,mid);g.box(0,1+sign*ww*.43,z+.35,ww*.71,.41,.48,mid)
  for q in (-.29,0,.29):g.box(q*ww,1+sign*ww*.43,z+.5,.55,.5,max(.2,h-1.25),light)
# Modest rounded warm-brass crown on the final square course, not a monumental later spire.
zz=15.7+sum(h for _,h in tiers);g.cyl(0,1,zz,1.9,.5,deep,n=20);g.cyl(0,1,zz+.5,1.65,.32,brass,n=20);g.dome(0,1,zz+.82,1.55,brass2,h=.9,n=20,k=5);g.cyl(0,1,zz+2.1,.35,.65,brass,r2=.18,n=12)
# Small pillared porch open at the front, low lintel roof, shaped bases and capitals.
for s in (-1,1):
 g.box(s*3.8,-9.0,2.4,2.1,2.1,.6,mid);g.box(s*3.8,-9.0,3,.95,.95,6.4,pale);g.box(s*3.8,-9.0,9.4,1.5,1.5,.7,mid)
g.box(0,-8.3,10.1,10.4,5.5,1.05,light);g.box(0,-8.3,11.15,11,6,.65,mid);g.box(0,-8.3,11.8,10.4,5.6,.55,pale)
# A modest open courtyard with stepped low enclosure, no gatehouse tower.
for sign in (-1,1):
 g.box(sign*12.9,-1,1.15,.85,24.4,2.05,mid);g.box(sign*12.9,-1,3.2,1.2,24.4,.37,pale);g.box(sign*8.4,-12.6,1.15,8.8,.85,2.05,mid);g.box(sign*8.4,-12.6,3.2,8.8,1.2,.37,pale)
 for yy in (-12.6,10.8):g.box(sign*12.9,yy,1.15,1.65,1.65,2.7,light);g.box(sign*12.9,yy,3.85,2,2,.35,pale)
 g.box(sign*3.7,-12.6,1.15,1.35,1.35,3.25,light);g.box(sign*3.7,-12.6,4.4,1.7,1.7,.4,pale)
g.box(0,10.8,1.15,25.8,.85,2.05,mid);g.box(0,10.8,3.2,25.8,1.2,.37,pale)
g.make('original_sindh_shrine',.07)
catcher();camera(22,30,44,60,6,'temple-raw.png',True)
