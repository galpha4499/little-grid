"""Blender 4.3: blender -b -P earth-next/art/render_motor.py
Then run python earth-next/art/pack_motor.py. Intermediate PNG goes in art/.
Mesh, camera and sundry parts adapted from little-front-v7/art/render*.py.
"""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.argv = ['render', 'motor', str(here), '18']
import bpy,sys,math,random,numpy as np
from mathutils import Matrix,Vector
job,out=sys.argv[1:3];spp=int(sys.argv[3]) if len(sys.argv)>3 else 32
EL=math.radians(35);SY=1/math.sin(EL);CZ=1/math.cos(EL)
random.seed(7);rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';C=S.cycles;C.samples=spp;C.use_denoising=False;C.use_adaptive_sampling=True;C.adaptive_threshold=.07;C.adaptive_min_samples=min(spp,4);C.max_bounces=4;C.diffuse_bounces=2;C.glossy_bounces=2;S.render.threads_mode='AUTO'
S.view_settings.view_transform='Standard'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.52,.70,1.0,1);bg.inputs[1].default_value=.76
L=bpy.data.lights.new('sun','SUN');L.energy=3.95;L.angle=.068;L.color=(1,.88,.66);lo=bpy.data.objects.new('sun',L);S.collection.objects.link(lo)
lo.rotation_euler=Vector((-.74,-.31,-1.02)).to_track_quat('-Z','Y').to_euler()   # light from the right, shadows fall left
def lin(c):
    if isinstance(c,str):c=[int(c[i:i+2],16)/255 for i in (0,2,4)]
    return [v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]
MATS={}
def mat(c,rough=.8,metal=0,vary=.16,scale=.35,glow=0):
    k=(c,rough,metal,vary,scale,glow)
    if k in MATS:return MATS[k]
    m=bpy.data.materials.new(c);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    base=lin(c)
    if vary:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=5
        g=n.nodes.new('ShaderNodeNewGeometry');n.links.new(g.outputs['Position'],t.inputs['Vector'])
        r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
        r.color_ramp.elements[0].color=[v*(1-vary*1.6) for v in base]+[1];r.color_ramp.elements[1].color=[min(1,v*(1+vary)) for v in base]+[1]
        n.links.new(t.outputs['Fac'],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color'])
    else:b.inputs['Base Color'].default_value=base+[1]
    if glow:b.inputs['Emission Color'].default_value=base+[1];b.inputs['Emission Strength'].default_value=glow
    MATS[k]=m;return m
class Mesh:
    'Collects simple solids into one object.'
    def __init__(s):s.v=[];s.f=[];s.m=[];s.mats=[];s.M=Matrix.Identity(4);s.smooth=[]
    def add(s,vs,fs,m,smooth=False):
        if m not in s.mats:s.mats.append(m)
        k=len(s.v);i=s.mats.index(m);s.v+=[tuple(s.M@Vector(p)) for p in vs]
        for f in fs:s.f.append([k+j for j in f]);s.m.append(i);s.smooth.append(smooth)
    def box(s,x,y,z,w,d,h,m,top=1,topy=None):
        'z is the underside. top<1 tapers.'
        ty=top if topy is None else topy;a,b=w/2,d/2
        s.add([(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z),(x-a*top,y-b*ty,z+h),(x+a*top,y-b*ty,z+h),(x+a*top,y+b*ty,z+h),(x-a*top,y+b*ty,z+h)],
          [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def cyl(s,x,y,z,r,h,m,r2=None,n=20,axis='z'):
        r2=r if r2 is None else r2;P=[];q={'z':lambda a,b,c:(x+a,y+b,z+c),'y':lambda a,b,c:(x+a,y+c,z+b),'x':lambda a,b,c:(x+c,y+a,z+b)}[axis]
        for c,rr in ((0,r),(h,r2)):
            for i in range(n):P.append(q(rr*math.cos(i*2*math.pi/n),rr*math.sin(i*2*math.pi/n),c))
        F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        s.add(P,F,m,True);s.add(P,[tuple(range(n))[::-1],tuple(range(n,2*n))],m)
    def dome(s,x,y,z,r,m,h=1,n=20,k=7):
        P=[];F=[]
        for j in range(k+1):
            a=j/k*math.pi/2
            for i in range(n):P.append((x+r*math.cos(a)*math.cos(i*2*math.pi/n),y+r*math.cos(a)*math.sin(i*2*math.pi/n),z+r*h*math.sin(a)))
        for j in range(k):
            for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        s.add(P,F,m,True)
    def gable(s,x,y,z,w,d,h,m,wall,o=1.2):
        'Ridge along x, overhang o.'
        a,b=w/2+o,d/2+o
        s.add([(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z),(x-a,y,z+h),(x+a,y,z+h)],[(0,1,5,4),(2,3,4,5),(3,2,1,0)],m)
        a=w/2;b=d/2;s.add([(x-a,y-b,z),(x-a,y+b,z),(x-a,y,z+h*.92),(x+a,y-b,z),(x+a,y+b,z),(x+a,y,z+h*.92)],[(0,2,1),(3,4,5)],wall)
    def make(s,name='o',bevel=0):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f)
        for m in s.mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',s.smooth);me.update()
        o=bpy.data.objects.new(name,me);S.collection.objects.link(o)
        if bevel:b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=1;b.limit_method='ANGLE'
        return o
def at(g,x,y,yaw=0,k=1,z=0):
    'Work at a ground position given in game coordinates.'
    g.M=Matrix.Translation((x,-y*SY,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(k,4)
# ---------------------------------------------------------------- materials
stone=mat('d3b583');stone2=mat('bb9864');pale=mat('e8d7ad');brick=mat('a8603f');brick2=mat('8c5138');white=mat('e9e4d4',vary=.06);wood=mat('80603c',scale=1.2);dark=mat('38342f');soot=mat('4b443d')
tile=mat('ad5232',scale=1.4,vary=.3);tile2=mat('91452f',scale=1.4,vary=.3);slate=mat('66707a',scale=1.2,vary=.25);conc=mat('b9b19d');conc2=mat('9a9384');glassb=mat('4d8794',.12,.55,.12);glassd=mat('2f4d5a',.15,.4,.1);win=mat('33454d',.2,.3,0);gold=mat('d9a53a',.35,.8,.1);steel=mat('8b9296',.4,.6,.15);steel2=mat('5d666b',.5,.5,.2);green=mat('7f8a52');asphalt=mat('6d6a62')
TEAM=[(mat('117bf2',.55,vary=.08),mat('1648a5',.55,vary=.08)),(mat('f03925',.55,vary=.08),mat('8f211b',.55,vary=.08))]
HULL=[mat('446fa2',.55,vary=.1),mat('b74736',.55,vary=.1)]

def camera(cx,cy,w,h,scale,name,transparent=False,top=False):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(w,h);c.clip_end=9000;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o
    t=Vector((cx,-cy*(1 if top else SY),0))
    if top:o.location=t+Vector((0,0,2500));o.rotation_euler=(0,0,0)
    else:o.location=t+Vector((0,-math.cos(EL),math.sin(EL)))*2500;o.rotation_euler=(math.pi/2-EL,0,0)
    S.render.resolution_x=round(w*scale);S.render.resolution_y=round(h*scale);S.render.film_transparent=transparent
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA' if transparent else 'RGB';S.render.filepath=out+'/'+name
    bpy.ops.render.render(write_still=True)
def catcher(z=0):
    g=Mesh();g.add([(-4000,-6000,z),(4000,-6000,z),(4000,6000,z),(-4000,6000,z)],[(0,1,2,3)],white);o=g.make('floor');o.is_shadow_catcher=True

L.angle=.11;L.energy=4.25;bg.inputs[1].default_value=.82;C.adaptive_threshold=.03;C.max_bounces=3

def prism(g,z,h,m,pts,top=1,cx=0,cy=0):
    n=len(pts);v=[(cx+x,cy+y,z) for x,y in pts]+[(cx+x*top,cy+y*top,z+h) for x,y in pts]
    g.add(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def octo(w,d,c):a,b=w/2,d/2;return [(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)]

def heli_c(g,c,c2):
    g.M=g.M@Matrix.Translation((0,0,15));g.dome(0,3,0,5.2,c,1);g.box(0,0,-3.6,8,22,8,c,.7,.8);g.box(0,8.5,0,6,7,4,glassd,.7,.6);g.box(0,-17,.6,2.6,20,3,c,.8);g.box(0,-26,0,1.4,5,9,c2);g.cyl(1.4,-26,6,3.6,.4,steel,axis='x',n=12)
    for x in (-9,9):g.box(x*.6,1,-1.6,9,4,1.2,c2);g.cyl(x,-3,-3,1.8,9,green,axis='y',n=12);g.box(x*.55,1,-6,.8,18,.8,dark)
    g.cyl(0,0,4,1,3.4,steel2)


paint = mat('657886', .57, .28, .38, 1.3)
panel = mat('485965', .64, .23, .26, 1.6)
rim = mat('a3acaa', .48, .38, .23, 2)
rubber = mat('171c21', .87, 0, .12)
gun = mat('303a43', .45, .44, .16)
trim = mat('1189ff', .5, .08, .08)
lamp = mat('ffda86', glow=1.5)
tail = mat('ed4e20', glow=.7)
canvas = mat('aa916b', .95, 0, .25, 1.3)
sides = (-1,1)

def plate(x,y,z,w,d,h,m,cut=.55,taper=.94):
    prism(g,z,h,m,octo(w,d,min(cut,w*.45,d*.45)),taper,x,y)

def wheel(side,x,y,r,width):
    for reach,radius,m in [(0,r,rubber),(.17,r*.72,steel),(.3,r*.53,gun),(.44,r*.29,rim)]:
        edge=x+reach
        g.cyl(side*edge-(width if side>0 else 0),y,r+.12,radius,width,m,n=14,axis='x')

def hatch(x,y,z,r):
    for dz,k,m in [(0,1,rubber),(.34,.91,rim),(.56,.78,panel)]:
        g.cyl(x,y,z+dz,r*k,.4,m,n=12)
    g.box(x,y,z+.95,r,.5,.4,steel)

def howitzer():
    # A self-propelled howitzer reads by its tall box turret set well back and a long raised barrel with a muzzle brake.
    y=-5.5;roof=17.2
    plate(0,y,9,13.8,15.5,roof-9,paint,1.4,.97)
    for d in sides:
        plate(d*6.95,y-1,10.2,.5,10,5.2,panel,.2,.98)
        plate(d*7.05,y-1,15.2,.4,10,.8,trim,.1)
        g.box(d*7.2,y+3.4,11,.4,2.6,3.6,gun)
    plate(0,y-8.2,9.6,11,1.6,6.2,panel,.4,.98)
    for x in (-3.6,0,3.6):g.box(x,y-9.1,10.6,2.6,.3,3.8,gun)
    g.box(0,y+4.4,roof-.1,9,2.2,.31,trim)
    hatch(-3,y-2.5,roof-.1,2.1)
    hatch(3,y-3.5,roof-.1,1.7)
    g.box(3.2,y+1.6,roof,2.2,2.2,1.2,gun)
    g.cyl(-4.6,y-6,roof-.6,.22,6.5,gun,n=6)
    plate(0,y+7.4,10.4,6.6,1.4,5.4,panel,.6)
    for d in sides:g.box(d*4.2,13.4,6.6,1.4,1.4,3.2,gun)
    g.box(0,13.4,9.6,8.6,1.4,.8,gun)
    keep=g.M
    g.M=keep@Matrix.Translation((0,y+7.6,13.4))@Matrix.Rotation(math.radians(31),4,'X')
    length=27.5
    plate(0,.6,-2,5.4,4.2,4,panel,1)
    for pos,r,h,m in [(1.5,1.3,length-1.5,gun),(2.5,1.75,4,steel),(9,1.55,4.5,gun),(length-3.6,1.5,.8,rim)]:
        g.cyl(0,pos,0,r,h,m,n=12,axis='y')
    g.box(0,length-1.4,-1.3,3.4,2.6,2.6,gun)
    for z in (-.85,.85):g.box(0,length-1.4,z-.35,3.6,1.6,.5,rubber)
    g.cyl(0,length+.1,0,1.1,.08,rubber,n=12,axis='y')
    g.M=keep

def tracked(kind):
    heavy = kind=='heavy'
    arty = kind=='gun'
    plate(0,0,2.6,15,29,5,panel,2)
    plate(0,0,6.6,17,29,2,paint,2,.87)
    for d in sides:
        x=d*8
        plate(x,0,.2,5,29,5,rubber,1)
        for j in range(6):
            wheel(d,10.35,j*4.73-11.825,2.24,3)
        for end in sides:
            for j in range(4):
                g.box(x,end*(14.2+.25*(j%2)),1+j*1.23,4.8,1,.62,gun)
            g.box(x,end*14.8,5.8,2.4,1,1.2,lamp if end>0 else tail)
        plate(x,0,5,5.4,30,1.6,gun)
        for j in range(5):
            y=(j-2)*5.76
            col=trim if j==2 or (heavy and j==0) else paint
            plate(x,y,6.35,5.1,5.54,1.25,col)
            plate(d*10,y,3.65,1.9,5.45,3.3,col,.42,.87)
            g.box(d*10.9,y,6.46,.34,4.5,.38,rim)
        plate(x,10,7.55,4.5,3,.35,trim)
        if heavy:
            for j in range(4):
                plate(d*8.2,j*5-8,7.5,3.9,4.72,2,panel if j%3 else trim)
    plate(0,-11,8.4,11,6,.64,rubber)
    for j in range(5):
        g.box(0,-13.4+1.16*j,9,9,.46,.47,steel)
    hatch(-3,9,8.5,1.8)
    g.cyl(0,-1,8.4,6.4,1,gun)
    if arty:return howitzer()
    y=-3 if arty else -1
    roof=15 if arty else 13.5
    plate(0,y,9,14 if heavy else 13.6,14,roof-9,paint,2.6,.78 if not arty else .92)
    for d in sides:
        plate(d*5.9,y,9.7,2.6,9,2.8,panel,1,.7)
        plate(d*5.9,y,12.4,2.4,4,.6,trim)
    plate(0,y-6.7,10,9,2.5,2.7,canvas)
    for x in (-3,3):
        g.box(x,y-6.7,12.6,.65,2.4,.3,gun)
    g.box(0,y+2,roof-.09,9.6,2.15,.31,trim)
    hatch(-2.45,y-1.65,roof-.1,2.3)
    plate(2.6,y-1,roof-.2,3.1,3.4,1.6,gun)
    g.box(2.6,y+.75,roof+.3,2.4,.42,.79,lamp)
    g.cyl(-4.4,y-4.3,roof-.65,.23,7,gun,n=6)
    # Elevate the howitzer around its trunnion. Keep the muzzle within its cell.
    keep=g.M
    g.M=keep@Matrix.Translation((0,3,12 if arty else 11))@Matrix.Rotation(math.radians(24 if arty else 2),4,'X')
    length=25.9 if arty else 20
    plate(0,1,-1.9,5,5,4,panel,1)
    for pos,r,h,m in [(2,1.24,length-2,gun),(3,1.78,5,steel),(6,1.83,2,trim),
                      (length-5,1.46,1,rim),(length-3,1.93,3,gun),(length-.6,1.96,.57,steel),(length,1.35,.08,rubber)]:
        g.cyl(0,pos,0,r,h,m,n=12,axis='y')
    g.M=keep

def road(kind):
    long=kind in ('truck','van','mlrs','sam')
    f=10 if long else 6.2
    plate(0,0,2.6,13,31 if long else 23,3,gun)
    for d in sides:
        for y in ([-11,-4,4,11] if kind in ('mlrs','sam') else [-10,-3,10] if long else [-7,7]):
            wheel(d,7.9,y,3,3)
        plate(d*7,0,5.3,2.4,30 if long else 22,1.35,trim)
        for end in sides:
            g.box(d*5.2,end*(15.45 if long else 11.4),4.6,2,1.25,1.4,lamp if end>0 else tail)
    plate(0,f,5.4,13.6,10,3,paint,1)
    plate(0,f-1.7,8.3,12.5,6.9,3.65,glassd,1,.81)
    plate(0,f-1.7,11.8,11.5,6.2,.85,paint)
    g.box(0,f+1.25,8.35,.65,1.2,3.6,steel)
    plate(0,f+3.3,8.3,10,2.3,.5,trim)
    plate(0,f-1.7,12.6,6.7,4,.33,trim)
    for j in range(3):
        g.box(0,f+5,5+j*.92,6.5,.5,.49,rubber)
    plate(0,-5.6,5.4,13,19 if long else 11,1.5,panel)
    if kind in ('sam','mlrs'):
        g.cyl(0,-6,6.8,4,3,steel)
        keep=g.M
        g.M=keep@Matrix.Translation((0,-6,11))@Matrix.Rotation(math.radians(25),4,'X')
        plate(0,0,-1,14,17,1.3,gun)
        if kind=='mlrs':
            for d in sides:
                x=d*3.65
                plate(x,0,0,6.9,19,7.4,paint,1)
                for y in (-7,0,7):
                    plate(x,y,7.25,6.5,3 if not y else 1,.5,trim if not y else steel)
                for end in sides:
                    g.box(x,end*9.38,.55,5.9,.52,6,gun)
                    for i in (-1,1):
                        for z in (1.7,3.7,5.7):
                            g.cyl(x+i*1.36,end*9.7-.24,z,.94,.6,rubber,n=10,axis='y')
        else:
            for x in (-5.25,-1.75,1.75,5.25):
                for y,r,h,m in [(-10,1.6,19,white),(-10.2,1.36,.5,gun),(-7,1.69,.9,steel),(-1,1.68,3,trim),(7,1.66,.75,steel)]:
                    g.cyl(x,y,2,r,h,m,n=12,axis='y')
                g.cyl(x,9,2,1.55,3,white,.18,12,'y')
        g.M=keep
    elif kind=='atgm':
        plate(0,-4,6.8,11,9,3,paint)
        g.box(0,-4,10,10,1.7,2.58,trim)
        for x in (-3.6,0,3.6):
            for y,r,h,m in [(-10,1.59,12,panel),(-9,1.7,2,trim),(-.8,1.7,1,rim),(-10.2,1.26,.4,rubber)]:
                g.cyl(x,y,11,r,h,m,n=12,axis='y')
    elif kind in ('truck','van'):
        for y in (-10,-1):
            plate(0,y,6.8,13,8.6,7,canvas if kind=='truck' else wood,1.5,.88)
            for d in sides:
                g.box(d*4,y,13.7,.85,8.6,.45,gun)
            g.box(0,y,13.75,11.7,2,.45,trim)
            if kind=='van':
                g.box(0,y,14.2,2,6,.35,white)
                g.box(0,y,14.2,6,2,.35,white)
    elif kind=='merchant':
        plate(0,-4.8,6.6,13,12,5,white,1)
        plate(0,-4.8,11.55,11,3,.4,trim)
        g.cyl(0,-4.8,12,2.8,.7,gold)
    else:
        plate(0,-4.8,6.6,12,11,4,paint,1)
        hatch(0,-3,10.5,3)
        g.cyl(-4,-8,10,.23,10,gun,n=6)
        if kind=='general':
            g.box(-1,-8,16,6,.5,4,trim)
            g.dome(0,-3,11.5,3.25,white,.75)
        else:
            plate(0,-3,11.7,6,6,2,trim,1)
            g.cyl(0,-2,13,.76,13,gun,n=10,axis='y')
            g.cyl(0,-11,7,3,1.4,rubber,n=14,axis='y')

catcher()
for row,kind in enumerate('atgm scout tank heavy gun mlrs sam truck general van merchant heli'.split()):
    g=Mesh()
    if kind in ('tank','heavy','gun'):
        tracked('tank' if kind=='heavy' else kind)
    elif kind=='heli':
        heli_c(g,paint,trim)
        plate(0,11,-2.5,7,11,4.6,glassd,2.8,.69)
        plate(0,10,1.9,6,5,.6,trim)
        g.box(0,13,1.7,.48,6,.8,steel)
        g.cyl(0,15,-3.1,1.3,2,gun)
        g.box(0,-25,7,1.7,4,.8,trim)
        for d in sides:
            g.cyl(d*3.5,-9,3,1.85,9,panel,n=12,axis='y')
            g.cyl(d*3.5,-9.3,3,1.35,.45,rubber,n=12,axis='y')
            plate(d*7,1,-.6,5,3,.45,paint)
            g.box(d*4.6,2,-5,1,1,4,gun)
        g.box(0,-18,.5,3,3,3.4,trim)
        g.cyl(0,0,7,2,.8,rim)
    else:
        road(kind)
    model=g.make(kind,.15)
    # Link all bearings to the same mesh. Sheet coordinates are twice world units.
    scale={'heli':.9}.get(kind,1)
    for j in range(16):
        obj=model if not j else model.copy()
        if j: S.collection.objects.link(obj)
        obj.location=(48+96*j,-(36+64*row)*SY,0)
        obj.rotation_euler.z=-j*math.pi/8
        obj.scale=(scale,)*3
camera(768,384,1536,768,2,'motor.png',True)
