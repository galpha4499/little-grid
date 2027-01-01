"""Earth worker sheets, using the original lens and 1.16 model scale.
From earth-next/ (Blender 4.3, then Node with @napi-rs/canvas):
  blender -b --factory-startup --python-exit-code 1 -P art/render_people.py -- .bake
  node art/pack_people.cjs .bake
Optional numbers after .bake select individual variants. Zero is the fallback.
"""
from pathlib import Path
import sys
art=Path(__file__).resolve().parents[2]/'little-front-v7'/'art'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
dest=str(Path(args[0]).resolve())
Path(dest).mkdir(parents=True,exist_ok=True)
who=list(map(int,args[1:])) or list(range(6))
# Share the camera, materials and primitives. Keep the worker rig local.
__file__=str(art/'render_corps.py')
sys.argv=[__file__,'--',dest,'artisan']
exec((art/'render_corps.py').read_text().split('def civilian(')[0])
C.samples=6
C.adaptive_min_samples=3
C.adaptive_threshold=.105
safety=solid('d89534')
tape=solid('d3d2b8')
canvas=solid('82714f')
denim=solid('42525a')
valve=solid('9f4226')
PEOPLE={
 0:dict(skin='b5764e',skin2='e4aa78',hair='412d22',shirt='c8b788',legs='4e5b60',wide=1,top='hard',back='pack'),
 # A woman in a head scarf, with a satchel
 1:dict(skin='8a5535',skin2='a96c45',hair='2a1c18',shirt='d9c9a6',legs='5b4a3c',wide=.9,top='scarf',back='satchel'),
 # A stout, bearded man in a flat cap
 2:dict(skin='c08058',skin2='e2a87c',hair='7a4322',shirt='b9b3a4',legs='4a4a3c',wide=1.2,top='cap',beard=1,back='roll'),
 # Bare-headed, dark hair, rolled sleeves, braces
 3:dict(skin='6b4028',skin2='85523a',hair='17120f',shirt='8a745e',legs='39434d',wide=1,top='bare',back='none'),
 # An older man with grey hair and a moustache
 4:dict(skin='b98562',skin2='e6b592',hair='b9b8b2',shirt='efe6d0',legs='6a5a44',wide=1.06,top='bald',beard=2,back='pack'),
 # A woman with a long tied tail of hair under a wide pale hat
 5:dict(skin='c78f63',skin2='eab685',hair='5a2f1a',shirt='c9a88a',legs='43505a',wide=.88,top='brim',back='basket'),
}
def headgear(work,farm,woodcut,build):
 t=P['top']
 if P.get('beard')==1:pill((0,1.05,-.35),1.08,.72,1.5,hair,.8)
 if P.get('beard')==2:pack((0,1.52,.62),1.25,.3,.34,hair)
 if t in('scarf','brim'):
  # Hair falls down the back
  pill((0,-1.25,-1.35),.78 if t=='scarf' else .62,.6,3.1,hair,.8)
 if t=='hard' or (work and not farm):
  # Jobs that need a hard hat
  # Hard hats carry the team colour, so each side's crews read apart at phone size.
  h=team
  tube(0,.25,2.22,1.98,.23,h);g.dome(0,0,2.4,1.74,h,.82,20,6);block(0,0,3.46,.49,2.25,.45,h)
  # Folded lip and a dark base separate the hard hat from the face.
  tube(0,0,2.06,1.73,.18,umber)
  block(0,1.84,2.19,2.48,1.3,.25,h)
  tube(0,0,2.42,1.77,.38,ivory,1.68)
  return
 if t=='scarf':
  g.dome(0,-.08,1.75,1.78,canvas,1.02,18,6);tube(0,-.05,1.68,1.8,.42,team);pill((-.48,-1.75,1.1),.88,.67,1.23,canvas)
  # Two cloth tails gathered behind the ear.
  rod((-.48,-1.83,1.54),(-1.55,-2.15,-.32),.38,canvas,1.24,.65,True)
  rod((-.45,-1.82,1.47),(-.04,-2.24,.15),.32,canvas,.85,.6,True)
 elif t=='cap':
  tube(0,0,2.07,1.77,.44,team)
  pill((0,1.72,2.11),1.55,1.04,.34,umber)
  with local(0,.19,2.34,rx=-9):
   pill((0,0,0),2.04,2.13,1.16,sand,.83)
   tube(0,0,1.1,.32,.15,umber)
 elif t=='bare':
  g.dome(0,-.12,1.95,1.66,hair,.95,18,6);pill((0,.72,2.55),1.2,.8,.95,hair,.8)
  tube(0,0,2.0,1.7,.43,team)
  # A high curl and two lower locks keep the outline asymmetric.
  for x,y,z,r in ((-.68,.42,2.83,.85),(.6,.62,2.69,.72),(.92,-.44,2.4,.62)):
   pill((x,y,z),r,.85,1.19,hair)
  pill((0,-1.55,1.8),.78,.58,.84,team)
 elif t=='bald':
  for s in(-1,1):pill((s*1.15,-.35,1.0),.5,.85,1.35,hair)
  g.dome(0,.05,2.0,1.4,skin2,1,18,6)
  pill((0,-1,1.47),1.61,.91,1.26,hair)
  for s in (-1,1):
   pill((s*1.28,-.4,1.73),.49,.98,1.17,hair)
 else:
  tube(0,0,2.14,3.06,.2,sand,3.14)
  tube(0,0,2.31,3.14,.36,ivory,2.28);tube(0,0,2.45,1.75,1.05,ivory,1.35);tube(0,0,2.57,1.8,.56,team,1.63)
  tube(0,0,3.45,1.36,.2,ivory,1.13)
  rod((0,-1.3,.2),(.66,-1.96,-2.45),.52,hair,.75,1,True)
  pill((.56,-1.93,-2),.54,.44,.55,sand)
def back():
 b=P['back']
 if b=='pack' or b=='roll':
  pill((0,-1.61,1.69),1.68,.84,3.16,umber,.65)
  if b=='pack':block(0,-1.94,1.96,3.14,1.58,2.66,moss)
  block(0,-2.2,3.61,3.37,1.03,.66,team)
  if b=='roll':
   tube(-2.36,-2.38,2.55,1.02,4.72,sand,axis='x')
   for side in (-1,1):
    tube(side*1.33-.2,-2.38,2.55,1.08,.4,umber,axis='x')
    tube(side*2.36-.06,-2.38,2.55,.62,.12,umber,axis='x')
  else:
   block(0,-2.71,2.12,2.42,.84,1.71,sand)
   block(0,-2.84,3.23,2.61,.97,.52,umber)
   block(0,-3.34,2.95,.58,.14,.58,buckle)
 elif b=='satchel':
  rod((-1.5,1.1,.9),(1.5,.9,5.4),.26,umber);rod((1.5,.9,5.4),(-1.4,-1.5,1.2),.26,umber)
  block(-2.05,-.7,-.7,1.1,2.4,2.1,umber);block(-2.35,-.7,.7,.9,2.5,.7,sand)
  block(-2.78,-.7,.21,.23,.63,1.07,umber)
  block(-2.91,-.7,.38,.1,.5,.46,buckle)
 elif b=='basket':
  tube(0,-2.1,1.5,1.35,2.9,sand,1.75);tube(0,-2.1,4.2,1.8,.35,umber)
  tube(0,-2.1,4.52,1.45,.08,umber)
  for i in range(3):
   tube(0,-2.1,1.81+.82*i,1.48+.115*i,.23,umber)
  for i in range(8):
   a=i*pi/4
   rod((1.35*cos(a),-2.1+1.35*sin(a),1.63),(1.74*cos(a),-2.1+1.74*sin(a),4.19),.11,sand)
 if b!='satchel':
  for s in(-1,1):rod((s*1.21,1.24,1.18),(s*1.68,.86,5.44),.23,umber);rod((s*1.68,.86,5.44),(s*1.29,-1.33,4.13),.24,umber)
  # Pale metal clasps frame the overalls without covering it.
  for side in (-1,1):
   block(side*1.36,1.23,2.35,.53,.3,.45,buckle)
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
  pill(socket.lerp(knee,.4)+V((s*.78,0,-.82)),.28,.64,1.35,canvas,.67)
  band(foot,knee,.28,.39,.75,umber)
  pack(foot+V((0,.31,-1)),1.5,2.68,.42,rubber)
  pill(foot+V((0,.41,-.73)),.79,1.37,1.28,umber,.68)
  rod(foot,foot.lerp(knee,.34),.66,umber)
  band(foot,knee,.36,.42,.77,sand)
 pitch=7+strike*(25 if farm else 16)
 with local(.14*stride,0,hip,rx=-pitch,rz=stride*7):
  # Work jacket in the team's deep colour; shirt, sleeves and tape stay personal.
  profile((0,0,-.59),2.23*P["wide"],1.41*P["wide"],6.72,navy,[(0,.79,.81),(.12,.93,.95),(.37,.85,.87),(.74,1.04,1),(.9,1,1),(1,.55,.65)],.93)
  block(0,0,.48,4.34,2.96,.63,umber)
  block(0,1.46,.56,.83,.19,.4,gold)
  block(-1.98,.27,.05,.83,1.44,1.55,sand)
  back()
  # Bib, patch pocket, contrast yoke and reflective waist tape.
  w=P['wide']
  block(0,1.32*w,1.26,2.56,.32,3.22,denim)
  block(0,1.53*w,2.36,1.74,.26,1.14,canvas)
  block(0,1.57*w,3.23,1.82,.25,.26,tape)
  for s in (-1,1):
   rod((s*.95,1.37*w,3.86),(s*1.41,.69,5.71),.24,denim)
   rod((s*1.41,.69,5.71),(s*1.25,-1.09*w,4.03),.25,denim)
   block(s*1.15,1.29*w,4.27,.51,.27,.36,buckle)
  profile((0,0,1.39),2.05*w,1.4*w,.39,tape,[(0,1,1),(1,1,1)],.83)
  tube(0,0,5.32,1.13,.97,shirt)
  tube(0,0,5.74,1.19,.42,denim)
  with local(0,.22,5.92,rx=4+strike*8):
   pill((0,0,.08),1.37,1.52,3.12,skin2,.96)
   pill((0,-.51,.69),1.41,1.25,2.8,hair)
   pill((0,1.45,1.04),.23,.29,.59,skin2)
   for s in [-1,1]:
    pill((s*.57,1.36,1.45),.14,.13,.21,hair)
    pill((s*1.31,0,1),.22,.33,.82,skin)
    rod((s*.31,1.47,1.76),(s*.85,1.23,1.77),.076,hair)
   headgear(work,farm,woodcut,build)
  hands=equipment(job,strike,stride)
  for s,h in zip((-1,1),hands):
   shoulder=V((s*2.1*w,.02,4.89))
   elbow=shoulder.lerp(h,.48)+V((s*.85,-.82,-.95))
   pill(shoulder-V((0,0,1.01)),.99,1.07,1.98,shirt)
   rod(shoulder,elbow,.94,shirt,.81,1.07,True)
   band(shoulder,elbow,.27,.54,.98,team)
   band(shoulder,elbow,.78,.96,.88,canvas)
   rod(elbow,h,.69,skin2,.67)
   band(elbow,h,.81,.93,.5,umber if work else skin)
   glove=sand if work else skin2
   pill(h-V((0,0,.64)),.58,.67,1.31,glove)
   pill(h+V((-.42*s,.28,-.19)),.28,.29,.66,glove)
   for finger in range(3):
    pill(h+V(((finger-1)*.26,.48,-.48)),.165,.21,.65,glove)

def equipment(job,strike,stride):
 if job<0:
  return [V((s*3.03,1.12-s*2.27*stride,.43+.69*abs(stride))) for s in (-1,1)]
 if job==4:
  # Face-on handwheel with a wrench rocking on its centre nut.
  hub=V((0,4.24,2.32))
  with local(*hub,rx=7+strike*16,ry=-44+88*strike):
   tube(0,0,0,.8,2.33,gun,axis='y')
   for i in range(20):
    a=i*pi/10;b=a+pi/10
    rim=(2.39*cos(a),0,2.39*sin(a))
    rod(rim,(2.39*cos(b),0,2.39*sin(b)),.23,valve)
    if i%5==0:rod((0,0,0),rim,.16,valve)
   tube(0,-.68,0,.52,.79,silver,axis='y')
   rod((0,-.78,0),(0,-.78,4.26),.28,silver)
   for s in (-1,1):rod((0,-.78,.5),(s*.62,-.78,-.33),.25,steel)
  a=radians(-44+88*strike)
  return [hub+V((-2.39,-.18,0)),hub+V((3.42*sin(a),-.78,3.42*cos(a)))]
 hand=V((.87,2.94+strike,4.56-3.97*strike))
 angle=1.52+strike*.47 if job==2 else -.17+strike*1.97
 axis=V((0,sin(angle),cos(angle)))
 tip=hand+axis*(4.87 if job==3 else 6.9)
 rod(hand-axis*3.26,tip,.29,umber)
 with local(*tip,rx=-math.degrees(angle)):
  if job==0:
   for s in (-1,1):
    rod((0,0,0),(0,s*1.65,-.09),.56,steel,.69)
    rod((0,s*1.65,-.09),(0,s*3,-.69),.39,silver,.13)
  elif job==1:
   block(0,-.15,-.54,.87,1.59,1.2,gun)
   with local(0,.42,0,rx=-90):
    g.box(0,0,0,.8,1.08,1.66,steel,.18,2.3)
    block(0,0,1.59,.16,2.47,.21,silver)
  elif job==2:
   rod((0,0,0),(0,1.35,0),.26,steel)
   box(0,1.82,-.13,3.42,1.26,.3,gun)
   block(0,2.42,-.11,3.47,.16,.23,silver)
  else:rod((0,-1.4,0),(0,1.4,0),.66,gun)
 return [hand+axis*1.92,hand]

# The fallback retains all 16 walking and 10 working phases. The five
# variants sample alternate phases, packing two 8-bearing poses per row.
for n in who:
 P=PEOPLE[n]
 for ob in list(S.collection.objects):
  if ob.name.startswith('artisan'):bpy.data.objects.remove(ob,do_unlink=True)
 skin=solid(P['skin']);skin2=solid(P['skin2']);hair=solid(P['hair']);shirt=solid(P['shirt']);shade=solid(P['legs'])
 if n==who[0]:catcher()
 cellno=0
 for row in list(range(4))+list(range(4,70,2 if n else 1)):
  g=Mesh();civilian(row);views=16 if row<20 else 8
  link('artisan',[((((cellno+i)%16)+.5)*36,((cellno+i)//16)*32+24,-i*360/views,1.16) for i in range(views)])
  cellno+=views
 height=32*((cellno+15)//16)
 camera(288,height/2,576,height,4,'people%d.png'%n,True)
