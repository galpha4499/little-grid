"""Earth unit art, copied from little-front-v7/art so the shared game keeps its own. Tracked vehicles are lower and longer, with skirts and wedge turrets.
    python render_corps.py -- /tmp motor      (pip install bpy)
    node pack_corps.cjs /tmp motor            then move motor.webp into ../base/
"""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[2]/'little-front-v7'/'art'
mode=sys.argv[-1]
dest=sys.argv[-2]
# Reuse the exact infantry lens, mesh primitives and material setup.
sys.argv=[__file__,'--',dest]
__file__=str(root/'render_armour.py')
exec((root/'render_armour.py').read_text().split('# Share the mesh')[0])
from math import radians
from contextlib import contextmanager
C.samples=5 if mode=='artisan' else 8
C.adaptive_min_samples=4
team=solid('1189ff');light=solid('71ccff');navy=solid('1250ac')
slate=solid('596b79');shade=solid('313e49');edge=solid('94a8ae')
armour=mat('46586a',.58,.26,.075);silver=mat('a3b5bd',.39,.4,0)
glass=mat('153342',.17,.39,0);glint=mat('78b7b7',.25,.35,0)
gold=solid('ffb43a');ivory=solid('fff3d1');orange=solid('ef7724')
umber=solid('6a3e26');sand=solid('ac8252');moss=solid('68694b')
@contextmanager
def local(x,y,z,rx=0,ry=0,rz=0,k=1):
 base=g.M
 g.M=base@Matrix.Translation((x,y,z))@Matrix.Rotation(radians(rz),4,'Z')@Matrix.Rotation(radians(ry),4,'Y')@Matrix.Rotation(radians(rx),4,'X')@Matrix.Scale(k,4)
 try:yield
 finally:g.M=base
def box(x,y,z,w,d,h,c,t=1):g.box(x,y,z,w,d,h,c,t)
def tube(x,y,z,r,h,c,r2=None,axis='z'):g.cyl(x,y,z,r,h,c,r2,16,axis)
def block(x,y,z,w,d,h,c):pack((x,y,z),w,d,h,c)
def link(name,places):
 ob=g.make(name)
 for i,(x,y,yaw,size) in enumerate(places):
  if i:
   ob=ob.copy();S.collection.objects.link(ob)
  at(g,x,y,yaw,size);ob.matrix_world=g.M
def civilian(row):
 work=row>=20
 job=(row-20)//10 if work else -1
 farm=job==2;woodcut=job==1;build=job==3
 phase=(row-4)*pi/8
 strike=[0,.06,.20,.55,.94,1,.95,.8,.54,.24][row%10] if work else 0
 stride=cos(phase) if row>=4 and not work else 0
 lift=-sin(phase) if row>=4 and not work else 0
 breath=sin(row*pi/2) if row<4 else 0
 hip=8.12+.48*lift*lift+.12*breath-strike*(1.4 if farm else .88)
 for s in (-1,1):
  step=(stride if lift*s>0 else math.asin(stride)*2/pi)*s*3.45 if row>=4 and not work else s*(1.75 if work else .71)
  foot=V((s*1.07,step,1+max(0,lift*s)*1.67))
  socket=V((s*.94,0,hip));axis=socket-foot
  knee=foot+axis*.5+axis.cross(V((1,0,0))).normalized()*math.sqrt(max(.1,3.98**2-(axis.length/2)**2))
  rod(socket,knee,.98,shade,.86,1.06,True)
  rod(knee,foot,.81,shade,.75,1,True)
  pack(socket.lerp(knee,.4)+V((s*.78,0,-.82)),.63,1.27,1.35,slate)
  band(foot,knee,.28,.39,.75,umber)
  pack(foot+V((0,.31,-1)),1.5,2.68,.42,rubber)
  pill(foot+V((0,.41,-.73)),.79,1.37,1.28,umber,.68)
  rod(foot,foot.lerp(knee,.34),.66,umber)
  band(foot,knee,.36,.42,.77,sand)
 pitch=7+strike*(25 if farm else 16)
 with local(.14*stride,0,hip,rx=-pitch,rz=stride*7):
  profile((0,0,-.59),2.23,1.41,6.72,team,[(0,.79,.81),(.12,.93,.95),(.37,.85,.87),(.74,1.04,1),(.9,1,1),(1,.55,.65)],.74)
  block(0,0,.48,4.34,2.96,.63,umber)
  block(0,1.46,.56,.83,.19,.4,gold)
  block(-1.98,.27,.05,.83,1.44,1.55,sand)
  block(0,-1.61,1.69,3.35,1.67,3.16,umber)
  block(0,-1.94,1.96,3.14,1.58,2.66,sand)
  block(0,-2.34,3.61,3.37,1.03,1.08,team)
  for s in (-1,1):
   rod((s*1.21,1.24,1.18),(s*1.68,.86,5.44),.23,umber)
   rod((s*1.68,.86,5.44),(s*1.29,-1.53,4.13),.24,umber)
   block(s*.91,-2.73,1.97,.29,.21,2.31,umber)
  tube(0,0,5.32,1.16,1.02,ivory)
  with local(0,.22,5.92,rx=4+strike*8):
   pill((0,0,.08),1.37,1.52,3.12,skin2,.8)
   pill((0,-.51,.69),1.41,1.25,2.8,hair)
   pill((0,1.46,1.05),.25,.29,.57,skin2)
   for s in [-1,1]:
    pill((s*.59,1.37,1.45),.17,.16,.27,hair)
    pill((s*1.31,0,1),.22,.33,.82,skin)
   if work and not farm:
    hat=orange if build else team if woodcut else gold
    tube(0,.25,2.22,1.98,.23,hat)
    g.dome(0,0,2.4,1.74,hat,.82,20,6)
    if woodcut: block(0,1.92,2.19,2.63,1.62,.22,navy)
    else:
     block(0,0,3.46,.49,2.25,.45,hat)
     if not build:
      block(0,1.69,2.3,1.05,.53,.99,gun);tube(0,1.91,2.8,.39,.22,ivory,axis='y')
   else:
    tube(0,0,2.26,2.84,.38,gold,2.51)
    tube(0,0,2.61,1.79,1.25,gold,1.45)
    tube(0,0,2.65,1.83,.52,umber,1.78)
    tube(0,0,3.78,1.46,.18,ivory,1.29)
  hand=V((1.32,2.94+strike,4.56-3.97*strike)) if work else V((3.46,1.52-1.93*stride,.91+.37*lift))
  angle=(1.52+strike*.47 if farm else -.17+strike*1.97) if work else .04+.18*stride
  v=V((0,sin(angle),cos(angle)));tip=hand+v*(4.87 if build else 6.9)
  rod(hand-v*(3.26 if work else 6.4),tip,.32,umber)
  blade=V((0,cos(angle),-sin(angle)))
  if farm:
   rod(tip,tip+blade*1.88,.29,steel)
   rod(tip+blade*1.8-V((1.8,0,0)),tip+blade*1.8+V((1.8,0,0)),.51,gun)
  elif woodcut:
   rod(tip-blade*.85,tip+blade*1.98,.51,steel,2.13)
  elif build:rod(tip-blade*1.4,tip+blade*1.4,.76,gun)
  else:
   for s in [-1,1]:rod(tip,tip+blade*2.83*s-v*.42,.69,steel,.22)
  for s in [-1,1]:
   shoulder=V((s*2.23,.02,4.89))
   h=hand if s==1 else (hand+v*1.92 if work else V((-3.13,1.36+2.65*stride,.6+.84*abs(stride))))
   elbow=shoulder.lerp(h,.48)+V((s*.85,-.82,-.95))
   pill(shoulder-V((0,0,1.01)),1.04,1.18,1.98,ivory)
   rod(shoulder,elbow,.99,ivory,.78,1.08,True)
   band(shoulder,elbow,.66,.89,.91,team)
   rod(elbow,h,.72,skin2,.73)
   pill(h-V((0,0,.58)),.63,.71,1.28,umber,.81)
if mode=='artisan':
 catcher()
 for row in range(60):
  g=Mesh();civilian(row)
  views=16 if row<20 else 8
  first=row*16 if row<20 else 320+(row-20)*8
  link('artisan', [(((first+i)%16+.5)*36,((first+i)//16)*32+24,-i*360/views,1.16) for i in range(views)])
 camera(288,640,576,1280,2,'artisan.png',True)

def shell(outline,z,h,c,t=.9,shift=0):
 # Faceted glazing, wing planforms and cast armour with chamfered edges.
 n=len(outline);vs=[];faces=[]
 for f,q in [(0,.93),(.13,1),(.78,t+.054),(1,t)]:
  vs.extend((x*q,y*q+f*shift,z+h*f) for x,y in outline)
 for j in range(3):
  for i in range(n):
   a=j*n+i;b=j*n+(i+1)%n;faces.append((a,b,b+n,a+n))
 faces.extend([tuple(range(n))[::-1],tuple(range(3*n,4*n))])
 g.add(vs,faces,c)
def hull(w,d,z,h,c,t=.87,shift=0):
 x=w/2;y=d/2
 shell([(-.78*x,-y),(.78*x,-y),(x,-.76*y),(x,.57*y),(.63*x,y),(-.63*x,y),(-x,.57*y),(-x,-.76*y)],z,h,c,t,shift)
def tyre(x,y,r,side):
 with local(x,y,r,ry=90*side):
  tube(0,0,-1.61,r*.91,3.22,rubber)
  tube(0,0,1.58,r*.64,.26,steel)
  tube(0,0,1.8,r*.41,.23,shade)
  tube(0,0,1.98,r*.17,.18,silver)
  for j in range(12):
   with local(0,0,0,rz=j*30):box(0,r*.91,-1.57,r*.34,r*.17,3.15,black)
def aerial(x,y,z,h=7):
 tube(x,y,z,.4,1.45,gun)
 rod((x,y,z+1),(x,y-1,z+h),.17,black,.42)
def hatch(x,y,z,r):
 tube(x,y,z,r,.57,black);tube(x,y,z+.54,r*.91,.48,slate)
 block(x,y+.3,z+.96,r*.93,.45,.24,edge)
def chevron(x,y,z,w,c):
 for s in [-1,1]:rod((x,y+w*.4,z),(x+s*w,y-w*.24,z),.21*w,c)
def wedge(w,d,z,h,c,nose=.62,t=.9,shift=0):
 # A low turret or glacis that narrows to a blunt point at the front (+y).
 x=w/2;y=d/2
 shell([(-.9*x,-y),(.9*x,-y),(x,-.6*y),(x,.25*y),(nose*x,y),(-nose*x,y),(-x,.25*y),(-x,-.6*y)],z,h,c,t,shift)
def track(k):
 heavy=k=='heavy';arty=k=='gun'
 with local(0,0,0,k=1.1 if heavy else 1):
  L=31.5
  for s in [-1,1]:
   x=s*7.9
   block(x,0,.5,4.3,L-1,4.4,black)
   for j in range(7):
    y=(j-3)*4.3
    with local(x,y,2.3,ry=s*90):
     tube(0,0,1.15,1.95,1.2,rubber);tube(0,0,2.35,1.6,.22,steel);tube(0,0,2.55,.5,.22,silver)
   for y in (-L/2+.9,L/2-.9):
    with local(x,y,2.6,ry=s*90):tube(0,0,1.15,1.5,1.25,gun)
   # one long skirt, a thin band of team colour, then the fender above it
   with local(s*9.55,.4,2.6):box(0,0,0,1.0,L-2.4,3.0,armour,.96)
   block(s*10.1,.4,4.1,.26,L-5,.9,team)
   block(x,0,5.4,4.9,L-.6,.62,armour)
   if heavy:
    for j in range(5):block(s*9.95,-8+j*4.2,3.0,.8,3.9,2.1,slate)
  # long hull with a sloped glacis and a raised engine deck
  hull(15.4,L,2,3.9,armour,.9,-.4)
  wedge(15.2,9,5.9,1.0,armour,.7,.86,-1)
  with local(0,0,0):
   g.add([(-7.3,L/2-.2,3.4),(7.3,L/2-.2,3.4),(6.6,L/2-7.2,6.2),(-6.6,L/2-7.2,6.2)],[(0,1,2,3)],armour)
  for s in [-1,1]:
   block(s*2.9,-11.8,5.9,4.6,5,.4,black)
   for j in range(5):box(s*2.9,-13.6+j*.95,6.25,4.4,.4,.2,steel)
   block(s*5.6,L/2-.9,4.6,1.3,.35,.55,ivory)
  tube(0,-1.6,5.9,5.9,.9,gun)
  with local(0,-4.2 if arty else -1.4,6.75):
   top=6.2 if arty else 3.7
   if arty:
    wedge(13.2,17,0,top,slate,.78,.9,-.2)
   else:
    wedge(14.2 if heavy else 13.2,15.6,0,top,armour,.56,.86,-.5)
    block(0,-8.6,.9,11.4,2.4,2.3,shade)
    for j in range(3):box(0,-9.8,1.1+j*.75,11,.18,.18,steel)
   for s in (-1,1):
    block(s*(6.7 if heavy else 6.3),-2.4,top*.4,.28,9,.85,team)
    for j in range(2):tube(s*5.5,4.4-j*.9,top*.7,.32,1.0,gun,.28,'y')
   box(0,-4.6,top-.05,8.2,3.4,.2,team)
   hatch(2.6,-.6,top,1.6)
   hatch(-2.4,-.2,top,1.25)
   block(-2.5,1.6,top,1.3,1.6,1.3,gun);block(-2.5,2.4,top+.55,1.0,.3,.5,glint)
   aerial(-4.7,-6.2,top-.4,7.5)
   if heavy:
    tube(2.4,-1.4,top+.8,.6,1.0,black);block(2.4,-1.0,top+1.6,1.1,3.0,.7,gun);tube(2.4,.3,top+2,.2,3.8,black,axis='y')
   with local(0,5.6,top*.5,rx=29 if arty else 2):
    barrel=29 if arty else 21.5
    block(0,.2,-1.6,4.6,2.6,3.2,shade)
    tube(0,1.4,0,1.15,5.4,gun,1.0,'y')
    tube(0,6.8,0,1.0 if arty else .72,barrel-6.8,steel if arty else gun,.9 if arty else .62,'y')
    tube(0,11.5 if arty else 12.5,0,1.25 if arty else .98,2.6,gun,axis='y')
    if arty:
     block(0,barrel-3.2,-1.3,3.4,.9,2.6,gun);block(0,barrel-.8,-1.3,3.4,.9,2.6,gun)
    tube(0,barrel-1.4,0,1.0 if arty else .8,1.6,shade,axis='y')
def vehicle(k):
 small=k in ('scout','general','atgm','merchant')
 cargo=k in ('truck','van','merchant')
 long=k in ('mlrs','sam')
 length=23 if small else 31
 f=4.25 if small else 9.55
 axles=[-7.26,7.24] if small else [-11,-4.4,4.4,11] if long else [-10.6,-3.68,9.42]
 block(0,0,2.75,11.17,length,3.13,shade)
 for s in [-1,1]:
  for y in axles:tyre(s*6.27,y,3.16,s)
  block(s*6,0,5.37,2.97,length-1.02,1.32,slate)
  block(s*5.62,0,5.92,1.23,length-2.12,1.69,team)
  block(s*4.49,length/2,4.45,2.23,.75,1.13,ivory)
  block(s*4.49,-length/2,4.26,2.03,.7,1,orange)
 with local(0,f,5.6):
  cab=ivory if k=='merchant' else slate if k=='van' else armour
  hull(12.43,10.61,0,3.76,cab,.9,-.65)
  with local(0,-1.48,2.5):
   hull(11.12,8.67,0,3.87,glass,.79,-.93)
   for s in [-1,1]:
    rod((s*4.21,3.18,.25),(s*3.89,1.66,3.52),.32,cab)
    block(s*5.16,-1.12,.13,.78,.77,3.05,cab)
    block(s*5.64,-.64,-.86,1.09,5.39,1.38,team)
    block(s*6.21,2.72,1.17,.89,1.13,1.12,shade)
   rod((0,4.03,.2),(0,2.4,3.54),.21,edge)
   block(0,-.77,3.52,10.31,7.11,.74,cab)
   block(0,-.77,4.24,6.69,3.16,.28,team)
  block(0,4.95,.24,6.93,1.14,1.83,black)
  for i in range(-3,4):box(i,5.51,.35,.38,.21,1.63,steel)
  block(0,3.24,3.54,3.43,2.12,.33,team)
 block(0,length/2,2.92,12.6,.98,1.11,gun)
 if cargo:
  if k=='truck':
   with local(0,-5.63,5.71):
    block(0,0,0,12.59,18.3,5.11,moss)
    with local(0,0,4.32,rx=90):
     pill((0,0,-9.27),6.36,4.12,18.54,moss,.37)
    for y in [-7.64,-3.71,0,3.71,7.64]:
     block(0,y,7.57,10.74,.75,.78,sand)
     for s in [-1,1]:block(s*6.29,y,1.08,.51,.71,5.73,sand)
    block(0,.25,8.17,4.12,12.38,.41,team)
    for j in [-1,1]:block(j*4.4,-9.11,1.28,2.85,.6,3.15,team)
  else:
   with local(0,-4.84,5.49):
    if small:
     block(0,0,0,11.31,11.88,6.33,ivory)
     for s in [-1,1]:block(s*5.48,0,2.67,1,11.3,2.19,team)
     tube(0,0,6.22,3.76,.41,umber);tube(0,0,6.58,3.03,.54,gold)
     box(0,0,7.12,1.23,3.66,.27,ivory)
    else:
     for j in range(3):
      for s in [-1,1]:
       x=s*2.79;y=-6+j*5.83;z=4.51+(j+s)%3
       block(x,y,0,5.32,5.31,z,[sand,umber,gold,team][(j+s)%4])
       box(x,y,z-.12,5.13,.77,.37,ivory);box(x,y,z-.12,.73,5.15,.41,ivory)
     for s in [-1,1]:block(s*5.73,0,.65,.75,18,2.08,sand)
 elif k in ('scout','general'):
  block(0,-6.51,5.96,11.53,8.39,4.18,armour)
  aerial(-4.51,-8.42,10.12,9)
  if k=='general':
   tube(0,-4.27,10.25,3.67,1.68,team)
   g.dome(0,-4.27,11.9,3.46,ivory,.56)
   tube(4,-6.51,10,.24,12.68,gun)
   box(4,-9.53,18.45,.47,6.41,4.12,team);box(4,-9.53,19.47,.56,3.32,1.27,gold)
   chevron(0,2.11,12.51,2.87,gold)
  else:
   tube(0,-1.16,11.79,3.48,1.55,team)
   block(0,-1.06,13.31,4.89,4.52,1.56,slate)
   tube(0,.46,13.96,.54,10.39,gun,axis='y')
   tube(0,9.84,13.96,.69,1.46,black,axis='y')
   tube(0,-12.68,6.53,2.96,2.26,black,axis='y');tube(0,-12.87,6.53,1.79,.58,steel,axis='y')
 else:
  y=-5.73
  tube(0,y,5.51,5,2.57,shade);tube(0,y,8,4.2,1.36,team)
  with local(0,y,11.8,rx=29 if k=='sam' else 21 if long else 11):
   block(0,0,-2.53,12.24,10.22,2.43,gun)
   if k=='mlrs':
    for s in [-1,1]:
     x=s*3.37
     block(x,0,-.41,6.33,17.85,6.43,armour)
     box(x,-1.6,5.98,5.74,2.56,.31,team)
     for i in range(3):
      for j in range(3):tube(x+(i-1)*1.84,8.66,.96+j*1.82,.79,.65,black,axis='y')
   else:
    for i in range(4 if long else 2):
     x=(i-1.5)*3.11 if long else (i-.5)*5.21
     r=1.36 if long else 2.03
     tube(x,-9 if long else -5,1.47,r,19 if long else 10,ivory if long else moss,axis='y')
     for p in [-4,2.64]:tube(x,p,1.47,r+.17,1.01,team,axis='y')
     if long:tube(x,10,1.47,r,3.67,steel,.18,'y')
     else:tube(x,5,1.47,1.57,.35,black,axis='y')
def chopper():
 with local(0,0,10.61,rx=-90):
  pill((0,0,-10.88),4.5,4.46,25.45,armour,.8)
  pill((0,-2.74,1),3.52,2.95,11.9,glass)
  for y in [5.91,9.61]:tube(0,-2.29,y,3.46,.31,slate)
  block(0,-5.4,4,.54,.58,6.48,silver)
  tube(0,0,-23.52,1,18.66,slate,2.96)
  tube(0,0,-19.5,1.48,3.76,team,1.83)
 for s in [-1,1]:
  tube(s*3.64,-7.34,12.72,1.96,9.57,team,axis='y')
  tube(s*3.64,-7.92,12.72,1.4,.7,black,axis='y')
  with local(s*7.46,.47,10.45,rz=-s*12):
   box(0,0,0,9,5.13,.79,slate)
   tube(s*2.78,-3.22,-1.42,1.47,7.44,gun,axis='y')
   box(s*3.31,0,.76,1.59,4.93,.2,team)
  rod((s*2,3,8),(s*4.62,2,5.38),.34,black)
  tube(s*4.62-.69,2,5.36,1.62,1.31,black,axis='x')
 box(0,-20.81,10,13.42,3.28,.96,armour)
 with local(0,-22,10,rx=22):box(0,0,0,1.49,5.46,7.28,team,.57)
 tube(0,0,14,1.18,5.86,gun)
 tube(0,0,19.72,1.86,.69,silver)
 tube(0,9.51,7.64,.66,6,gun,axis='y')
if mode=='motor':
 catcher()
 for j,k in enumerate('atgm scout tank heavy gun mlrs sam truck general van merchant heli'.split()):
  g=Mesh()
  if k in ('tank','heavy','gun'):track(k)
  elif k=='heli':chopper()
  else:vehicle(k)
  link(k,[((h+.5)*64,j*64+36,-h*22.5,1) for h in range(16)])
 camera(512,384,1024,768,2,'motor.png',True)

def wing(s,coords,z,c,h=.8):
 pts=[(x*s,y) for x,y in coords]
 if sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
 shell(pts,z,h,c,.98)
def plane(j,mini=False):
 jet=j==1
 if j>=3:
  r=2.52 if j==3 else 4.63
  tube(0,-19,6,r,32,ivory,axis='y');tube(0,13,6,r,12,gun,.22,'y')
  tube(0,7,6,r+.11,5,team,axis='y')
  tube(0,-21,6,r*.85,4,steel,axis='y')
  for s in [-1,1]:
   wing(s,[(1,-12),(10,-22),(2,-20)],6,team)
   if j==3:wing(s,[(1,4),(15,-5),(14,-8),(1,-4)],6,slate)
  return
 if j==2:
  for s in [-1,1]:
   wing(s,[(1,7),(27,2),(27,-2),(1,-4)],6,edge)
   wing(s,[(1,-11),(12,-21),(4,-20),(0,-16)],6,team)
  with local(0,0,6,rx=-90):pill((0,0,-18),3.34,3.58,36,armour)
  return
 for s in [-1,1]:
  if jet:
   wing(s,[(1,13),(6,7),(19,-8),(19,-13),(11,-12),(3,-9)],5.98,edge,1.66)
   wing(s,[(5,4),(17.8,-8.5),(16,-11.8),(5,-8.7)],7.65,armour)
   wing(s,[(12.4,-2.9),(19,-8),(19,-12.8),(14,-12)],7.66,team)
   wing(s,[(2,-11),(12,-17),(13,-23),(3,-20)],6,slate)
   wing(s,[(4,-14),(11,-19),(11,-21),(4,-20)],6.84,team)
   if not mini:
    rod((s*15,-9,5.65),(s*15,1.9,5.65),.71,ivory)
    rod((s*9,-5,5.65),(s*9,6.4,5.65),.79,steel)
  else:
   wing(s,[(0,22),(28,-5),(28,-13),(20,-11),(14,-17),(9,-14),(0,-21)],6,slate,2)
   wing(s,[(1,17),(25,-6),(23,-10),(18,-8),(14,-13),(7,-10),(1,-16)],8,shade)
   wing(s,[(17,4.3),(27.9,-5.3),(27.9,-12.1),(23,-11.5),(21,-5)],8.16,team)
   wing(s,[(2,9),(17,-6),(9,-3),(2,-6)],8.84,armour)
  x=s*(3.7 if jet else 7.45)
  start=-16.83 if jet else -11.12
  tube(x,start,7.22,2.37,20,armour,1.5,'y')
  tube(x,start-1.55,7.22,1.89,3,gun,2.4,'y')
  tube(x,start-1.66,7.22,1.33,.2,orange if jet else black,axis='y')
  block(x,1.77,8,3,3.31,1.53,black)
  if jet:
   with local(x,-12,8,ry=s*23,rz=s*17):
    box(0,0,0,1.51,10,6,armour,.51)
    box(0,0,6,.95,5,.76,team)
 with local(0,0,7,rx=-90):
  profile((0,0,-18),4.14,3.12,44,edge if jet else armour,[(0,.38,.35),(.2,1,1),(.43,1.28,1.13),(.67,.81,.94),(.88,.43,.53),(1,.025,.025)],.94,20)
  pill((0,-2.02,4.43),2.42,2.24,11.62,glass,.86)
  pill((-.5,-3.71,7.4),1.36,.55,6.21,glint)
  block(0,-4.02,7.18,4.33,.43,.53,black)
 if not mini:chevron(0,-3,10.47,3.51,team)
if mode=='aviation':
 for j in range(5):
  g=Mesh();plane(j)
  g.M=Matrix.Translation((64*j+32,-32,0))
  ob=g.make('aircraft');ob.matrix_world=g.M
 camera(160,32,320,64,4,'aviation.png',True,True)

def hullboat(length,width,h):
 # Continuous taper below the gunwale and a stepped, flared bow.
 coords=[(-.49,.71),(-.44,.89),(-.32,1),(.14,1),(.27,.90),(.4,.55),(.5,.024)]
 pts=[(width*x/2,length*y) for y,x in coords]+[(-width*x/2,length*y) for y,x in coords[::-1]]
 shell(pts,0,h,slate,1.10)
 shell([(x*1.1,y*1.09) for x,y in pts],h-.27,.76,edge,1)
 shell([(x*1.01,y*1.04) for x,y in pts],h+.43,.3,armour,1)
 for s in [-1,1]:
  block(s*width*.54,-length*.07,h*.54,1.36,length*.48,1.14,team)
  for y in [-.21,-.15,-.09,-.03,.03]:
   box(s*width*.558,length*y,h*.63,.28,length*.022,.69,black)
def bridge(y,z,k):
 with local(0,y,z,k=k):
  hull(12.74,12,0,5.32,edge,.74)
  hull(12,9.56,5.11,2.78,glass,1.05)
  hull(12.74,10.22,7.77,.92,silver)
  for s in [-1,1]:
   block(s*5.82,0,5.87,.81,6.52,.94,glint)
   block(s*5.44,.15,1.62,1.21,8,2.02,team)
   aerial(s*4.58,-2,8.41,5.67)
  tube(0,-1,8.52,1.67,9.12,steel,.61)
  block(0,-1,12.96,8.54,1,.68,gun)
  block(0,-1,16.38,7.29,1.53,1.35,team)
  g.dome(0,2.1,8.61,1.85,ivory,.89)
def deckgun(y,z,k):
 with local(0,y,z,k=k):
  tube(0,0,0,3.32,1.14,shade)
  hull(6.4,6.32,1.14,3.38,edge,.63)
  block(0,-.44,4.42,3.73,1.24,.33,team)
  rod((0,2,3),(0,10.3,4.3),.67,gun,.72)
def ship(k):
 if k=='sub':
  with local(0,0,1,rx=-90):
   profile((0,0,-36),6.31,5,72,shade,[(0,.12,.12),(.08,.55,.45),(.26,.92,.87),(.44,1,1),(.78,1,1),(.91,.93,.91),(.97,.63,.66),(1,.14,.15)],1,24)
  for s in [-1,1]:
   wing(s,[(1,-25),(11,-31),(11,-34),(0,-32)],2,steel)
   wing(s,[(1,12),(11,8),(11,5),(0,6)],4.32,slate)
  block(0,-29,2,1.88,7.72,5.36,gun)
  block(0,8.64,5,4.76,13.44,7.71,armour)
  block(0,8.64,11.97,4.68,12.43,1.26,team)
  for x,y,h in [(-.95,11,6),(.95,6,4.47)]:tube(x,y,13,.47,h,silver);block(x,y+.39,12.64+h,1.29,2.37,1,gun)
  for y in [-18,-15,-12,-9,-6]:block(0,y,5.56,6.11,1.84,.6,gun)
  chevron(0,20,5.88,4.45,team)
 elif k=='carrier':
  hullboat(86,22.3,8.16)
  pts=[(-12,-45),(12,-45),(15,-32),(15,16),(10,26),(10,45),(-10,45),(-10,32),(-16,16),(-16,-23),(-12,-30)]
  shell(pts,8,1.53,edge,1)
  shell([(x*.96,y*.985)for x,y in pts],9.51,.42,shade,1)
  for s in [-1,1]:
   box(8.42*s,30.22,9.95,.57,25.33,.16,ivory)
   box(9.52*s,-32.34,9.95,.59,20,.16,gold)
   block(13.38*s,-11.23,9.67,2.76,23,.71,team)
   for j in range(3):box(4.63*s,40.86-j*1.51,10,5.44,.79,.2,ivory)
  with local(-3,-10,10,rz=8.75):
   for x in [-5.46,5.46]:box(x,0,0,.49,63,.17,ivory)
   for y in range(-29,33,6):box(0,y,0,.48,3.13,.2,gold)
   for y in [-28,-25,-22]:box(0,y,0,9.3,.49,.24,edge)
  with local(9,7,9.9):
   block(0,0,0,7.43,22.11,4.22,slate);bridge(3.26,4.21,.77)
   tube(0,-5.98,4.15,2.31,6.41,edge,1.99)
   g.dome(0,-5.98,10.5,2.14,ivory,1.17)
  for x,y,z in [(8,-29,48),(8,-17,48),(-11,7,-21),(-10,17,-21)]:
   with local(x,y,10,rz=z,k=.198):plane(1,True)
  chevron(0,31,10,4,team)
 elif k=='destroyer':
  hullboat(72,15.5,6.62);bridge(6,7.31,1.05);deckgun(23.85,7.3,1.03)
  block(0,-8,7.36,12,17.26,3.51,edge)
  for s in [-1,1]:
   block(s*3.4,-6.65,10.86,4.53,8.71,1.3,gun)
   for y in [-9,-6,-3]:box(s*3.4,y,12.16,3.49,2.06,.26,steel)
   block(s*5.34,-15.47,10.68,2.27,4.11,2.14,team)
  tube(0,-13,10,2.55,5,slate,1.79)
  g.dome(0,-13,15,2.05,ivory,1)
  tube(0,-25.43,7.34,6.24,.3,ivory);tube(0,-25.43,7.65,5.53,.28,slate)
  for x in [-1.89,1.89]:box(x,-25.43,8,1.29,6.37,.17,ivory)
  box(0,-25.43,8,3.8,1.37,.2,ivory)
  chevron(0,15.8,7.47,4.52,team)
 else:
  hullboat(42,13.26,4.81);bridge(4 if k=='transport' else -2.3,5.52,.76)
  if k=='transport':
   for s in [-1,1]:
    for j in [0,1]:
     x=s*3.16;y=-14.52+j*8.23
     block(x,y,5.52,5.78,7.85,4.11,team if j==0 else sand if s==1 else moss)
     for i in [-1.6,0,1.6]:box(x+i,y,9.61,.27,7.17,.26,edge)
  else:
   deckgun(10.21,5.5,.73)
   for s in [-1,1]:block(s*3.05,-13.21,5.54,4.39,8.3,2.24,team)
  chevron(0,15,5.62,3.38,team)
if mode=='fleet':
 catcher()
 for j,k in enumerate(['transport','boat','destroyer','sub','carrier']):
  g=Mesh();ship(k)
  link(k,[((h%8+.5)*108,(j*2+h//8)*108+58,-h*22.5,1) for h in range(16)])
 camera(432,540,864,1080,2,'fleet.png',True)
