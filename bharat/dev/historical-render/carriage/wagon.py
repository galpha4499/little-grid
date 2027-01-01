"""Original covered royal carriage; reuse CC BY-SA 3.0 source horses only and match existing atlas pipeline."""
from pathlib import Path
import os,sys
src=Path('/tmp/umayyad-round2/bake/bake4.py').read_text();exec(src.split('\nshape_legs()')[0]);C.samples=SMP;L.angle=.145;S.render.threads=int(os.getenv('WAGON_THREADS','4'))
# Read the additional pinned genuine walk animation from the detached preparation folder without changing the source art checkout.
oldload=dae.load
class LocalDae(dae.Dae):pass
if not os.path.exists(dae.ART+'animation/quadraped/horse_walk.dae'):
 def load_(f):
  if f!='animation/quadraped/horse_walk.dae':return oldload(f)
  prior=dae.ART;dae.ART='/tmp/royal-wagon/art/'
  try:return oldload(f)
  finally:dae.ART=prior
 dae.load=load_;load=load_
I=np.eye(4)
def at(x,y,z=0):
 M=np.eye(4);M[:3,3]=(x,y,z);return M
# Cosmetic material palette. Original geometry, no external carriage/cart model.
wood=mat('795439',.86,vary=.28,scale=2);dark=mat('443125',.88,vary=.3,scale=1.6);light=mat('a18456',.83,vary=.2,scale=2);roof=mat('8a6442',.87,vary=.27,scale=2);brass=mat('aa8b4e',.48,.40,vary=.15);iron=mat('514d43',.62,.2,vary=.16);blue=mat('364e63',.88,vary=.20);cloth=mat('5f4b3f',.9,vary=.2);inside=mat('2d271e',.9,vary=.1);leather=mat('524135',.9,vary=.18)
def bar(s,a,b,w,d=None):
 a=np.array(a,float);b=np.array(b,float);v=b-a;m=np.linalg.norm(v)
 if m<1e-8:return
 v/=m;helper=np.array((0,0,1.)) if abs(v[2])<.9 else np.array((0,1,0.));u=np.cross(v,helper);u/=np.linalg.norm(u);q=np.cross(v,u);d=w if d is None else d
 k=len(s.P)
 s.P.extend(tuple(p+di*u*w/2+dj*q*d/2) for p in (a,b) for di,dj in ((-1,-1),(1,-1),(-1,1),(1,1)))
 s.F.extend([[k+j for j in f] for f in ((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))])
def wheel(s,c,r,th,phase,segments=20):
 x,y,z=c;k=len(s.P)
 for xx in (x-th/2,x+th/2):
  for rad in (r-.14,r):
   for i in range(segments):
    a=i*2*np.pi/segments;s.P.append((xx,y+rad*np.cos(a),z+rad*np.sin(a)))
 n=segments
 for i in range(n):
  j=(i+1)%n;s.F.extend([[k+i,k+j,k+n+j,k+n+i],[k+2*n+i,k+3*n+i,k+3*n+j,k+2*n+j],[k+n+i,k+n+j,k+3*n+j,k+3*n+i],[k+i,k+2*n+i,k+2*n+j,k+j]])
def ringtorusband(s,c,r):
 x,y,z=c;wheel(s,(x,y,z),r+.035,.20,0,24)
def wagon_geometry(phase,mode):
 # Carriage cabin is covered, with modest open-work windows; passengers not depicted separately inside.
 s=Shape(I);d=Shape(I);gold=Shape(I);b=Shape(I);r=Shape(I);p=Shape(I);ink=Shape(I);seat=Shape(I);wheelIron=Shape(I);wheelWood=Shape(I);wheelSpoke=Shape(I)
 y0,y1=-.7,5.6;cx=1.85
 # chassis, transverse axles, footboards, closed timber lower cabin.
 s.box(-2.05,y0-.45,1.42,2.05,y1+.18,1.75);d.box(-1.77,y0,1.75,1.77,y1,2.08)
 for yy in (.45,4.6):d.box(-2.35,yy-.12,1.24,2.35,yy+.12,1.51)
 for sign in (-1,1):
  xx=sign*cx;d.box(xx-.13,y0,2,xx+.13,y1,5.2)
  # Cut out tall side windows by building individual posts and rails, then recess dark fabric behind lattice.
  d.P=d.P[:-8];d.F=d.F[:-6]
  s.box(xx-.105,y0,2,xx+.105,y1,3.48);p.box(xx-.10,y0,3.5,xx+.1,y1,3.67);s.box(xx-.095,y0,5.0,xx+.095,y1,5.24)
  for yy in (y0,.7,2.25,3.95,y1):s.box(xx-.14,yy-.11,2.05,xx+.14,yy+.11,5.28)
  # recessed dark blue/brown roll-up curtain behind small lattice panes
  inner=xx-sign*.13;ink.box(inner-.02,y0+.2,3.65,inner+.02,y1-.2,4.96)
  for yy in np.arange(y0+.3,y1-.2,.45):bar(p,(xx,yy,3.70),(xx,yy+.4,4.95),.075,.075);bar(p,(xx,yy,4.95),(xx,yy+.4,3.7),.075,.075)
  for yy in np.arange(y0+.17,y1-.15,.6):bar(d,(xx,yy,2.1),(xx,yy,3.45),.075,.075)
  b.box(xx-.12,y0+.16,2.22,xx+.12,y1-.16,2.43)
  p.box(xx-.14,y0+.1,3.42,xx+.14,y1-.1,3.53);p.box(xx-.15,y0+.1,5.1,xx+.15,y1-.1,5.22)
  for yy in (y0+.24,2.25,y1-.24):gold.box(xx-.15,yy-.10,3.36,xx+.15,yy+.10,3.57)
  # small cross-braced running board and a platform on the front for foot access.
  s.box(xx-sign*.25,-1.2,1.66,xx+sign*.22,-.58,1.83) if sign>0 else s.box(xx+sign*.22,-1.2,1.66,xx-sign*.25,-.58,1.83)
 for yy in (y0,y1):
  s.box(-cx,yy-.1,2,cx,yy+.1,3.48);d.box(-cx,yy-.14,3.48,cx,yy+.14,3.68);s.box(-cx,yy-.12,5.04,cx,yy+.12,5.24)
  for xx in (-cx,-.65,.65,cx):s.box(xx-.1,yy-.13,3.58,xx+.1,yy+.13,5.12)
  ink.box(-cx+.14,yy-.05,3.65,cx-.14,yy+.05,5.03)
  for xx in np.arange(-cx+.2,cx-.3,.38):bar(p,(xx,yy,3.7),(xx+.34,yy,4.95),.075);bar(p,(xx,yy,4.95),(xx+.34,yy,3.7),.075)
  b.box(-cx+.1,yy-.11,2.22,cx-.1,yy+.11,2.43)
 # Timber roof: gabled pitched panels, ridge beam, repeated thin plank joins, restrained three bands.
 for sign in (-1,1):
  k=len(r.P);r.P.extend([(0,y0-.35,6.51),(sign*2.08,y0-.35,5.18),(sign*2.08,y1+.32,5.18),(0,y1+.32,6.51)]);r.F.append(list(range(k,k+4)))
  for yy in np.linspace(y0-.25,y1+.25,14):bar(d,(0,yy,6.56),(sign*2.09,yy,5.22),.06)
  bar(p,(sign*2.1,y0-.38,5.20),(sign*2.1,y1+.35,5.20),.13)
  for yy in (y0-.3,y1+.29):bar(gold,(0,yy,6.55),(sign*2.12,yy,5.20),.09)
 for yy in (y0-.3,y1+.26):
  k=len(r.P);r.P.extend([(-2.04,yy,5.18),(0,yy,6.51),(2.04,yy,5.18)]);r.F.append([k,k+1,k+2]);bar(d,(-2.12,yy,5.21),(0,yy,6.55),.14);bar(d,(0,yy,6.55),(2.12,yy,5.21),.14)
 bar(p,(0,y0-.45,6.57),(0,y1+.42,6.57),.19)
 # Four large 10-spoke wheels. Wheels rotate with the sampled gait; tires stay circular.
 for yi,yy in enumerate((.42,4.6)):
  rad=1.23 if yi==0 else 1.47
  for sign in (-1,1):
   xx=sign*2.24;zz=rad;wheel(wheelWood,(xx,yy,zz),rad,.16,phase)
   wheel(wheelIron,(xx,yy,zz),rad+.045,.19,phase,24)
   for n in range(10):
    a=phase+2*np.pi*n/10;bar(wheelSpoke,(xx,yy+.17*np.cos(a),zz+.17*np.sin(a)),(xx,yy+(rad-.15)*np.cos(a),zz+(rad-.15)*np.sin(a)),.105,.12)
   # solid wooden hub then small brass cap on outside
   wheel(wheelWood,(xx,yy,zz),.23,.33,0,12);gold.box(xx-.10,yy-.105,zz-.1,xx+.10,yy+.105,zz+.1)
 # draw pole and horse shafts, lightly stained instead of metallic machinery.
 bar(d,(0,-.9,1.59),(0,-4.3,1.86),.23);bar(p,(-2.2,-.85,1.68),(2.2,-.85,1.68),.18)
 for sign in (-1,1):
  bar(d,(sign*1.7,-.9,1.65),(sign*1.8,-3.9,1.68),.14);bar(seat,(sign*1.45,-3.8,1.72),(sign*1.25,-6.6,2.7),.08)
  bar(seat,(sign*1.85,-.8,4.7),(sign*1.25,-8.65,3.9),.045)
 # forward perch seat and plank footstep, no blocky stand-in people.
 s.box(-1.12,-1.24,2.24,1.12,-.72,2.56);s.box(-.85,-1.7,1.57,.85,-1.1,1.75)
 return [s.out(wood),d.out(dark),gold.out(brass),b.out(blue),r.out(roof),p.out(light),ink.out(inside),seat.out(leather),wheelWood.out(wood),wheelIron.out(iron),wheelSpoke.out(light)]
def royal_wagon(mode,t):
 clip='animation/quadraped/horse_'+('walk.dae' if mode=='walk' else 'idle_01.dae');phase=t*2*np.pi if mode=='walk' else 0
 out=wagon_geometry(-phase,mode)
 for j,(xx,col) in enumerate(((-1.48,'horse_bay'),(1.48,'horse_grey'))):
  root=at(xx,-5.6,0);f=(t+j*.43)%1 if mode=='walk' else j*.25;pieces,bones=parts('meshes/skeletal/horse_persian.dae',clip,f,root)
  out.extend((q,tex(col,.9,.4)) for q in pieces)
  # Existing bridle, original leather harness straps. No armor or rider.
  out.extend((q,tex('leather',.92,.15)) for q in parts('meshes/props/horse/rein_01.dae',clip,f,root)[0])
  straps=Shape(root);straps.box(-.67,-2.0,2.15,.67,-1.80,2.4);bar(straps,(-.71,-1.9,2.25),(-.6,-1.5,3.12),.12);bar(straps,(.71,-1.9,2.25),(.6,-1.5,3.12),.12);bar(straps,(-.6,-1.5,3.12),(.6,-1.5,3.12),.11);out.append(straps.out(leather))
 return out
CW,CH,FY=144,108,75
frames=[('idle',0)]+[('walk',i/4) for i in range(4)]
rows=range(len(frames)) if only=='all' else [int(v) for v in only.split(',')]
catcher()
for r_,row in enumerate(rows):
 o=mesh(royal_wagon(*frames[row]));
 for c,col in enumerate(cols):
  q=o if c==0 else o.copy()
  if c:S.collection.objects.link(q)
  cx,cy=(c+.5)*CW,r_*CH+FY;q.matrix_world=Matrix.Translation((cx,-cy*SY,0))@Matrix.Rotation(math.pi-col*math.pi/8,4,'Z')@Matrix.Diagonal((K,K,K,1))
camera(len(cols)*CW/2,len(rows)*CH/2,len(cols)*CW,len(rows)*CH,PX,NAME,True)
