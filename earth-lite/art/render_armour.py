"""Bake the armoured infantry atlas with Blender 4.3 and the original game camera.
From this directory run
    blender -b --factory-startup -t 8 --python-exit-code 1 -P render_armour.py -- .bake us   # repeat with cn
    node pack_armour.cjs .bake
"""
from pathlib import Path
import sys
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(exist_ok=True,parents=True)
china={"us":False,"cn":True}[sys.argv[-1]]
sys.argv=[__file__,'armour',str(out),'5','3']
src=(Path(__file__).resolve().parents[2]/'little-front-v7/art/render.py').read_text()
exec(src.split('def windows(')[0])
exec('def camera('+src.split('def camera(')[1].split('# ===')[0])
from math import cos,sin,pi
V=Vector
C.max_bounces=2;C.diffuse_bounces=1;C.glossy_bounces=1
C.use_denoising=False
L.angle=.145;L.energy=4.2
bg.inputs[1].default_value=.8
scale=int(sys.argv[4])
detail=True
def solid(c):return mat(c,vary=0)
def fabric(c):return mat(c,vary=.25 if detail else .09,scale=2.2)
black=solid('18212a'); rubber=solid('282626');gun=mat('37434d',.48,.44,vary=0)
steel=mat('74808a',.35,.54,vary=0);buckle=solid('b7ae91')
skin=solid('b5764e'); skin2=solid('e4aa78'); hair=solid('412d22')
def profile(p,r,d,h,m,rings,expo=1,n=12):
 x,y,z=p;P=[];F=[]
 def sc(v):return math.copysign(abs(v)**expo,v)
 for f,u,v in rings:
  for i in range(n):
   t=(i+.5)*2*pi/n;P.append((x+r*u*sc(cos(t)),y+d*v*sc(sin(t)),z+f*h))
 for j in range(0,len(P)-n,n):
  for k in range(n):
   i=j+k;l=j+(k+1)%n;F.append((i,l,l+n,i+n))
 F.append(tuple(reversed(range(n))));F.append(tuple(range(len(P)-n,len(P))))
 g.add(P,F,m,True)
def pill(p,r,d,h,m,expo=1):
 profile(p,r,d,h,m,[(0,.32,.32),(.09,.68,.68),(.28,.94,.94),(.54,1,1),(.78,.87,.87),(.95,.54,.54),(1,.23,.23)],expo)
def pack(p,w,d,h,m):
 profile(p,w/2,d/2,h,m,[(0,.78,.8),(.075,.98,.98),(.22,1,1),(.82,1,1),(.94,.98,.98),(1,.77,.78)],.42,12)
def rod(a,b,r,m,end=1,d=1,cloth=False):
 a=V(a);b=V(b);v=b-a;base=g.M
 g.M=base@Matrix.Translation(a)@v.to_track_quat('Z','Y').to_matrix().to_4x4()
 if cloth:
  profile((0,0,-.12),r,r*d,v.length+.24,m,[(0,.75,.75),(.10,1,1),(.32,1.02,1),(.5,.94,.96),(.57,1.02,.95),(.79,end*.94,end*.94),(.86,end*1.03,end*1.02),(1,end*.86,end*.86)],.9)
 else:g.cyl(0,0,0,r,v.length,m,r*end,10)
 g.M=base
def band(a,b,f,t,r,m):
 a=V(a);b=V(b);rod(a.lerp(b,f),a.lerp(b,t),r,m)
# Cloth coordinates are local to the model, independent of bearing and atlas cell.
def camo():
 colors=['263931','486043','81935c','344d39'] if china else ['493e2c','777b48','c4af7d','685e42']
 m=solid(colors[0])
 nodes=m.node_tree.nodes
 link=m.node_tree.links.new
 coord=nodes.new('ShaderNodeTexCoord').outputs['Object']
 if china:
  grid=nodes.new('ShaderNodeVectorMath')
  grid.operation='SNAP'
  grid.inputs[1].default_value=(.42,.42,.31)
  link(coord,grid.inputs[0])
  coord=grid.outputs[0]
 tex=nodes.new('ShaderNodeTexNoise')
 tex.inputs['Scale'].default_value=.67 if china else .54
 tex.inputs['Detail'].default_value=2
 link(coord,tex.inputs['Vector'])
 ramp=nodes.new('ShaderNodeValToRGB')
 cr=ramp.color_ramp
 cr.interpolation='CONSTANT'
 cr.elements.remove(cr.elements[1])
 for i,at0 in enumerate([0,.41,.49,.58]):
  stop=cr.elements.new(at0) if i else cr.elements[0]
  stop.color=lin(colors[i])+[1]
 link(tex.outputs['Fac'],ramp.inputs[0])
 link(ramp.outputs[0],nodes['Principled BSDF'].inputs['Base Color'])
 return m

uniform=camo()
# 52–53 cover, 54–56 lean, 57–62 vault, 63–66 slide.
# The packer keeps these last 15 poses out of the normal game.

def kit(row):
 # 36–39 standing, 40–43 kneeling, then eight frames of a lateral fall.
 moving=4<=row<36
 running=20<=row<36
 cover=52<=row<=56
 vault=57<=row<=62
 slide=63<=row<=66
 aiming=36<=row<44 or cover or slide
 kneel=row in (2,3,66) or 40<=row<44 or cover
 fall=(row-43)/8 if 44<=row<52 else 0
 lean=[0,0,.21,.43,.37][row-52] if cover else 0
 drop=fall*fall*(3-2*fall)
 kick=[0,1,.55,.16][row%4] if 36<=row<44 else .8 if row==56 else 0
 breath=(1 if row%2 else -1) if row<4 or row in (52,53) else 0
 team=solid('ff4829' if china else '1189ff')
 pants=uniform
 plate=fabric('405339' if china else '867349')
 belt=solid('262d24' if china else '413927')
 web=fabric('899365' if china else 'baa477')
 pads=solid('34382b' if china else '595036')
 leather=fabric('343631' if china else '93744f')
 p=(row-4)*pi/8
 stride=cos(p) if moving else 0
 rise=-sin(p) if moving else 0
 hip=8.15+(.69 if running else .38)*rise**2+.115*breath-(1.23 if aiming else .48 if running else 0)
 if not fall:
  hip=(7.77 if running else 8.0)+(.72 if running else .46)*rise**2 if moving else (7.24 if aiming else 7.66)
  if kneel:hip=4.82 if cover else 5.04
  if vault:hip=[7.16,8.7,10.3,10.65,8.24,6.53][row-57]
  if slide:hip=[8.18,6.85,5.68,5.04][row-63]
  hip+=.105*breath
 hip+=(2.06-hip)*drop
 for s in [-1,1]:
  # Roll from heel to toe with constant ground speed on the planted foot.
  arc=stride if s*rise>0 else math.asin(stride)*2/pi
  reach=s*arc*(3.96 if running else 2.86) if moving else -s*(2 if aiming else .86)
  lift=max(0,s*rise)*(2.34 if running else 1.36)
  foot=V((s*(1.01+.13*rise)+drop*(-5+s),reach+drop*s*2,1.01+lift))
  if kneel:foot=V((s*1.39,-3.71 if s>0 else 4.05,1.01))
  if vault:
   # The planted hand stays low while the legs tuck, clear and extend.
   lead=[(2,1),(3,2),(3.5,5.5),(4,6.7),(4.4,3),(3,1)]
   trail=[(-3,1),(-4,2),(-3.3,4),(-1.5,6.2),(-2,4),(-3,1)]
   y,z=(lead if s<0 else trail)[row-57]
   foot=V((s*1.42+(z-1)*.43,y,z))
  if slide and not kneel:
   foot=V((s*1.42,([2.9,4.65,5.07] if s<0 else [-3.21,-3.84,-4])[row-63],1.01+(.9 if row==63 and s>0 else 0)))
  socket=V((s*.93,0,hip))
  axis=socket-foot
  fwd=axis.cross(V((1,0,0))).normalized()
  knee=foot+axis*.5+fwd*math.sqrt(max(.1,(3.88 if fall else 4.07)**2-(axis.length/2)**2))
  if kneel and s>0:knee=V((1.43,.34,1.02))
  if slide and s>0 and not kneel:knee=knee.lerp(V((1.45,.1,1.03)),[0,.36,.8][row-63])
  if vault:knee.x+=.42*max(0,hip-8)
  if drop:knee=knee.lerp(V((-3+s*.57,s*2+1,1.23)),drop)
  rod(socket,knee,1,pants,.82,1.05,True)
  rod(knee,foot,.748,pants,.74,1.09,True)
  pkt=socket.lerp(knee,.43)+V((s*.87,.02,-.7))
  pack(pkt,.46,1.22,1.22,uniform);pack(pkt+V((s*.03,0,.84)),.5,1.25,.36,plate)
  for v in [.77,.94]:band(socket,knee,v,v+.063,.82,belt)
  pill(knee+V((0,.61,-.7)),.62,.41,1.38,pads,.66)
  pack(knee+V((0,.96,-.41)),.86,.22,.79,plate)
  rod(foot,foot.lerp(knee,.35),.63,leather,.98)
  band(foot,knee,.27,.38,.69,belt)
  ankle=g.M
  pitch=(.24*arc*s-.37*max(0,s*rise)) if moving else .0
  g.M=ankle@Matrix.Translation(foot)@Matrix.Rotation(pitch,4,'X')@Matrix.Translation(-foot)
  pack(foot+V((0,.38,-1.01)),1.42,2.53,.36,rubber)
  pill(foot+V((0,.44,-.82)),.7,1.21,1.12,leather,.62)
  pill(foot+V((0,1.12,-.79)),.71,.66,.81,rubber,.7)
  if detail:
   for q in range(3):pack(foot+V((0,.63,.01+q*.24)),.75,.19,.08,buckle)
  g.M=ankle
 # Chest pitched forward, hips counterrotate against the shoulders.
 base=g.M
 pitch=.34 if running else .23 if moving else .27+.05*kick if aiming else .19
 yaw=.135*stride-.14 if moving else -.36 if aiming else -.21
 if fall:pitch,yaw=.154,-.14
 if vault:pitch=[.35,.49,.65,.68,.48,.42][row-57]
 if slide:pitch=[.38,.17,.09,.25][row-63]
 shoulder=Matrix.Translation((.27*stride+lean*2,0,hip))
 g.M=base@shoulder@Matrix.Rotation(1.54*drop+.035*stride+lean,4,'Y')@Matrix.Rotation(-pitch,4,'X')@Matrix.Rotation(yaw,4,'Z')
 if not fall:g.M=g.M@Matrix.Diagonal((.945,.965,.99,1))
 profile((0,0,-.64),2.17,1.45,6.45,uniform,[(0,.71,.69),(.12,.94,.88),(.28,.8,.8),(.64,1,1),(.84,1.08,1),(.93,.91,.94),(1,.51,.65)],.78)
 profile((0,0,1.43),2.11,1.52,3.87,plate,[(0,.93,.9),(.09,.96,.92),(.71,1.03,1),(.94,.92,.95),(1,.79,.82)],.65)
 pack((0,0,.54),4.18 if fall else 3.62,2.87,.69,belt)
 pack((0,1.43,.67),.86,.21,.43,buckle)
 pack((0,1.5,1.96),3.03,.48,2.77,pads)
 for s in [-1,1]:
  rod((s*1.19,1.47,3.25),(s*1.59,.71,5.43),.31,web);rod((s*1.59,.71,5.43),(s*1.48,-1.34,4.41),.31,web)
  pack((s*1.39,1.36,3.88),.56,.42,.48,belt)
  pack((s*1.96,.37,.35),.91,1.48,1.27,plate);pack((s*2,.36,1.28),.91,1.54,.38,web)
 for i in range(-1,2):
  pack((i*.9,1.8,1.53),.81,.65,1.47,belt)
  pack((i*.9,1.91,1.57),.81,.64,1.2,plate)
  pack((i*.9,2.02,2.44),.81,.51,.39,web)
  pack((i*.9,2.26,2.15),.24,.11,.5,belt)
 for z in (3.18,3.66,4.14):pack((0,1.79,z),2.34,.14,.17,web)
 pack((0,-1.83,1.59),3.55,1.91,3.74,belt)
 pack((0,-2.32,1.74),3.32,1.45,3.39,plate)
 pack((0,-2.8,2.22),2.32,.91,1.58,uniform)
 pack((0,-2.56,4.15),3.45,1.62,1.06,team)
 for s in [-1,1]:
  pack((s*1.06,-3.04,1.99),.31,.31,2.81,web)
  pack((s*1.06,-3.23,3.53),.37,.22,.42,black)
 rod((-1.41,-2.22,4.83),(-1.88,-2.7,8.26),.095,black,.5)
 # Head, ear protection and optics
 pack((0,.07,5.05),2.86,2.35,1.01,belt)
 neck=g.M
 scan=.16*breath if row<4 else -.09*stride
 head=(.26,.24,5.36) if fall else (.62,.58,5.05) if aiming else (.26,.28,5.36)
 g.M=neck@Matrix.Translation(head)@Matrix.Rotation(.21 if fall else pitch+.035,4,'X')@Matrix.Rotation(.16 if fall else -yaw+scan,4,'Z')
 pill((0,0,.21),1.29,1.32,2.91,skin,.82)
 pill((0,.38,.08),1.07,1.06,1.98,skin2,.71)
 pill((0,1.37,.81),.27,.33,.63,skin2)
 pill((0,.53,.01),1.17,1.11,1.35,pads,.72)
 for s in [-1,1]:pack((s*.48,1.57,.41),.32,.23,.61,gun)
 for s in [-1,1]:
  rod((s*1.31,.05,1.57),(s*.78,.97,.12),.129,belt)
  pill((s*1.33,.01,.82),.31,.59,1.39,pads,.76)
 pack((0,1.21,1.17),2.55,.65,.96,black)
 for s in [-1,1]:
  pack((s*.61,1.46,1.32),1.05,.37,.64,mat('534733',.18,.36,0))
  pack((s*.61,1.64,1.78),.77,.06,.084,solid('c6bda1'))
 profile((0,0,1.95),1.82,1.94,1.95,uniform,[(0,1,1),(.14,1,1),(.42,.95,.94),(.76,.76,.73),(.94,.48,.49),(1,.19,.19)],.94,24)
 profile((0,0,1.85),1.87,2.02,.32,black,[(0,.99,.98),(.42,1,1),(1,.97,.97)],1,20)
 profile((0,0,2.22),1.85,1.98,.74,team,[(0,1,1),(1,.95,.94)],1,24)
 for s in [-1,1]:
  pack((s*1.71,.15,2.14),.28,1.37,.42,belt)
  pack((s*1.74,.42,2.28),.28,.58,.17,team)
 pack((0,1.92,2.14),.82,.39,.66,gun)
 pack((0,2.14,2.29),.54,.16,.33,steel)
 g.M=neck
 # Carbine held at low ready, along the forearm.
 if fall:
  grip=V((1.01,2.72,3.81));ra,tilt=.62,-.36
 elif aiming:
  grip=V((.74,2.87-.46*kick,5.07))
  ra,tilt=-yaw,pitch+.098*kick
 else:
  grip=V((1.02,2.42 if running else 2.72,4.05+.16*rise+.09*breath))
  ra,tilt=-yaw+(.37 if running or vault else .065),pitch-(.59 if running else .46)+.04*rise
 R=Matrix.Rotation(ra,4,'Z')@Matrix.Rotation(tilt,4,'X')
 def rifle(y,z=0):return grip+R@V((0,y,z))
 for s in [-1,1]:
  a=V((2.21*s,.09,4.77));b=grip if s==1 else rifle(3.52 if aiming else 2.86,.1)
  elbow=V((s*(2.99 if s>0 else 2.57),1.55 if s>0 else 2.93,(3.50 if aiming else 2.06)-.25*stride*s))
  if aiming:elbow=V((2.55 if s>0 else -2.18,1.61 if s>0 else 3.15,3.12))
  if vault and s<0:
   hand=V((-2.8,[4,2.8,1,-1,-2.7,-3][row-57],6.3))
   b=neck.inverted()@base@hand
   elbow=(a+b)*.5+V((-1,0,-.66))
  rod(a,elbow,.93,uniform,.81,1.03,True)
  pill(a-V((0,0,.94)),1.01,1.08,1.82,uniform)
  band(a,elbow,.31,.46,.99,plate)
  rod(elbow,b,.72,uniform,.73,1,True)
  pill(elbow-V((0,0,.67)),.75,.8,1.31,pads)
  band(elbow,b,.69,.85,.599,leather)
  pill(b-V((0,0,.49)),.55,.66,1.12,black,.64)
 g.M=neck@Matrix.Translation(grip)@R.to_4x4()
 # QBZ-191 with full top rail and short exposed barrel, M4 with
 # stepped stock, ribbed handguard, triangular sight and tubular optic.
 pack((0,-1.75,.51),.54,2.12,.55,gun)
 pack((0,-2.28,.12),.78,1.22 if china else .85,1.02,black)
 pack((0,-2.84,.04),.76,.24,1.28,rubber)
 pack((0,.58,.24),.79,2.64,.95,black)
 rod((0,.12,.36),(0,-.28,-.73),.26,gun)
 end=4.84 if china else 4.08
 pack((0,1.72,.41),.68,end-1.72,.69,gun)
 pack((0,-.61,1.06),.54,end+.61 if china else 2.36,.16,black)
 for i in range(8):
  pack((0,1.85+i*(end-2)/7,.52),.74,.14,.33 if china else .61,black)
 rod((0,end,.74),(0,6.12,.74),.156,black)
 rod((0,5.77,.74),(0,6.37,.74),.218,gun)
 if china:
  pack((0,4.56,1.1),.25,.17,.45,black)
  pack((0,-.23,1.2),.64,1.13,.71,gun)
 else:
  for y in (3.63,4.38):rod((0,y,.83),(0,4.12,1.62),.105,black)
  pack((0,.1,1.18),.39,.81,.46,gun)
  rod((0,-.45,1.68),(0,.88,1.68),.33,black)
  rod((0,.86,1.68),(0,.94,1.68),.24,steel)
 rod((0,1,.38),(0,1.13,-.59),.42,gun)
 rod((0,1.13,-.59),(0,1.49,-1.29),.42,gun)
 pack((0,1.44,-1.39),.69,.85,.27,black)
 g.M=base

catcher()
rows=67
for row in range(rows):
 g=Mesh()
 kit(row)
 obj=g.make('pose %02d'%row)
 for col in range(16):
  if col:
   obj=obj.copy()
   S.collection.objects.link(obj)
  at(g,(col+.5)*32,row*28+20,-col*22.5,1.10)
  obj.matrix_world=g.M
camera(256,14*rows,512,28*rows,scale,'cn.png' if china else 'us.png',True)
