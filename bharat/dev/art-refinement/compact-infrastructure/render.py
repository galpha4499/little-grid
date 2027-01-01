"""Original compact historical coal pit and expedition field-generator art."""
from pathlib import Path
import sys,math,random
P=Path('/tmp/compact-infrastructure');MODE=sys.argv[-1] if sys.argv[-1] in ('coal','power') else 'coal'
src=Path('/workspace/scratch/470693875136/bharat-work/little-front-v7/art/render.py').read_text();sys.argv=['compact','armour',str(P),'24']
exec(src.split('def windows(')[0]);exec('def camera('+src.split('def camera(')[1].split('# ===')[0])
C.max_bounces=2;C.diffuse_bounces=1;C.glossy_bounces=1;C.samples=24;C.adaptive_min_samples=8;C.use_denoising=False
L.angle=.145;L.energy=4.2;bg.inputs[1].default_value=.8;S.render.threads_mode='FIXED';S.render.threads=2
R=random.Random(711);g=Mesh()
soil=[mat(v,.97,vary=.25,scale=1.8) for v in ['827052','9c8665','a59172','705d45']]
stone=[mat(v,.91,vary=.25,scale=1.6) for v in ['746c5e','9c917c','88816e','a99b84','585347']]
coal=[mat(v,.91,.03,.29,1.85) for v in ['343638','454747','2d2d2a','505052','393c3b']]
wood=[mat(v,.91,vary=.23,scale=1.5) for v in ['6b4f32','80613e','a08359','59442f']]
olive=[mat(v,.75,.22,.15,1.5) for v in ['656b56','7b8068','545e4b','8b8f77']]
dark=mat('373d37',.80,.25,.15);steel=mat('747c73',.62,.4,.16);trim=mat('607d8e',.7,.12,.12)
canvas=mat('9e916e',.95,vary=.24,scale=1.6);label=mat('c9b66c',.73,vary=.11)
def rod(p,q,r,m,n=6,r2=None):
 M=g.M;v=Vector(q)-Vector(p);g.M=M@Matrix.Translation(Vector(p))@v.to_track_quat('Z','Y').to_matrix().to_4x4();g.cyl(0,0,0,r,v.length,m,r2,n);g.M=M
def rock(x,y,z,s,palette):
 n=R.choice([5,6,7]);a=R.random()*math.tau;P=[]
 for hh,rr in ((0,.78),(.33,1),(.66,.82),(.86,.38)):
  for j in range(n):
   u=a+j/n*math.tau;f=R.uniform(.85,1.16);P.append((x+math.cos(u)*rr*s*f,y+math.sin(u)*rr*s*f,z+hh*s))
 for i in range(3):
  for j in range(n):g.add([P[i*n+j],P[i*n+(j+1)%n],P[(i+1)*n+(j+1)%n],P[(i+1)*n+j]],[(0,1,2,3)],R.choice(palette))
 g.add(P[3*n:],[tuple(range(n))],R.choice(palette))
def sack(x,y,z=0):
 g.cyl(x,y,z,.84,1.6,canvas,.76,8);g.cyl(x,y,z+1.57,.72,.35,canvas,.38,8);g.cyl(x,y,z+1.81,.38,.18,wood[1],.28,6)
def coalpit():
 # Local shallow excavation with a dark exposed seam, stone ledges and hand-sorted coal.
 cx,cy=-5,0;n=13;angs=[j/n*math.tau for j in range(n)];shape=[R.uniform(.87,1.13) for _ in angs];P=[]
 for i,(rr,z) in enumerate([(15.5,.13),(13.1,2.55),(11,2.1),(8.8,.72),(6.1,.31)]):
  for j,a in enumerate(angs):P.append((cx+rr*math.cos(a)*shape[j],cy+rr*.76*math.sin(a)*shape[j],z+R.uniform(-.11,.17) if i else z))
 for i in range(4):
  for j in range(n):
   q=[P[i*n+j],P[i*n+(j+1)%n],P[(i+1)*n+(j+1)%n],P[(i+1)*n+j]]
   g.add(q,[(0,1,2,3)],R.choice(soil if i==0 else stone if i==1 else coal))
 g.add(P[-n:],[tuple(range(n))],coal[2])
 for i,a in enumerate(angs):
  if i%2:rock(cx+12.4*math.cos(a)*shape[i],cy+9.5*math.sin(a)*shape[i],1.65,R.uniform(1.2,2.1),stone)
 for a,b in [(-9,-11),(0,-11),(7,-8)]:
  for i in range(9):rock(a+R.uniform(-2.4,2.4),b+R.uniform(-2.0,2.0),.16,R.uniform(.67,1.52),coal)
 # Low hand-worked timber sorting shed; no tower or industrial apparatus.
 x,y=12,8
 for i,u in enumerate((-4.7,4.7)):
  for j,v in enumerate((-4,4)):
   z=5.5 if v<0 else 7.1;rod((x+u,y+v,.1),(x+u,y+v,z),.28,wood[(i+j)%4],7,.23)
 for j in range(7):
  a=x-5.8+j*1.64
  g.add([(a,y-5,5.4),(a+1.56,y-5,5.4),(a+1.56,y+5,7.5),(a,y+5,7.5)],[(0,1,2,3)],wood[1+j%3])
  rod((a,y-5,5.4),(a,y+5,7.5),.065,wood[2],5)
 g.box(x,y,.15,9.6,7,.22,soil[2])
 for i in range(3):sack(x-3+i*2.5,y+.9,.4)
 for i in range(4):rock(x-3+i*1.6,y-2,.4,.75,coal)
def generator():
 # Small expedition field unit: decorative closed housing only, no technical internals.
 # Footprint much smaller than the old station but the existing build lot and game anchor stay fixed.
 # Soft low skid and field platform show its portability; no tall exhaust stacks.
 for x in (-6.0,6.0):g.box(x,-1,.12,2,17,.75,dark,.85)
 g.box(0,-1,.87,18,14.7,.68,steel,.95)
 g.box(0,-1,1.55,16.2,13.1,6.7,olive[0],.97)
 g.box(0,-1,8.25,16.8,13.8,.45,olive[1],.96)
 g.box(0,-1,8.70,15.8,12.7,.33,olive[3],.95)
 # Recessed panel and louver texture read as a generic modern utility box, not a large plant.
 for y in (-8.05,5.95):
  g.box(-4,y,3.2,5.7,.24,3.4,olive[2])
  for i in range(5):g.box(-4,y-.04 if y<0 else y+.04,3.55+i*.58,4.7,.32,.20,dark)
  g.box(3,y,2.45,4.6,.24,5.1,olive[1])
  g.box(3,y-.08 if y<0 else y+.08,4.6,1.9,.28,.85,dark)
  g.box(3.1,y-.16 if y<0 else y+.16,4.84,1.25,.22,.17,label)
 # A subtle narrow blue expedition trim and short lifting point.
 for x in (-8.2,8.2):
  g.box(x,-1,6.8,.22,12.5,.35,trim)
  g.box(x,-2,2.7,.22,5.8,2.9,olive[2])
  for i in range(5):g.box(x,-2,2.88+i*.52,.28,4.9,.16,dark)
 for x in (-3.6,3.6):
  rod((x,-1.2,9.05),(x,-1.2,9.75),.14,steel,6)
  rod((x,-1.2,9.75),(x,.1,9.75),.14,steel,6)
  rod((x,.1,9.75),(x,.1,9.05),.14,steel,6)
 # Low storage: hand-carried sacks and wooden crates identify local supply.
 for j in range(3):
  x=12.1+j*1.72;y=1.8+R.uniform(-.45,.45);sack(x,y,.15)
 g.box(-12,4,.15,5.6,4.5,1.4,wood[0]);g.box(-12,4,1.55,5.8,4.8,.25,wood[2])
 g.box(-12,4,1.8,4.4,3.1,2.3,canvas,.9)
 for j in range(3):rock(11+R.uniform(-.6,.6),-4.5+j*1.15,.18,.7,coal)
(coalpit if MODE=='coal' else generator)()
g.M=Matrix.Identity(4);o=g.make('Original compact '+MODE,.035)
# Exact period art cell (94×82) and world anchor (47,41), native camera and existing right-hand sunlight.
o.matrix_world=Matrix.Translation((47,-41*SY,0))@Matrix.Rotation(math.radians(-12 if MODE=='coal' else -25),4,'Z')
catcher();camera(47,41,94,82,3,MODE+'-raw.png',True)
