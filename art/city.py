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
gold='ffc65a'
# Six tall cells: two towers, three skyscrapers and the data bank. Row two repeats them with lit windows.
def windows(w,d,z0,z1,c,step=6,lit=False,gap=6):
 z=z0
 while z<z1:
  n=int((w-4)//gap)
  for j in range(n):
   on=lit and R.random()<.72
   box((j-(n-1)/2)*gap,-d/2,z,gap-2,1,step-2.4,gold if on else c)
  m=int((d-4)//gap)
  for j in range(m):
   on=lit and R.random()<.72
   box(w/2,(j-(m-1)/2)*gap,z,1,gap-2,step-2.4,gold if on else c)
  z+=step
def core(w,d,z,h,c):
 box(0,0,z+h/2,w,d,h,c);box(0,0,z+h,w+1.4,d+1.4,1.6,dark);box(0,0,z+h+1,w-1.4,d-1.4,1,silver)
for i in range(12):
 k=i%6;on=i>5;X=(k-2.5)*56;Y=(-54.6+56*2**.5) if not on else (-54.6-56*2**.5);R.seed(40+k)
 if k<2:
  c=['f6e8c6','c8d6dc'][k];t=['c04421','276faf'][k]
  core(36,28,0,9,steel);core(31,24,9,42,c)
  windows(31,24,15,49,glass,6.5,on)
  for z in (22,35):box(0,0,z,32,25,1.2,t)
  box(0,-14,4.5,8,2,8,'67392b');box(0,-15,9,13,4,1.4,t)
  fan(-7,3,53,10);box(7,2,56,10,11,8,steel);cyl(10,-7,55,6,7,t)
 elif k<5:
  c=['3f6f9e','2f7d78','b9834f'][k-2];g=['123044','10383c','4a2b1f'][k-2];t=['ffad1a','71efff','f6e8c6'][k-2]
  core(38,30,0,10,'d8d2bf');windows(38,30,5,9,glass,6,on)
  core(31,25,10,44,c);windows(31,25,15,53,g,5.4,on,5)
  core(23,19,54,22,c);windows(23,19,59,75,g,5.4,on,5)
  for x in (-15.2,15.2):box(x,-12.2,33,1.4,1.4,46,t)
  box(0,-15,4.5,9,2,9,g);box(0,-16.4,10,15,4,1.4,t)
  if k==2:cyl(0,0,80,9,6,steel);rod((0,0,82),(0,0,100),1.6,silver);obj(2,0,0,100,3,3,3,'ff5545')
  if k==3:cyl(0,0,79,15,3,dark);cyl(0,0,81,11,1,'d9efe4');box(0,0,82,6,1.4,.8,t);box(-2.4,0,82,1.2,6,.8,t);box(2.4,0,82,1.2,6,.8,t)
  if k==4:obj(3,0,0,87,20,20,18,'276478');rod((0,0,94),(0,0,104),1.2,brass)
 else:
  box(0,0,1,42,40,3,dark);box(0,0,3,40,38,2,steel)
  for x in [-18,18]:
   for y in [-16,16]:cyl(x,y,4,3,2,brass)
  for x in (-12,0,12):
   box(x,1,17,10.5,28,28,'2b3f63');box(x,1,31.5,10.5,29,2.4,'d7e3ea')
   for j in range(6):box(x,-13.2,7+j*4,7.6,1,2,'71efff' if on or j%2==0 else '3fa9c9')
   cyl(x,6,34,6,3,dark);cyl(x,-5,34,3,4,'71efff')
  rod((-18,-16,7),(18,-16,7),3.2,'71efff')
B.ops.object.camera_add(location=(0,-400,400),rotation=(math.pi/4,0,0));s.camera=B.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=336
B.ops.object.light_add(type='SUN',rotation=(.58,-.72,-.15));B.context.object.data.energy=4.2;B.context.object.data.angle=.18
s.world=B.data.worlds.new('sky');s.world.color=(.31,.39,.54)
s.world.use_nodes=True;w=s.world.node_tree;g=w.nodes.get('Background') or w.nodes.new('ShaderNodeBackground');g.inputs[0].default_value=(.31,.39,.54,1)
q=next((n for n in w.nodes if n.type=='OUTPUT_WORLD'),None) or w.nodes.new('ShaderNodeOutputWorld');w.links.new(g.outputs[0],q.inputs[0])
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.max_bounces=2
s.render.resolution_x=768;s.render.resolution_y=512;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.filepath='//city.png'
s.view_settings.view_transform='Standard'
import os
s.render.filepath=os.path.abspath('city.png')
B.ops.render.render(write_still=True)
