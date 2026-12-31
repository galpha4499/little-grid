"""Blender 4.3: blender -b -P earth-next/art/render_motor.py
Then run python earth-next/art/pack_motor.py. Intermediate PNGs go in art/.
Mesh, camera and sundry parts adapted from little-front-v7/art/render*.py.
"""
from pathlib import Path
from contextlib import contextmanager
import sys
here = Path(__file__).resolve().parent
sys.argv = ['render', 'motor', str(here), '32']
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
    g.M=keep@Matrix.Translation((0,y+7.6,12.6))@Matrix.Rotation(math.radians(27),4,'X')
    length=24.8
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


@contextmanager
def pose(x,y,z,rx=0,ry=0,rz=0):
    base=g.M
    g.M=base@Matrix.Translation((x,y,z))
    for angle,axis in zip((rz,ry,rx),'ZYX'):
        if angle:g.M=g.M@Matrix.Rotation(math.radians(angle),4,axis)
    try:yield
    finally:g.M=base

def rod(a,b,r,m):
    delta=Vector(b)-Vector(a)
    with pose(*a):
        g.M=g.M@delta.to_track_quat('Z','Y').to_matrix().to_4x4()
        g.cyl(0,0,0,r,delta.length,m,n=8)

shade=mat('1c3039',.22,.38,.05)
enamel=mat('c2c1ae',.49,.16,.12)
khaki=mat('797359',.8,.1,.26)
strap=mat('4a4537')
ochre=mat('d99d41',.6)
def cab(kind,long):
    # Split windshield and a sloping engine cover on the light chassis.
    # Taller forward-control cab on the launcher carriers.
    civil=kind in ('merchant','van')
    forward=kind in ('mlrs','sam','van')
    colour=enamel if civil else paint
    end=15 if long else 11.2
    y=8.3 if long else 4.5
    depth=6.9 if not forward else 9
    if forward:y+=1
    plate(0,y,5.4,13.6,depth+.84,2.98,colour,1.08)
    plate(0,y,8.27,12.5,depth,3.65,shade,.85,.82)
    plate(0,y,11.8,11.5,depth-.7,.85,colour,.86)
    for d in sides:
        for e in sides:
            rod((d*5.63,y+e*(depth/2-.36),8.19),
                (d*4.76,y+e*(depth*.41-.34),11.99),.42,colour)
        rod((d*6.18,y-.85,8.22),(d*5.09,y-.85,12),.29,colour)
        g.box(d*6.61,y,6.72,.35,depth-.5,1.24,trim)
        g.box(d*6.64,y-1.76,7.94,.29,1.31,.3,gun)
        g.box(d*7.23,y+depth*.35,8.65,.92,.76,1.87,gun)
        rod((d*6,y+depth*.32,8.4),(d*7.2,y+depth*.35,9.2),.2,steel)
    rod((0,y+depth/2,8.25),(0,y+depth*.41,12),.26,steel)
    plate(0,y+.45,12.58,8.35,2.45,.35,trim,.37)
    for x in (-4.3,4.3):g.box(x,y,12.58,.31,depth-2,.22,rim)
    with pose(0,end,5.4,8):
        plate(0,-1.98,0,11.24,4.2,2.64,colour,.82,.92)
        if not forward:
            plate(0,-2.05,2.61,5.37,2.52,.2,gun,.3)
            for j in range(3):g.box(0,-2.9+j*.85,2.79,4.96,.29,.16,steel)
    g.box(0,end+.2,4.52,7.1,.4,3.22,rubber)
    if long:
        for j in range(3):g.box(0,end+.47,4.93+j,6.8,.21,.3,steel)
    else:
        for j in range(-3,4):g.box(j,end+.46,4.77,.41,.22,2.66,steel)
    for d in sides:
        g.box(d*5.2,end+.37,5,2,.9,1.24,lamp)
        g.box(d*5.52,end+.42,6.37,1.06,.58,.54,ochre)

def road(kind):
    long=kind in ('truck','van','mlrs','sam')
    end=15.45 if long else 11.4
    plate(0,0,2.6,13,31 if long else 23,3,gun)
    axles=([-11,-4,4,11] if kind in ('mlrs','sam') else [-10,-3,10] if long else [-7,7])
    for e in sides:
        plate(0,e*end,2.83,14.45,1.25,1.45,gun,.4)
        for d in sides:
            if e<0:g.box(d*5.2,-end,4.6,2,1.25,1.4,tail)
            g.box(d*4.36,e*end,3.14,1.35,1.25,.52,rim)
    for d in sides:
        for y in axles:
            wheel(d,7.9,y,3,3)
            for a in range(0,360,45):
                with pose(d*7.94,y,3.12,rx=a):
                    g.box(0,0,1.41,.19,.42,1.45,rubber)
            # Folded mudguards follow the tyres instead of a solid side plank.
            plate(d*6.96,y,6.14,2.48,4.39,.61,paint,.32)
            for e in sides:
                with pose(d*6.96,y+e*2.06,6.51,rx=-e*43):
                    g.box(0,e*1.08,-.36,2.33,2.24,.59,panel)
        plate(d*6.99,0,5.21,1.05,30 if long else 22,1.04,trim,.29)
        plate(d*6.74,2 if long else 0,2.1,2.12,4 if long else 6.4,2.47,panel,.47)
        g.box(d*7.58,2 if long else 0,2.48,.54,4 if long else 6,.53,steel)
    cab(kind,long)
    plate(0,-5.6,5.4,13,19 if long else 11,1.5,panel)
    if kind in ('sam','mlrs'):
        g.cyl(0,-6,6.8,4,3,steel)
        for d in sides:
            rod((d*5.2,.4,6.58),(d*5.2,-3.33,12),.64,steel)
            plate(d*5.72,-8,6.75,1.28,12,1.68,gun)
        with pose(0,-6,11,rx=25):
            plate(0,0,-1,14,17,1.3,gun)
            if kind=='mlrs':
                # Twin six-cell packs in a reinforced cradle.
                for d in sides:
                    x=d*3.65
                    plate(x,0,0,6.9,19,7.4,paint,.65,.94)
                    for e in sides:
                        g.box(x+e*2.89,0,7.31,.45,17.38,.19,panel)
                        g.box(x,e*9.38,.55,5.9,.52,6,gun)
                        for i in sides:
                            for z in (1.7,3.7,5.7):
                                g.cyl(x+i*1.36,e*9.7-.24,z,.94,.48,steel,n=10,axis='y')
                                g.cyl(x+i*1.36,e*9.7-.27,z,.74,.54,rubber,n=12,axis='y')
                    for y in (-7,0,7):
                        m=trim if not y else steel
                        width=2.52 if not y else .72
                        g.box(x,y,7.31,6.8,width,.43,m)
                        g.box(d*7.04,y,.48,.33,width,7.12,m)
                    for y in (-4,4):g.box(d*7.03,y,1.2,.23,5.35,5.31,panel)
            else:
                for x in (-5.25,-1.75,1.75,5.25):
                    for y,r,h,m in [(-10,1.6,19,white),(-10.2,1.36,.5,gun),(-7,1.69,.9,steel),
                                    (-1,1.68,3,trim),(6,1.65,.45,ochre),(7,1.66,.75,steel)]:
                        g.cyl(x,y,2,r,h,m,n=16,axis='y')
                    g.cyl(x,9,2,1.55,3,enamel,.18,16,'y')
                    g.cyl(x,-10.3,2,.96,.26,rubber,n=12,axis='y')
                    g.box(x,-8.4,3.53,.3,3,.86,steel,.65,.48)
    elif kind=='atgm':
        plate(0,-4,6.8,11,9,3,paint)
        g.cyl(0,-4,9,4.6,1.38,gun)
        for x in (-3.6,0,3.6):
            for y,r,h,m in [(-10,1.59,12,panel),(-9,1.7,2,trim),(-.8,1.7,1,rim),
                            (-10.2,1.26,.4,rubber),(2,1.37,.26,gun),(2.2,.95,.17,shade)]:
                g.cyl(x,y,11,r,h,m,n=16,axis='y')
        g.box(0,-4,9.7,10.82,1.44,2.95,steel)
        g.box(0,-4,12.57,6,1.27,.31,trim)
        g.box(-5.5,-1.2,9.85,1.57,3.54,2.44,gun)
        g.box(-5.5,.63,10.45,1.17,.21,1,glassb)
    elif kind=='truck':
        # Canvas over transverse hoops with a drop tailgate.
        plate(0,-5.5,6.8,13,17.6,3.1,khaki,.43,.98)
        plate(0,-5.5,9.8,13,17.6,3.34,canvas,.31,.82)
        plate(0,-5.5,13.08,10.72,14.46,.82,canvas,.7,.84)
        for d in sides:
            g.box(d*6.48,-5.5,7.34,.21,17.2,1.22,trim)
            g.box(0,-5.5+d*8.8,7.27,10,.26,1.46,panel)
        for y in (-11.5,-7.5,-3.5,.5):
            g.box(0,y,13.81,9.47,.51,.3,strap)
            for d in sides:
                rod((d*4.62,y,13.99),(d*6.59,y,9.72),.27,strap)
                g.box(d*6.52,y,6.87,.37,.57,3.05,gun)
        g.box(0,-5.5,13.89,9,2.24,.31,trim)
    elif kind in ('merchant','van'):
        # Sealed coachwork. Keep the bullion emblem and paired white crosses.
        van=kind=='van'
        y,depth,roof=(-5.5,17.6,13.81) if van else (-4.8,12,11.64)
        plate(0,y,6.64,13,depth,roof-6.65,enamel if van else white,.84,.99)
        plate(0,y,8.22,13.19,depth+.14,1.41,trim,.76,.99)
        plate(0,y,roof-.32,12.9,depth,.42,steel if van else enamel,.81)
        for d in sides:
            g.box(d*2.72,y-depth/2-.14,7.2,5.24,.31,roof-7.83,paint if van else panel)
            g.box(d*1.02,y-depth/2-.34,7.5,.4,.13,roof-8.32,rim)
            g.box(d*5.71,y,roof,.36,depth-2,.22,rim)
            if van:
                g.box(d*6.5,y,10.3,.18,11,1.66,white)
                g.box(0,y+d*4.13,roof,10.43,6.95,.39,trim)
                g.box(0,y+d*4.13,roof+.36,2,5.74,.38,white)
                g.box(0,y+d*4.13,roof+.36,6,2,.38,white)
            else:g.box(d*6.48,y+3,10,.26,2.15,.84,shade)
        if not van:
            plate(0,y,11.65,11,2.8,.39,trim)
            g.cyl(0,y,12,2.8,.7,gold)
            g.cyl(0,y,12.66,1.85,.08,ochre,n=8)
    else:
        plate(0,-4.8,6.6,12,11,4,paint,1,.86)
        hatch(0,-3,10.5,3)
        g.cyl(-4,-8,10,.23,10,gun,n=6)
        for d in sides:
            g.box(d*5.56,-3,8,.5,5.23,1.46,shade)
            g.box(d*5.11,-5,10,.43,8,.77,steel)
        if kind=='general':
            g.box(-1,-8,16,6,.5,4,trim)
            g.dome(0,-3,11.5,3.25,white,.75)
            for x,h in ((2.4,6),(4,8.64)):
                g.cyl(x,-8,10,.44,2,gun)
                rod((x,-8,11),(x,-9,10+h),.16,gun)
            plate(0,-8,10.55,7.8,2.21,.95,trim)
        else:
            plate(0,-3,11.7,6,6,2,panel,1)
            plate(0,-3,13.6,5.47,2.53,.32,trim)
            g.cyl(0,-2,13,.63,13,gun,n=10,axis='y')
            g.cyl(0,9.31,13,.76,1.39,steel,n=10,axis='y')
            for y,r,m in ((-11,3,rubber),(-11.17,1.93,steel),(-11.29,1.37,panel)):
                g.cyl(0,y,7,r,1.4,m,n=16,axis='y')

def loft(sections,m,n=20):
    """Joined elliptical bulkheads (station along Y, centre Z, half-beam, height radius)."""
    v=[];faces=[]
    for y,z,w,h in sections:
        start=len(v)
        for i in range(n):
            theta=2*math.pi*i/n
            v.append((w*math.sin(theta),y,z+h*math.cos(theta)))
            if start:
                a=start+i;b=start+(i+1)%n
                faces.append((a-n,b-n,b,a))
    g.add(v,faces,m,True)
    g.add(v,[tuple(reversed(range(n))),tuple(range(start,start+n))],m)

def fin(stations,m):
    # Leading and trailing edges follow the swept vertical stabiliser.
    v=[];faces=[]
    for z,y,depth,width in stations:
        a=len(v)
        v.extend((x,y+dy,z) for x,dy in octo(width,depth,width*.25))
        if a:
            for i in range(8):
                b=a+i;c=a+(i+1)%8
                faces.append((b-8,c-8,c,b))
    g.add(v,[tuple(reversed(range(8))),*faces,tuple(range(a,a+8))],m)

def rotor_head(y,z,count,radius):
    g.cyl(0,y,z-2.13,.46,2.22,gun)
    g.cyl(0,y,z-.81,.98,.47,steel)
    for i in range(count):
        with pose(0,y,z,rz=i*360/count):
            g.box(0,radius*.5,-.19,.63,radius,.34,gun)
            g.box(0,radius*.46,-.14,.42,radius*.48,.39,rim)
    g.cyl(0,y,z-.3,.79,.58,steel)
    g.dome(0,y,z+.26,.66,rim,.45)

def tail_fan(y,z,r):
    g.cyl(-1.36,y,z,.38,1.39,steel,axis='x')
    for i in range(3):
        with pose(-1.2,y,z,rx=i*120):
            g.box(0,0,0,.19,.52,r,gun)
            g.box(0,0,r*.8,.21,.54,r*.2,ochre)

def canopy(y,z,w,d,h):
    # Glazing is a separate curved shell, with a brow and two side rails.
    with pose(0,y,z,rx=-10):
        loft([(a*d,0,b*w,b*h) for a,b in
              [(-1,.25),(-.74,.78),(-.35,.98),(.13,1),(.59,.86),(.89,.51),(1,.09)]],cockpit)
        for side in sides:
            rod((side*w*.96,-.35*d,-.23),(side*w*.68,.71*d,-.23),.17,rim)
            rod((side*w*.98,-.26*d,0),(side*w*.71,-.3*d,h*.71),.16,paint)
            rod((side*w*.71,-.3*d,h*.71),(0,-.3*d,h),.16,rim)
        rod((0,.95*d,.39*h),(0,.54*d,.92*h),.11,steel)

cockpit=mat('255362',.17,.46,.05)
def hind():
    # Keep the flight origin, rotor centre and 0.9 object scale of the old sprite.
    with pose(0,0,15):
        loft([(-11,.51,1.55,1.63),(-7.5,.1,3.22,3.03),(-4,0,3.92,3.75),
              (3,0,3.97,3.89),(7,-.19,3.54,3.58),(11,-.66,2.87,2.74),
              (14.44,-1.17,2.28,1.95),(16.5,-1.47,.54,.74)],paint)
        loft([(-27,2.8,.63,.91),(-23,2.48,1,1.06),(-15,1.15,1.49,1.65),
              (-8,.51,2.31,2.38),(-5,.4,2.49,2.69)],panel)
        loft([(-19.5,1.88,1.29,1.47),(-16.2,1.36,1.49,1.67)],trim)
        fin([(1.5,-24,5.11,1.51),(3,-24.84,4.66,1.39),(8.9,-27.07,2.72,.84)],paint)
        fin([(6.94,-26.42,3.62,1.11),(8.94,-27.09,2.75,.88)],trim)
        tail_fan(-26.34731,6,3.6)
        plate(0,-21,1.81,8,1.91,.32,steel,.63)
        # The pilot sits high behind the gunner, with a metal step between bubbles.
        canopy(7.11,2.86,2.85,3.63,2.66)
        canopy(12.69,.95,2.38,3.22,2.12)
        g.cyl(0,14.4,-3.93,1.19,1.47,gun)
        g.cyl(0,14.6,-3.49,.38,1.9,gun,n=10,axis='y')
        for d in sides:
            with pose(d*2.19,0,0):
                loft([(-8,2.37,1.26,1.25),(-5,3,2,1.84),(1.76,3.22,2.01,1.99),
                      (3.54,3.32,1.68,1.68)],paint)
                g.cyl(0,3.31,3.32,1.61,.54,rim,axis='y')
                g.cyl(0,3.76,3.32,1.31,.24,rubber,axis='y')
                g.cyl(0,3.93,3.32,.68,.46,panel,.31,12,'y')
                g.cyl(0,-9.1,2.42,1.23,2.49,steel2,axis='y')
                g.cyl(0,-9.25,2.42,.91,.25,rubber,axis='y')
            for y in (-4,-2,0,2):g.box(d*3.8,y,.4,.38,1.52,1.43,shade)
            # Swept, anhedral pylons. Pod mouths and outer missile rails face +Y.
            with pose(d*3,1,.24,ry=12*d,rz=-11*d):
                plate(d*3.64,0,-.61,7.32,3.95,.82,paint,.81)
                g.box(d*5.62,0,.16,1.78,3.74,.18,trim)
                g.box(d*4.12,0,-1.87,.82,2.56,1.49,gun)
            x=d*7.23
            for y,r,h,m in [(-3,1.48,8.73,steel2),(-2.72,1.53,1.45,trim),
                            (4.79,1.54,.51,rim),(5.71,1.29,.23,gun)]:
                g.cyl(x,y,-3,r,h,m,n=16,axis='y')
            for i in range(6):
                a=i*math.pi/3
                g.cyl(x+.79*math.cos(a),5.86,-3+.79*math.sin(a),.29,.16,rubber,n=8,axis='y')
            g.box(d*9.92,-.41,-2.56,.63,6.9,1.31,panel)
            g.cyl(d*10.11,-4.61,-2.74,.64,9.4,enamel,axis='y')
            g.cyl(d*10.11,4.72,-2.74,.65,1.2,gun,.09,12,'y')
            g.cyl(d*10.11,-3.9,-2.74,.69,1.12,trim,axis='y')
            rod((d*2.9,-3,-1),(d*4,-3.7,-4.63),.31,steel)
            g.cyl(d*4-.45,-3.7,-4.84,1.16,.9,rubber,axis='x')
        rotor_head(0,7.44,5,3.77)

def offshore():
    # Bell 412 style cabin on twin floats/skids, rescue orange nose and fin.
    rescue=mat('f57820',.6,.04,.08)
    loft([(-6,4.41,.86,1),(-3,4.27,2.04,1.87),(0,3.86,2.65,2.48),
          (6.5,3.8,2.68,2.51),(9.8,3.48,2,1.86),(11,3.2,.61,.88)],white)
    loft([(-13.2,5.21,.42,.46),(-4,4.47,1.06,.96),(-2,4.25,1.38,1.1)],white)
    loft([(-10,4.95,.76,.74),(-7.66,4.77,.89,.89)],trim)
    fin([(4.65,-11.9,2.54,.84),(8.61,-13.4,1.56,.54)],rescue)
    tail_fan(-13,7.45,1.98)
    plate(0,-9.43,5,6.61,1.23,.31,rescue)
    loft([(6.9,4.5,2.63,1.91),(8.54,4.18,2.43,1.74),
          (10.41,3.6,1.8,1.31),(11.05,3.44,.78,.74)],shade)
    loft([(7.42,2.8,2.61,1.39),(10.28,2.75,1.92,1.19),(11.23,3,.77,.61)],rescue)
    rod((0,7,6.45),(0,10.98,4.15),.18,white)
    for d in sides:
        x=d*2.51
        for y in (1.15,3.6,6.1):
            g.box(x,y,3.94,.35,2,1.55,shade)
        g.box(x,3.54,2.68,.34,7.78,1.06,trim)
        rod((d*2.38,7.25,3.68),(d*1.71,7.22,6.13),.21,white)
        g.cyl(d*1.02,-1.95,6,.97,6.45,steel,axis='y')
        g.cyl(d*1.02,-2.25,6,.71,.51,gun,axis='y')
        for y in (0,6):rod((d*1.48,y,2.25),(d*2.46,y,.47),.23,gun)
        g.cyl(d*2.46,-1.74,.46,.44,9.79,gun,axis='y')
        rod((d*2.46,7.88,.44),(d*2.46,9,1.15),.24,steel)
    rotor_head(2.35,8.12,4,2.66)
    for i in range(4):
        with pose(0,2.35,8.12,rz=i*90+31):
            g.box(0,6.35,-.12,.51,8.8,.23,gun)
            g.box(0,10.52,-.13,.55,.91,.26,ochre)

def bearings(model,x0,y,spacing,scale):
    for j in range(16):
        obj=model if not j else model.copy()
        if j:S.collection.objects.link(obj)
        obj.location=(x0+spacing*j,-y*SY,0)
        obj.rotation_euler.z=-j*math.pi/8
        obj.scale=(scale,)*3

# Render the smaller aircraft first, before adding a shadow catcher.
g=Mesh()
offshore()
bearings(g.make('offshore',.09),16,16,32,.96)
camera(256,16,512,32,2,'rigcopter.png',True)
for obj in list(S.objects):
    if obj.type=='MESH':bpy.data.objects.remove(obj,do_unlink=True)

catcher()
for row,kind in enumerate('atgm scout tank heavy gun mlrs sam truck general van merchant heli'.split()):
    if kind in ('tank','heavy','gun'):
        continue  # pack_motor preserves approved rows, including RGB under alpha.
    g=Mesh()
    if kind=='heli':hind()
    else:road(kind)
    bearings(g.make(kind,.1 if kind=='heli' else .15),48,36+64*row,96,.9 if kind=='heli' else 1)
camera(768,384,1536,768,2,'motor.png',True)
