"""Original revised Devi temple: sandstone complex with sculpted courses and bronze crown. No external geometry/textures."""
import sys,math,random,os
from pathlib import Path
out=Path(os.environ.get('TEMPLE_OUTPUT_DIR',Path(__file__).resolve().parent))
out.mkdir(parents=True,exist_ok=True)
sys.argv=['temple.py','temple',str(out),'32']
source=Path(os.environ.get('SINGULARITY_CAMERA_HELPER',Path(__file__).resolve().parents[3]/'little-front-v7/art/render.py')).read_text()
exec(source.split('def windows(')[0])
exec('def camera('+source.split('def camera(')[1].split('# ===')[0])
C.use_denoising=False;C.samples=24;L.angle=.09
S.render.threads_mode='FIXED';S.render.threads=4
# Weathered warm sandstone; exposed lip, carved relief, recessed joints and bronze.
stone=mat('a88459',vary=.26,scale=1.3);warm=mat('c2a274',vary=.21,scale=1.5)
pale=mat('dbc194',vary=.18,scale=1.7);deep=mat('815b39',vary=.24,scale=1.5)
shadow=mat('593e29',vary=.19,scale=1.7);roof=mat('aa875d',vary=.24,scale=1.7)
plaster=mat('b4a080',vary=.25,scale=1.2);door=mat('33281c',vary=.12)
brass=mat('a66e1f',.30,.38,vary=.13);gold=mat('f4bb40',.25,.32,vary=.12);gilt=mat('cb8c2d',.23,.40,vary=.16);ochre=mat('ab7950',vary=.19,scale=1.5)
g=Mesh();at(g,22,37,-32)
# Wide, terraced sandstone platform and dark retaining joints.
g.box(0,0,0,38,34,.65,deep);g.box(0,0,.65,38,34,.48,warm)
g.box(0,0,1.13,36,32,1.05,stone);g.box(0,0,2.18,37,33,.42,pale)
g.box(0,0,2.6,35.5,31.5,.35,stone)
for i in range(5):g.box(0,-18.2+i*.73,i*.54,11.2,2.2,.55,warm)
# Articulated base courses, shallow bronze strips at the main stair only.
for sign in (-1,1):
 for z in (1.3,1.85):
  g.box(sign*18,0,z,.15,31,.11,deep)
  g.box(0,sign*16,z,35,.15,.11,deep)
 for y in range(-13,15,3):
  g.box(sign*18,y,1.25,.22,.18,.92,shadow)
 for x in range(-16,17,3):
  if abs(x)<6 and sign<0:continue
  g.box(x,sign*16,1.25,.18,.22,.92,shadow)
# Fine flagstones in the open forecourt, no modern pavement.
for side in (-1,1):
 for j in range(7):
  for k in range(3):
   x=side*(11.5+k*1.65);y=-14+j*3.45
   g.box(x,y,2.95,1.58,3.39,.055,stone if (j+k)%3 else warm)
# Square central shrine, broad sanctuary base.
cy=4;w=20;D=19
g.box(0,cy,2.95,w+1.6,D+1.6,.72,deep);g.box(0,cy,3.67,w+1.8,D+1.8,.56,pale)
g.box(0,cy,4.23,w,D,1.2,stone);g.box(0,cy,5.43,w,D,.48,warm)
g.box(0,cy+3,5.91,w-1,12.4,10.1,plaster)
for side in (-1,1):
 g.box(side*5.8,cy-5.2,5.91,7.4,8.3,10.1,plaster)
g.box(0,cy-8.8,5.91,4.2,.65,7.9,door);g.box(0,cy-7,13.5,w-1,5,2.51,plaster)
# Deeply shadowed carved vertical niches and projecting pilasters on the square sanctuary.
for sign in (-1,1):
 for u in (-7.2,-3.6,0,3.6,7.2):
  if u==0 and sign<0:continue
  g.box(u,cy+sign*9.25,7.3,2.15,.28,5.95,deep)
  for side in (-1,1):g.box(u+side*1.32,cy+sign*9.45,6.95,.42,.55,6.8,warm)
  g.box(u,cy+sign*9.48,13.18,3.05,.64,.54,pale,top=.85)
  g.box(sign*9.52,cy+u,7.3,.28,2.15,5.95,deep)
  for side in (-1,1):g.box(sign*9.7,cy+u+side*1.32,6.95,.55,.42,6.8,warm)
  g.box(sign*9.75,cy+u,13.18,.64,3.05,.54,pale,top=.85)
 for z in (6.3,9.0,12.0,14.5):
  g.box(0,cy+sign*9.47,z,18.6,.16,.12,shadow)
  g.box(sign*9.72,cy,z,.16,18.1,.12,shadow)
# Thick cornice with a row of sculpted brackets and an articulated stepped tower.
g.box(0,cy,15.9,21.8,21.8,1.05,deep)
g.box(0,cy,16.95,23,23,.76,pale)
# Relief courses kept behind the existing eaves, not a larger structure.
for sign in (-1,1):
 for u in range(-9,10,2):
  g.box(u,cy+sign*10.15,16.14,1.05,.68,.72,warm,top=.75)
  g.box(sign*10.15,cy+u,16.14,.68,1.05,.72,warm,top=.75)
  g.box(u,cy+sign*10.51,16.57,.42,.30,.28,deep)
  g.box(sign*10.51,cy+u,16.57,.30,.42,.28,deep)
 
tiers=[(21.4,3.9),(19.7,3.8),(17.8,3.7),(15.8,3.4),(13.8,3.1),(11.5,2.8),(9.0,2.5),(6.8,2.2)]
z=17.71
for i,(ww,h) in enumerate(tiers):
 g.box(0,cy,z,ww,ww,h-.67,roof,top=.92)
 g.box(0,cy,z+h-.67,ww*.98,ww*.98,.44,pale if i not in (1,4) else warm)
 g.box(0,cy,z+h-.23,ww*.90,ww*.90,.23,deep)
 # Warm darker frieze under bright carved ledges; stone, not painted stripes.
 g.box(0,cy,z+.16,ww*.986,ww*.986,.22,ochre)
 if i in (0,3,6):g.box(0,cy,z+.37,ww*.986,ww*.986,.27,deep)
 
 # Repeating blind niches imply hand-cut decorative architectural panels.
 for side in (-1,1):
  count=5 if i<4 else 3
  for j in range(count):
   u=(j-(count-1)/2)*ww*.78/(count-1);v=side*ww*.479
   nw=ww*.125;nh=min(1.7,h*.53)
   g.box(u,cy+v,z+.42,nw,.2,nh,shadow,top=.78)
   g.box(v,cy+u,z+.42,.2,nw,nh,shadow,top=.78)
   for flank in (-1,1):
    g.box(u+flank*nw*.59,cy+v,z+.31,.39,.30,nh+.25,warm,top=.83)
    g.box(v,cy+u+flank*nw*.59,z+.31,.30,.39,nh+.25,warm,top=.83)
   g.box(u,cy+v,z+.42+nh,nw+.5,.36,.27,pale,top=.82)
   g.box(v,cy+u,z+.42+nh,.36,nw+.5,.27,pale,top=.82)
  g.box(0,cy+side*ww*.48,z+h-.63,ww*.91,.17,.19,deep)
  g.box(side*ww*.48,cy,z+h-.63,.17,ww*.91,.19,deep)
 z+=h
# Rounded warm bronze crown with a fluted rim and finial, not a modern spire.
g.box(0,cy,z,6.2,6.2,.45,brass);g.cyl(0,cy,z+.45,3.18,.60,gilt,n=28)
g.cyl(0,cy,z+1.05,3.10,.32,gold,n=32);g.dome(0,cy,z+1.37,3.00,gold,h=.66,n=32,k=9)
# Fluted shaded bronze leaves around rim; no religious icon nor text reproduction.
for j in range(16):
 a=math.tau*j/16
 g.cyl(2.91*math.cos(a),cy+2.91*math.sin(a),z+.55,.13,.64,brass,n=8)
g.cyl(0,cy,z+3.35,.70,.75,gold,r2=.28,n=16)
# Attached pillared entrance hall / mandapa; open lanes between pillars.
hallY=-10.7
g.box(0,hallY,2.95,18.6,11.5,.59,pale);g.box(0,hallY,3.54,17.8,10.5,.59,stone)
for yy in (-14.9,-7.1):
 for x in (-7.1,-3.5,3.5,7.1):
  g.box(x,yy,4.13,1.62,1.62,.57,deep)
  g.box(x,yy,4.70,1.24,1.24,.46,pale)
  g.cyl(x,yy,5.16,.51,6.1,warm,n=10,r2=.42)
  for zz in (5.2,7.2,9.6,10.9):g.cyl(x,yy,zz,.63,.2,pale,n=10)
  g.box(x,yy,11.26,1.38,1.38,.48,stone)
  g.box(x,yy,11.74,1.77,1.77,.43,pale)
g.box(0,hallY,12.17,18.5,11.2,1.1,deep)
for x in range(-8,9,2):
 g.box(x,hallY-5.52,12.39,1.05,.28,.68,warm,top=.86)
 g.box(x,hallY-5.62,12.67,.36,.22,.23,pale)
g.box(0,hallY,13.27,19.4,12.0,.72,pale)
# Carved entrance beam: a narrow ochre stone relief, not an added silhouette.
g.box(0,hallY-5.68,12.90,18.40,.24,.29,ochre)
for x in range(-7,8,2):
 g.box(x,hallY-5.81,12.42,.55,.25,.33,pale,top=.63)
 
for j,ww in enumerate((17.8,15.5,12.8)):
 g.box(0,hallY,13.99+j*.85,ww,10.5-j*1.9,.65,roof,top=.94)
 g.box(0,hallY,14.64+j*.85,ww*.95,10.2-j*1.9,.20,warm)
# Tiny sandstone pavilion on each terrace flank, secondary to the principal tower.
for sign in (-1,1):
 x=sign*14.3;y=2.5
 g.box(x,y,2.95,6.9,7.2,.55,pale)
 g.box(x,y+.65,3.5,5.7,5.4,4.3,stone)
 g.box(x,y-2.3,3.8,2.05,.32,2.9,door)
 for a in (-1,1):g.box(x+a*1.42,y-2.45,3.6,.57,.52,3.7,warm)
 g.box(x,y,7.8,6.2,6.2,.56,pale)
 for i,k in enumerate((5.55,4.4,3.0)):
  g.box(x,y,8.36+i*.98,k,k,.98,roof,top=.85)
 g.cyl(x,y,11.3,.95,.34,brass,n=16);g.dome(x,y,11.64,.82,gold,h=.65,n=16,k=5)
# Paired small original stone pedestals and bronze bowls inside the stepped court.
for side in (-1,1):
 xx=side*8.5;yy=-15.3
 g.box(xx,yy,2.95,1.40,1.40,.42,deep)
 g.box(xx,yy,3.37,.89,.89,.90,warm)
 g.cyl(xx,yy,4.27,.69,.28,brass,n=16,r2=.84)
 g.cyl(xx,yy,4.55,.81,.12,gilt,n=16)
# Low rear/side parapet, entrance-facing court remains open.
for side in (-1,1):
 g.box(side*17.65,0,2.95,.74,30.7,1.22,stone)
 g.box(side*17.65,0,4.17,1.01,30.7,.33,pale)
 for yy in (-14.7,14.7):
  g.box(side*17.65,yy,2.95,1.48,1.48,1.87,stone)
  g.box(side*17.65,yy,4.82,1.70,1.7,.33,pale)
g.box(0,14.9,2.95,35.3,.75,1.2,stone);g.box(0,14.9,4.15,35.6,1.15,.36,pale)
g.make('original_devi_sindhi_complex',.064)
catcher();camera(22,30,64,100,6,'temple-raw.png',True)
