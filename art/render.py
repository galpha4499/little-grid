import bpy as B,math,random as R
from mathutils import Vector
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
R.seed(32)
dark='252e38';steel='596772';white='f6e8c6';rust='c04421';brass='ffad1a';blue='276faf';glass='123044';ice='71efff';silver='afbdba'
mats={};meshes={}
def material(c):
 if c not in mats:
  m=B.data.materials.new(c);m.use_nodes=True
  n=m.node_tree.nodes.get('Principled BSDF')
  n.inputs[0].default_value=[(a/255)**2.2 for a in bytes.fromhex(c)]+[1]
  n.inputs['Roughness'].default_value=.44
  mats[c]=m
 return mats[c]
def obj(k,x,y,z,w,d,h,c,rot=(0,0,0)):
 if k not in meshes:
  if k==0:B.ops.mesh.primitive_cube_add(size=1)
  elif k==1:B.ops.mesh.primitive_cylinder_add(vertices=16,radius=.5,depth=1)
  elif k==2:B.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.5)
  else:B.ops.mesh.primitive_cone_add(vertices=10,radius1=.5,radius2=.04,depth=1)
  a=B.context.object;meshes[k]=a.data;a.data.materials.append(material(c))
 else:
  a=B.data.objects.new(c,meshes[k]);s.collection.objects.link(a)
 a.material_slots[0].link='OBJECT';a.material_slots[0].material=material(c)
 a.location=(X+x*.99+y*.14,Y+y*.99-x*.14,z);a.scale=(w,d,h);a.rotation_euler=rot;a.rotation_euler.z-=.14
 if k==0 and min(w,d,h)>1.2:
  b=a.modifiers.new('edge','BEVEL');b.width=.055
 return a
def box(*a):return obj(0,*a)
def cyl(x,y,z,w,h,c):return obj(1,x,y,z,w,w,h,c)
def rod(a,b,r,c):
 v=Vector(b)-Vector(a);obj(1,*((Vector(a)+Vector(b))/2),r,r,v.length,c,v.to_track_quat('Z','Y').to_euler())
def hall(x,y,w,d,h,c):
 box(x,y,h/2+1,w,d,h,c);box(x,y,h+1,w+1,d+1,2,dark);box(x,y,h+2,w-1,d-1,1,silver)
 for j in range(int(w/4)):box(x-w/2+2+j*4,y-d/2,h-3,2.8,1,4,glass)
def fan(x,y,z,r):
 cyl(x,y,z,r,2,dark);cyl(x,y,z+1,r*.72,1,steel)
 for j in range(4):box(x,y,z+2,r*.85,.85,.6,dark,(0,0,j*.785))
 cyl(x,y,z+2,2,1,silver)
for i in range(16):
 X=(i%4-1.5)*56;Y=(1.5-i//4)*56*2**.5-15
 if i<7:
  box(0,0,1,42,40,3,dark);box(0,0,3,40,38,2,steel)
  for x in [-18,18]:
   for y in [-16,16]:cyl(x,y,4,3,2,brass)
 if i==0:
  hall(-5,-6,27,19,16,rust);fan(-10,-5,19,10)
  for x in [-11,4]:
   cyl(x,9,10,13,16,dark)
   for j in range(5):cyl(x,9,19+4.4*j,9-j*.6,5,rust if j%2==0 else white)
   cyl(x,9,40,7,2,dark)
  for y in [-11,0,11]:
   cyl(13,y,11,8,15,silver);cyl(13,y,18,9,2,brass)
  for x in [-2,3,8]:rod((x,-13,5),(x,-13,22),2,brass)
 if i==1:
  for x,y in [(-9,6),(8,-4)]:
   for j in range(16):cyl(x,y,5+2*j,12+((j-10)/5)**2*2.6,2.1,rust if j in [13,14] else white if j>2 else steel)
   cyl(x,y,36,13,1,dark)
  hall(-10,-12,16,10,11,blue)
  obj(2,11,11,10,17,17,19,silver)
 if i==2:
  for x in [-14,14]:
   box(x,0,9,8,32,11,brass)
   for j in range(7):box(x,j*4-12,15,7,2,1,dark)
   for y in [-12,12]:rod((x,y,13),(x,0,33),4,brass)
  cyl(0,0,11,17,16,steel);cyl(0,0,18,19,4,brass);cyl(0,0,26,6,14,dark)
  box(0,0,33,33,8,6,brass);fan(0,0,37,12)
 if i==3:
  for x in [-10,10]:
   cyl(x,1,12,16,18,blue);cyl(x,1,20,17,3,white);fan(x,1,22,12)
   rod((x,-14,8),(x,-4,8),6,silver)
  rod((-16,-14,8),(16,-14,8),7,ice);cyl(0,-14,14,7,4,rust)
 if i==4:
  for y in [-9,10]:
   for x in range(-15,16,6):
    for j in range(3):box(x,y+5*j-5,11+2*j,5.8,5.1,1.6,['16346c','2356b3','4584dc'][j],(.38,0,0))
   for x in [-18,0,18]:rod((x,y-8,10),(x,y+8,16),1,white)
 if i==5:
  for x in [-12,0,12]:
   box(x,0,14,11,29,22,'368573');box(x,0,26,11,30,3,white)
   for y in [-9,9]:cyl(x,y,29,5,4,rust if y>0 else dark)
   for j in range(4):box(x,-15,9+j*4,8,1,2,dark)
 if i==6:
  for y in [-9,9]:
   hall(0,y,34,15,22,white)
   for x in [-11,0,11]:fan(x,y,25,10)
 if i==7:
  for x in [-1,1]:
   for y in [-1,1]:
    rod((x*13,y*8,0),(0,0,44),2.5,steel)
    for j in range(3):rod((x*(12-j*3),y*(7-j*2),j*11),(-x*(9-j*3),y*(5-j*2),11+j*11),1.4,silver)
  for z,w in [(31,34),(39,41)]:
   box(0,0,z,w,4,3,dark)
   for x in [-1,1]:cyl(x*(w/2-3),0,z+2,5,5,brass)
 if 8<=i<12:
  h=[11,16,23,31][i-8];w=[24,30,34,34][i-8]
  hall(0,0,w,24,h,white)
  for j in range(1,(h-3)//8):
   for x in [-12,-6,6,12]:box(x,-12,h-3-j*8,4,1,5,glass)
  box(0,-12,4,6,2,9,'67392b')
  if i<11:
   for x in [-11,-5,1,7,13]:rod((x,-15,h+2),(x,0,h+10),.75,white)
   for a in [-1,1]:
    box(0,a*7,h+6,w+4,18,3,[rust,'276478','d26626'][i-8],(-a*.5,0,0))
   box(0,0,h+10,w+5,3,3,dark);box(7,4,h+11,5,5,11,'895043')
  else:fan(-7,0,h+3,11);box(7,2,h+5,10,13,7,steel)
 if i>=12:
  for x,y,f in [(-7,5,1),(9,-4,.76),(-8,-12,.52)]:
   cyl(x,y,8,4,16,'58341a')
   for j in range(4):
    c=[['163e35','205444','397048','72a039'],['284228','55731e','8a9f29','b9be42'],['663914','ae5118','de8218','ffc03e'],['122f31','185244','267057','50904c']][i-12][j]
    w=(26-4*j)*f
    obj(3 if i in [12,15] else 2,x,y,(14+j*5)*f,w,w,24*f,c,(0,0,j*.7))
B.ops.object.camera_add(location=(0,-400,400),rotation=(math.pi/4,0,0));s.camera=B.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=224
B.ops.object.light_add(type='SUN',rotation=(.58,-.72,-.15));B.context.object.data.energy=4.2;B.context.object.data.angle=.18
s.world=B.data.worlds.new('sky');s.world.color=(.31,.39,.54)
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.max_bounces=2
s.render.resolution_x=s.render.resolution_y=512;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.filepath='//atlas.png'
s.view_settings.view_transform='Standard'
import os
s.render.filepath=os.path.abspath('atlas.png')
B.ops.render.render(write_still=True)
