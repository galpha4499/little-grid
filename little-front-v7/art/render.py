# Original 3D art for Little Front, rendered with Blender (pip install bpy numpy pillow).
#   python render.py land|cities|units|misc|icons|planes OUTDIR [samples]
# Ground positions are the game's own x,y. The camera tilts 35 degrees, so one unit of screen y is 1/sin(35) of ground.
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
def windows(g,x,y,z,w,d,h,m,sx=3.6,sz=4.6,ww=1.7,wh=2.6):
    'Recessed panes on the two faces the camera sees, plus the far two.'
    for i in range(max(1,int((w-2)/sx))):
        n=max(1,int((w-2)/sx));u=x+(i-(n-1)/2)*sx
        for j in range(max(1,int((h-2)/sz))):
            v=z+2+j*sz;g.box(u,y-d/2-.1,v,ww,.5,wh,m);g.box(u,y+d/2+.1,v,ww,.5,wh,m)
    for i in range(max(1,int((d-2)/sx))):
        n=max(1,int((d-2)/sx));u=y+(i-(n-1)/2)*sx
        for j in range(max(1,int((h-2)/sz))):
            v=z+2+j*sz;g.box(x+w/2+.1,u,v,.5,ww,wh,m);g.box(x-w/2-.1,u,v,.5,ww,wh,m)
def house(g,w,d,h,k):
    wall=[pale,stone,brick,white][k%4];roof=[tile,tile2,slate][k%3]
    g.box(0,0,0,w+1.4,d+1.4,1,stone2);g.box(0,0,1,w,d,h,wall);windows(g,0,0,1,w,d,h,win)
    g.gable(0,0,h+1,w,d,d*.5,roof,wall);g.box(w*.25,d*.18,h+d*.2,2,2,d*.38,brick2);g.box(0,-d/2-.5,1,2.4,1,4,wood)
    if k%3==0:g.box(w/2+3,-1,0,6,d*.7,h*.6,wall);g.box(w/2+3,-1,h*.6,7,d*.8,.9,roof)
    g.box(0,-d/2-1,5.2,4.8,2.7,.7,roof)
    for j in (-1,1):
        g.box(j*w*.32,-d/2-.4,2.3,2.9,.7,.6,white)
        g.box(j*w*.32,-d/2-.5,3,1.5,.24,2.1,mat('ffcf69',glow=.45) if k%4==0 else glassd)
    g.box(0,0,h+1+d*.5,w+.8,1,.65,brick2)
def block(g,w,d,h,k):
    wall=[brick,stone,conc,pale][k%4]
    g.box(0,0,0,w+2,d+2,1.2,stone2);g.box(0,0,1,w,d,h,wall);windows(g,0,0,3,w,d,h-3,win,3.2,4.4)
    for z in (4,h*.55,h):g.box(0,0,z,w+1.2,d+1.2,.8,pale if k%4!=3 else stone2)
    g.box(0,0,h+.8,w-1,d-1,.4,conc2);g.box(w*.18,d*.1,h+1,w*.3,d*.3,3,wall);g.box(-w*.25,-d*.2,h+1,2.6,2.6,2,steel)
    g.cyl(-w*.2,d*.25,h+1,1.8,3.6,wood,n=10)
def tower(g,w,d,h,k):
    skin=glassb if k%2==0 else glassd;rib=pale if k%2==0 else conc
    g.box(0,0,0,w+4,d+4,4,stone);g.box(0,0,4,w,d,h,skin)
    for z in np.arange(6,h+3,3.4):g.box(0,0,z,w+.7,d+.7,.9,rib)
    for a in (-1,1):
        for b in (-1,1):g.box(a*w/2,b*d/2,4,1.8,1.8,h+1,rib)
    g.box(0,0,h+4,w*.72,d*.72,5,rib);g.box(0,0,h+9,w*.5,d*.5,3,skin);g.cyl(0,0,h+12,.5,9,steel,.2,8)
def works(g,k=0):
    g.box(0,0,0,24,18,1,conc2);g.box(-2,0,1,18,14,9,brick);windows(g,-2,0,2,18,14,7,win,3.6,6,2.2,3.4)
    for j in range(3):
        x=-8+j*6;g.add([(x-3,-7,10),(x+3,-7,10),(x+3,7,10),(x-3,7,10),(x-3,-7,14.5),(x-3,7,14.5)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],slate)
    for y in (-4,3):g.cyl(9.5,y,0,2.1,27,brick2,1.5,14);g.cyl(9.5,y,24,1.9,2,white,1.8,14)
def flagpole(g,x,y,z,t,h=16):
    g.cyl(x,y,z,.45,h,steel,.3,8);P=[];n=7
    for i in range(n):
        u=x+i*1.35;v=y+math.sin(i*1.1)*.8;P+=[(u,v,z+h-6),(u,v,z+h-.6)]
    g.add(P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],TEAM[t][0])
def hall(g,t,era):
    'Civic centre in the owner’s colours.'
    c,c2=TEAM[t]
    g.box(0,0,0,40,34,2,stone2);g.box(0,0,2,36,30,1.6,pale);w=stone if era<2 else white
    g.box(0,2,3.6,30,20,14,w);windows(g,0,2,4,30,20,13,win,4.2,6,2,3.8)
    for i in range(7):g.cyl(-12+i*4,-10.5,3.6,1.15,12,white,1,12)
    g.box(0,-9,15.6,30,8,2,pale);g.gable(0,2,18,31,22,7,c,w);g.M=g.M@Matrix.Translation((0,0,0))
    g.cyl(0,2,18,7.5,9,w,n=24);windowsz=[g.box(7.6*math.cos(a),2+7.6*math.sin(a),20,1.4,1.4,5,win) for a in np.arange(0,6.28,.785)]
    g.dome(0,2,27,8,c2 if era<2 else glassb,1.05);g.cyl(0,2,35,1.2,3,gold,.7,10);flagpole(g,0,2,37,t,14)
    for x in (-15,15):
        g.box(x,-6,3.6,8,10,22 if era else 17,w);z=25.6 if era else 20.6;windows(g,x,-6,5,8,10,18 if era else 13,win,3.2,5);g.box(x,-6,z,9.4,11.4,1,pale)
        g.box(x,-6,z+1,8,10,5,c,.05);g.box(x,-11.3,8,3.4,.4,9,c)
def tank_c(g,c,c2,k):
    s=1.18 if k=='heavy' else 1
    for x in (-8,8):
        g.box(x*s,0,.6,5*s,31*s,5.6*s,dark,1,.86)
        for j in range(6):g.cyl(x*s-2.8*s,(-11.5+j*4.6)*s,2.9*s,2.1*s,5.6*s,steel2,axis='x',n=12)
    g.box(0,0,3.4*s,13*s,28*s,4.6*s,c,.94,.9);g.box(0,11*s,5*s,12*s,7*s,2.6*s,c,.9,.5);g.box(0,-10*s,7.8*s,11*s,6*s,1.2*s,c2)
    for side in (-1,1):
        g.box(side*8*s,0,5.5*s,5*s,30*s,1.4,c)
        for j in range(5):g.box(side*10*s,(j*5.6-11)*s,3.6*s,1.7,5*s,3*s,c2 if j==2 else c)
        g.box(side*7.8*s,14.7*s,5.8*s,2.4,1.2,1.3,mat('fff2aa',glow=.8))
        g.box(side*7.8*s,-14.7*s,5.6*s,2.4,1.2,1.5,mat('e7411f',glow=.45))
        g.box(side*8*s,8*s,6.9*s,4*s,3*s,.3,c2)
    for j in range(4):g.box(0,(-12+1.3*j)*s,9*s,7*s,.6,.4,steel2)
    if k=='gun':
        g.box(0,-3,8,13,14,7,c,.85,.8);g.cyl(0,2,12,1.3,30,steel2,1,12,'y');g.cyl(0,29,12,1.9,4,dark,axis='y',n=12)
    else:
        g.box(0,-1*s,8*s,12*s,14*s,5*s,c,.76,.8);g.cyl(2.5*s,-3*s,13*s,2.2*s,1.4*s,c2);g.cyl(0,5*s,10.4*s,1.15*s,19*s,steel2,.9*s,12,'y');g.cyl(0,22*s,10.4*s,1.6*s,3*s,dark,axis='y',n=12)
        g.cyl(-4*s,-6*s,12*s,.25,9,dark,.15,6)
        g.cyl(-2.8*s,-2*s,13*s,1.9*s,.9,steel2,n=12)
        g.box(0,.6*s,13*s,10*s,2*s,.25,c2)
        g.box(0,-7*s,10*s,10*s,2.5,2,mat('867a5c'))
        g.box(2.5*s,-3*s,14.5*s,1.25,6,1.35,steel2)
        g.cyl(0,9*s,10.4*s,1.55*s,3*s,c2,axis='y',n=12)
        if k=='heavy':
            for x in (-8.4,8.4):g.box(x*s,-1,6*s,1.6,24*s,3.4,c2)
def truck_c(g,c,c2,k):
    n=[9,-3,-10] if k!='atgm' else [7,-6]
    for y in n:
        for x in (-7.5,4.9):g.cyl(x,y,2.9,2.9,2.6,dark,axis='x',n=14)
    f=9.5 if k!='atgm' else 5;l=30 if k!='atgm' else 22
    g.box(0,0 if k!='atgm' else 0,3,11,l,2.4,steel2);g.box(0,f,5.4,12,8,8,c,.92,.8);g.box(0,f+3.4,8.6,10.4,1,3,win);g.box(0,f,13,9,5,.8,c2)
    if k=='truck':g.box(0,-5,5.4,12,18,4,wood);g.cyl(0,-14,9,6,18,mat('c9bb8f'),axis='y',n=20)
    if k=='sam':
        g.box(0,-5,5.4,12,18,2.4,c);g.cyl(0,-6,7.8,4,2.4,steel2)
        keep=g.M;g.M=g.M@Matrix.Translation((0,-6,11))@Matrix.Rotation(math.radians(30),4,'X')
        for x in (-4.5,-1.5,1.5,4.5):g.cyl(x,-9,1,1.15,20,white,1.1,10,'y');g.cyl(x,11,1,1.1,4,TEAM[1][0],.1,10,'y')
        g.box(0,0,-1,12,8,1.4,steel2);g.M=keep
    if k=='mlrs':
        keep=g.M;g.M=g.M@Matrix.Translation((0,-6,8))@Matrix.Rotation(math.radians(24),4,'X');g.box(0,0,0,13,19,8,c)
        for a in range(4):
            for b in range(3):g.cyl(-4.6+a*3.05,8.8,1.7+b*2.4,.95,1.2,dark,axis='y',n=10)
        g.M=keep
    if k=='atgm':
        g.box(0,-4,5.4,11,10,3,c);g.cyl(0,-4,8.4,1,4,steel2)
        for x in (-3.4,0,3.4):g.cyl(x,-9,13.4,1.25,13,green,axis='y',n=10)
    if k=='scout':
        pass
def scout_c(g,c,c2):
    for y in (8,-8):
        for x in (-8,5.2):g.cyl(x,y,3.2,3.2,2.8,dark,axis='x',n=14)
    g.box(0,0,3.4,12,25,4.4,c,.9,.9);g.box(0,-1,7.8,10.5,12,4,c,.8,.75);g.box(0,4.2,8.6,8,1,2.4,win);g.cyl(0,-2,11.8,2.6,2,c2);g.cyl(0,-1,13,.6,11,dark,axis='y',n=8);g.box(0,-13.4,4,5,2,5,dark)
    for d in (-1,1):
        g.box(d*5.95,-1,4,1.25,18,3,c2)
        g.box(d*4.5,0,8.5,1.2,6,2,glassd)
        g.box(d*4,12.5,5,2,1.2,1.8,mat('ffea9b',glow=.6))
        g.box(d*4,-12.4,5,2,1.1,1.5,mat('f34528',glow=.38))
    g.cyl(-4,-6,8,.22,11.5,dark,n=6)
    g.box(0,8,7.9,11,2.3,.35,c2)
def men_c(g,c,c2):
    for i,(x,y) in enumerate([(-8,6),(4,8),(-4,-3),(9,-1),(0,-12)]):
        for d in (-1,1):g.box(x+d*1.1,y+d*(1.1 if i%2 else -1),0,1.6,1.9,4.6,mat('5a5136'))
        g.box(x,y,4.4,4.6,3.2,5.2,c,.85);g.box(x,y-2.2,5,3.6,1.8,4,green)
        g.cyl(x,y,9.5,1.9,2.7,mat('c69265' if i%2 else '87523a',vary=0),n=10)
        g.dome(x,y,11.4,2.5,c2,.86,12,4);g.cyl(x,y,11.2,2.55,.55,c2,n=12)
        g.box(x,y+1.55,10.3,3,.65,.8,glassd);g.box(x,y-3.1,7.6,3.8,.54,.9,c2)
        for d in (-1,1):
            g.box(x+d*2.4,y+.45,6.2,1.6,2.5,3,c2)
            g.box(x+d*2.2,y+2,6.6,1.5,2.6,1.5,c)
            g.box(x+d*1.15,y+d*(1.1 if i%2 else -1)+.4,.2,1.9,2.8,1.4,dark)
        g.box(x+2,y+2.4,7.4,1.1,10,1.2,dark);g.cyl(x+2,y+7,7.9,.4,3,steel2,n=6,axis='y')
def heli_c(g,c,c2):
    g.M=g.M@Matrix.Translation((0,0,15));g.dome(0,3,0,5.2,c,1);g.box(0,0,-3.6,8,22,8,c,.7,.8);g.box(0,8.5,0,6,7,4,glassd,.7,.6);g.box(0,-17,.6,2.6,20,3,c,.8);g.box(0,-26,0,1.4,5,9,c2);g.cyl(1.4,-26,6,3.6,.4,steel,axis='x',n=12)
    for x in (-9,9):g.box(x*.6,1,-1.6,9,4,1.2,c2);g.cyl(x,-3,-3,1.8,9,green,axis='y',n=12);g.box(x*.55,1,-6,.8,18,.8,dark)
    g.cyl(0,0,4,1,3.4,steel2)
def ship_c(g,c,c2,k):
    ln,w,h={'boat':(48,13,6),'destroyer':(80,17,8),'sub':(72,12,5),'carrier':(128,34,11)}[k]
    if k=='sub':
        n=18;P=[];F=[];sk=mat('3a4952',.45,.3,.1)
        for i in range(n+1):
            v=-1+2*i/n;r=w/2*max(.03,(1-abs(v)**2.6))**.5
            for j in range(16):P.append((r*math.cos(j*math.pi/8),v*ln/2,1+r*.75*math.sin(j*math.pi/8)))
        for i in range(n):
            for j in range(16):F.append((i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j))
        g.add(P,F,sk,True);g.box(0,6,4,4.6,13,8,sk,.85);g.box(0,6,11.6,4.2,11,.8,c);g.cyl(0,8,12,.45,7,steel,n=8);g.box(0,-30,2,16,4,.9,sk);return
    hull=mat('8a969a',.55,.25,.1);deck=mat('6e746f') if k!='carrier' else mat('565b5c')
    prof=[(-.5,.82),(-.3,1),(.12,1),(.34,.7),(.5,.05)] if k!='carrier' else [(-.5,.9),(-.3,1),(.3,1),(.42,.8),(.5,.55)]
    P=[]
    for v,s in prof:
        a=s*w/2;P+=[(-a*.78,v*ln*.95,0),(a*.78,v*ln*.95,0),(a,v*ln,h),(-a,v*ln,h)]
    F=[(3,2,1,0),(16,17,18,19)]
    for i in range(4):
        q=i*4;F+=[(q+1,q+2,q+6,q+5),(q+3,q,q+4,q+7),(q,q+1,q+5,q+4)]
    g.add(P,F,hull);g.add(P,[(i*4+3,i*4+2,i*4+6,i*4+7) for i in range(4)],deck)
    if k=='carrier':
        g.box(0,0,h,w,ln*.92,1.2,deck);g.box(-3,0,h+1.25,.9,ln*.84,.1,white)
        for j in range(9):g.box(-10,-50+j*12.5,h+1.25,.7,6,.1,gold)
        for side in (-1,1):
            g.box(side*16,0,h+1.25,.8,115,.2,c)
            for j in range(11):g.box(side*17.25,-52+j*10,h-1,1.6,6,2.5,hull)
        g.box(13,4,h+13,7,15,1.8,win)
        g.box(13,-11,h+3,5,4,10,hull);g.dome(13,-11,h+13,3,white)
        for j in range(4):g.box(-6,42+j*3,h+1.24,10,.9,.2,white)
        g.box(13,2,h+1,7,24,10,hull);g.box(13,4,h+11,6,14,5,c);g.cyl(13,2,h+16,.7,13,steel,n=8);g.box(13,2,h+24,8,1,3,steel)
        for x,y in ((-9,-38),(3,-42),(-9,-16),(3,-20),(-10,30)):
            g.box(x,y,h+2,1.8,12,1.6,white,.6);g.box(x,y-1,h+2.3,11,4,.6,steel,.9,.5);g.box(x,y-5,h+2.5,4.6,2,.6,c)
        return
    g.box(0,-ln*.04,h,w*.68,ln*.36,5,hull);g.box(0,ln*.05,h+5,w*.55,ln*.16,5,white);g.box(0,ln*.115,h+7,w*.5,1,1.8,win);g.box(0,ln*.05,h+10,w*.6,ln*.12,1,c)
    for s in (-1,1):
        g.box(s*w*.33,-ln*.04,h+2,1.3,ln*.34,1.5,c)
        g.box(s*w*.269,ln*.041,h+7,1,ln*.14,1.8,win)
        if k=='destroyer':
            for j in range(4):g.cyl(s*5,-16+2*j,h+3,.9,3,steel2,n=8)
    if k=='destroyer':g.dome(0,-ln*.18,h+5,3.5,white)
    g.cyl(0,-ln*.1,h+5,2.4 if k!='boat' else 1.6,8,c2,1.9,12);g.cyl(0,ln*.03,h+10,.5,13,steel,n=8);g.box(0,ln*.03,h+18,6,.8,2.4,steel)
    for v in ((.29,) if k=='boat' else (.3,-.33)):
        g.cyl(0,ln*v,h,3.2,3,hull,2.6,14);d=1 if v>0 else -1;g.cyl(0,ln*v+(0 if d>0 else -11),h+2.6,.65,11,steel2,axis='y',n=8)
def plane_c(g,c,c2,jet):
    'Seen from straight above so the game can turn it freely.'
    sk=mat('c6ccc8',.4,.4,.08);y=-1
    n=14;P=[];F=[]
    for i in range(n+1):
        v=i/n;r=(3.1 if jet else 3.4)*math.sin(min(1,v*2.4+.06)*math.pi/2)*(1-max(0,v-.7)*1.4)
        for j in range(12):P.append((r*math.cos(j*math.pi/6),24-v*46,6+r*math.sin(j*math.pi/6)))
    for i in range(n):
        for j in range(12):F.append((i*12+j,(i+1)*12+j,(i+1)*12+(j+1)%12,i*12+(j+1)%12))
    g.add(P,F,sk,True);g.dome(0,11,8,2.2,glassd,1.1,12,4)
    for s in (-1,1):
        if jet:q=[(s*2,8),(s*22,-12),(s*22,-16),(s*2,-12)];t=[(s*2,-13),(s*11,-21),(s*11,-24),(s*2,-21)]
        else:q=[(s*2,7),(s*25,3),(s*25,-3),(s*2,-4)];t=[(s*1,-15),(s*10,-17),(s*10,-21),(s*1,-21)]
        for poly,m in ((q,sk),(t,c)):
            P=[(a,b,6) for a,b in poly]+[(a,b,7) for a,b in poly];f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
            g.add(P,f if s>0 else [z[::-1] for z in f],m)
        a=22 if jet else 23;g.box(s*(a-2.5),-13 if jet else 0,7,4,5,.4,c)
        if not jet:g.cyl(s*10,-3,6.6,1.9,13,steel2,1.5,12,'y');g.box(s*10,10.4,5.2,9,.5,2.8,dark)
        else:g.cyl(s*9,-10,5,1,14,white,.7,8,'y')
    g.box(0,-19,7,1,7,6,c2,1,.6)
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
# ================================================================ units
UNITS=['scout','tank','gun','heavy','troops','atgm','sam','mlrs','heli','boat','destroyer','sub']
def model(g,k,t):
    c,c2=HULL[t],TEAM[t][0]
    if k in('tank','gun','heavy'):tank_c(g,c,c2,k)
    elif k in('sam','mlrs','atgm','truck'):truck_c(g,c,c2,k)
    elif k=='scout':scout_c(g,c,c2)
    elif k=='troops':men_c(g,c,c2)
    elif k=='heli':heli_c(g,c,c2)
    else:ship_c(g,c,c2,k)
if job=='units':
    catcher()
    # One row per team and heading: six rows, headings -32, 0 and 32 degrees from the road's axis.
    N=len(UNITS);cell=84
    g=Mesh()
    for t in (0,1):
        for h in range(3):
            for i,k in enumerate(UNITS):
                at(g,i*cell+cell/2,(t*3+h)*cell+cell/2+4,(0 if t==0 else 180)-(h-1)*32,1.02);model(g,k,t)
    g.make('u',.25);camera(N*cell/2,cell*3,N*cell,cell*6,2.2,'units.png',True)
if job=='misc':
    catcher();g=Mesh();cell=130
    for t in (0,1):at(g,cell*t+65,75,0 if t==0 else 180,.8);ship_c(g,*TEAM[t],'carrier')
    pass
    g.make('m',.25);camera(cell,65,cell*2,cell,2.2,'misc.png',True)
# ================================================================ cities
def cityplan(g,era,v):
    # The road runs through the middle, so |x|<12 stays clear. The hall (drawn separately) sits at 32,4.
    spots=[(-43,-20),(-25,-24),(24,-25),(44,-19),(-46,0),(-27,-3),(56,6),(-44,19),(-26,17),(24,26),(44,25),(-34,34),(-54,-11),(-55,12),(30,-12),(-37,-34),(33,-36),(35,38),(-19,30)]
    if v:spots=[q for q in spots if q[0]<40]
    for i,(x,y) in enumerate(spots):
        k=i*3+v*5+era;j=(i*7+v*3)%5
        at(g,x+(j-2)*.8,y,45 if (i+v)%3 else -45,.78)
        if i==5:
            works(g) if era<2 else tower(g,19,19,50,1)
        elif era==0:house(g,15+j*1.2,12+j%3,8+j%2*3,k)
        elif era==1:
            if i%4==3:house(g,16,13,10,k)
            else:block(g,17+j%2*3,16,18+j*3.6,k)
        else:
            if i%3==1:block(g,18,17,24+j*3,k)
            elif i%5==4:house(g,17,14,11,k)
            else:tower(g,17+j%3*2,17,24+(i*13+v*9)%5*5.5,k)
if job=='cities':
    # Columns: era 0-2 for layout 0, then era 0-2 for layout 1. Rows: blue, red. Town centre sits at 95,84 of each cell.
    catcher();cw,ch=170,130;h=Mesh()
    for t in (0,1):
        for v in (0,1):
            for era in range(3):
                random.seed(v*9+era);bx,by=(v*3+era)*cw+95,t*ch+84
                G=Mesh();cityplan(G,era,v)
                for p in range(len(G.v)):x,y,z=G.v[p];G.v[p]=(x+bx,y-by*SY,z)
                G.make('c',.2);at(h,bx+33,by+5,-32,.84);hall(h,t,era)
    h.make('h',.2);camera(3*cw,ch,6*cw,2*ch,2.2,'cities.png',True)
def dish_c(g,c):
    g.box(0,0,0,20,18,8,conc);windows(g,0,0,1,20,18,7,win);g.cyl(0,0,8,2.4,8,steel2);keep=g.M;g.M=g.M@Matrix.Translation((0,0,19))@Matrix.Rotation(math.radians(58),4,'X')
    for i in range(6):g.cyl(0,0,-i*.9,12-i*i*.3,.9,white if i else conc,n=28)
    g.cyl(0,0,1,.6,9,dark,n=8);g.M=keep;g.box(8,-7,8,3,3,9,c)
def missile_c(g,k,c):
    r,l={'cruise':(1.7,26),'nuke':(3.3,38)}[k];w=white if k=='nuke' else mat('aeb6b4',.4,.4,.05)
    g.cyl(0,-l/2,6,r,l*.8,w,axis='y',n=18);g.cyl(0,l*.3,6,r,l*.22,TEAM[1][0] if k=='nuke' else c,.15,18,'y');g.cyl(0,-l/2-1.4,6,r*.8,1.6,dark,axis='y',n=14);g.cyl(0,-l*.05,6,r*1.06,1.6,c,axis='y',n=18)
    for a in range(4):
        b=a*math.pi/2+.78;g.box(math.cos(b)*r*1.9,-l/2+3,6+math.sin(b)*r*1.9-1,r*1.9 if abs(math.cos(b))>.1 else .5,5,1.6,steel2)
    if k=='cruise':g.box(0,1,5.6,17,4.4,.7,c)
def drone_c(g,c):
    sk=mat('d2d6cf',.5,.2,.05);g.cyl(0,-10,6,1.7,18,sk,1.4,12,'y');g.dome(0,7,6,2.4,sk,.9,12,4);g.box(0,0,7,34,3.8,.7,sk,.97,.7);g.box(0,-10,7,11,2.8,.6,c);g.box(-15,0,7.7,4,3.8,.3,c);g.box(15,0,7.7,4,3.8,.3,c)
if job=='icons':
    catcher();g=Mesh();c=TEAM[0][0];cell=60
    for i,k in enumerate(['hq','lab','works','tanks','radar','shield','cyber','drone','cruise','nuke','truck','market']):
        at(g,i*cell+31,40,-32,.92)
        if k=='hq':hall(g,0,1)
        if k=='lab':g.box(0,0,0,30,24,1.4,stone2);g.box(0,0,1.4,26,20,11,stone);windows(g,0,0,2,26,20,10,win,4,5);g.dome(-3,0,12,9,white,1);g.box(-3,-4,13,2.4,12,8,dark,.6);g.box(9,0,12.4,8,14,4,c)
        if k=='works':at(g,i*cell+31,41,30,1.25);works(g)
        if k=='tanks':
            for x,y in ((-9,-8),(9,-8),(-9,9),(9,9)):g.cyl(x,y,0,7.4,13,white,n=24);g.dome(x,y,13,7.4,conc,.35,24);g.cyl(x,y,6,7.6,2.4,c,n=24)
        if k=='radar':dish_c(g,c)
        if k=='shield':
            g.box(0,0,0,24,24,5,conc);g.cyl(0,0,5,10,3,steel2,n=24)
            for x in (-5,0,5):at(g,i*cell+31+x,38,0,.8,10);g.cyl(0,0,0,1.8,18,white,n=12);g.cyl(0,0,18,1.8,6,TEAM[0][0],.1,12)
        if k=='cyber':
            g.box(0,0,0,30,22,2,stone2)
            for q in range(3):g.box(-10+q*10,2,2,8,12,22,dark);[g.box(-10+q*10,-4.2,5+w*4,6,.6,1.8,mat('54d8e0',vary=0,glow=2.2)) for w in range(5)]
        if k in('cruise','nuke'):at(g,i*cell+31,34,-50,1.35,4);missile_c(g,k,c)
        if k=='drone':at(g,i*cell+31,34,-40,1.35,6);drone_c(g,c)
        if k=='truck':at(g,i*cell+31,37,-38,1.45);truck_c(g,c,TEAM[0][1],'truck')
        if k=='market':
            for x,y in ((-8,4),(6,8),(10,-6),(-6,-9)):g.cyl(x,y,0,5.4,13,[c,brick,gold,green][(x+y)%4],n=20);g.cyl(x,y,4,5.7,1,dark,n=20);g.cyl(x,y,9,5.7,1,dark,n=20)
    g.make('i',.2);camera(6*cell,30,12*cell,60,2.6,'icons.png',True)
# ================================================================ land
SP,VP=590,240;TW,TH=576+2*SP,768+2*VP
roads=[59,177,294,465]
def coast(y):return 367+13*np.sin(y*.026)+9*np.cos(y*.05)+4*np.cos(y*.14)+2*np.sin(y*.32)
def river(a):return 384+12*np.sin(a*.043)+6*np.sin(a*.089)+4*np.cos(a*.138)
def rwidth(a):return 21+3*np.cos(a*.17)+6*np.sin(a*.078)+np.maximum(0,(a-311)*.28)
def sway(j,v):
    v=np.asarray(v,float);return np.where((v>104)&(v<664),np.sin((v-104)*math.pi/140)*[24,27,22][j]*np.minimum(1,np.abs(v-384)/70),0)
TOWN=[(j,y) for y in (219,549) for j in range(3)]
ISL=[(556,254,25,42),(387,503,15,21),(563,518,22,31),(394,204,11,13),(546,389,17,13),(634,90,38,84),(741,322,60,29),(816,638,55,71),(714,722,20,22),(875,190,45,69),(983,431,37,54),(554,-40,26,32),(537,858,23,39)]
FIELDS=[(2,150,0),(116,160,1),(236,150,0),(118,292,0),(236,300,2),(6,300,1),(330,302,0),(110,470,1),(238,466,0),(8,470,0),(120,618,0),(236,618,1),(12,610,2),(338,470,1),(330,610,0),(-60,190,0),(-110,330,1),(-70,470,0),(-120,590,2),(-60,640,0),(-190,220,0),(-210,500,1),(-300,150,0),(-280,600,0)]
OIL=[(330,170),(8,440),(115,336),(-40,262),(-90,540),(228,436)]
MINES=[(338,250),(4,250),(334,560),(2,560),(-150,410)]
if job=='land':
    from PIL import Image
    K=2;w,h=TW*K,TH*K
    X,Y=np.meshgrid(np.arange(w)/K-SP,np.arange(h)/K-VP);X=X.astype('f4');Y=Y.astype('f4')
    def noise(n,seed,sy=SY):
        r=np.random.default_rng(seed);gw=int(TW/n)+4;gh=int(TH*sy/n)+4;G=r.random((gh,gw)).astype('f4');u=(X+SP)/n;v=(Y+VP)*sy/n;a=u.astype(int);b=v.astype(int);f=u-a;q=v-b;f=f*f*(3-2*f);q=q*q*(3-2*q)
        return (G[b,a]*(1-f)+G[b,a+1]*f)*(1-q)+(G[b+1,a]*(1-f)+G[b+1,a+1]*f)*q
    def fbm(n,seed,o=4):
        t=0;z=0;k=1
        for i in range(o):t=t+noise(n/2**i,seed+i*31)*k;z+=k;k*=.55
        return t/z
    st=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    col=lambda c:np.array([int(c[i:i+2],16) for i in (0,2,4)],'f4')
    A=np.empty((h,w,3),'f4');A[:]=col('878c46')
    def lay(c,m):
        nonlocal_A=A;m=np.clip(m,0,1)[...,None];A[:]=A*(1-m)+col(c)*m
    m1,m2,m3,fine,grit=fbm(150,1),fbm(70,2),fbm(38,3),noise(3.2,4),noise(1.4,5)
    lay('68783a',st(.50,.66,m1));lay('a79a52',st(.50,.68,m2));lay('bf9f5e',st(.58,.74,m3)*.75);lay('7a8a3c',st(.54,.7,fbm(50,8))*.6);lay('9d7a47',st(.66,.8,fbm(44,9))*.7)
    rough=(m3-.5)*16+(fine-.5)*4
    # dirt round towns, bases and roads
    dirt=np.zeros_like(X);pave=np.zeros_like(X)
    for j,y in TOWN:
        cx=roads[j]+float(sway(j,y))-(3 if j<2 else 4);rx=66 if j<2 else 54;d=((X-cx)/rx)**2+((Y-y-3)/45)**2;dirt=np.maximum(dirt,1-st(.72,1.12,d+rough*.02))
        d=np.maximum(np.abs((X-cx)*.7+(Y-y-3)*1.2),np.abs((X-cx)*.7-(Y-y-3)*1.2));pave=np.maximum(pave,1-st(35,42,d+rough*.35))
    for b in (49,719):
        d=np.maximum(np.abs(X-168)/176,np.abs(Y-b)/36);dirt=np.maximum(dirt,1-st(.86,1.05,d+rough*.012))
    lay('ab8a55',dirt*.92);lay('b9a57c',pave*.75)
    # roads
    rd=np.full_like(X,99)
    for j in range(3):
        xs=roads[j]+sway(j,Y[:,0]);sl=np.gradient(xs,Y[:,0]);dist=np.abs(X-xs[:,None].astype('f4'))/np.sqrt(1+sl[:,None]**2*.9).astype('f4');dist=np.where((Y>74)&(Y<694),dist,99);rd=np.minimum(rd,dist)
    side=[(83,5,.021,0),(685,5,.023,1),(238,9,.03,2),(566,9,.027,.6),(-70,14,.017,1),(150,12,.02,3),(640,10,.024,2)]
    for y0,am,fr,ph in side[:4]:
        ys=y0+am*np.sin(X[0]*fr+ph)+am*.4*np.sin(X[0]*fr*2.7);xm=(X<342);rd=np.minimum(rd,np.where(xm,np.abs(Y-ys[None,:].astype('f4'))*1.45+2.5,99))
    rd=rd+(noise(9,21)-.5)*2.2
    lay('a98851',1-st(9,16,rd+rough*.3));lay('8b8374',1-st(8,10,rd));lay('9d9686',(1-st(2,6.5,rd))*.55);lay('736c5e',(1-st(0,1.1,np.abs(rd-5)))*.3)
    # river, with sandy banks
    rv=np.abs(Y-river(X))-rwidth(X)+(noise(14,31)-.5)*5
    rv=np.where(X<coast(Y)+30,rv,99)
    lay('7e8a40',1-st(6,18,rv));lay('c3a86a',1-st(1,7,rv));lay('6fa39a',1-st(-2,1.2,rv));lay('3f8791',1-st(-9,-2,rv));lay('2c6b80',1-st(-22,-8,rv))
    # sea and islands
    sea=X-coast(Y)-(noise(26,41)-.5)*9;wat=st(0,1.5,sea)
    isl=np.full_like(X,99)
    for a,b,rw,rh in ISL:
        e=np.sqrt(((X-a)/(rw+2))**2+((Y-b)/(rh+2))**2);isl=np.minimum(isl,(e-1)*min(rw,rh)+(noise(17,51)-.5)*7)
    shore=np.where(sea>0,np.minimum(sea,isl),sea)
    lay('c9b077',st(-9,-1,sea)*(sea<40)*st(1,4,rv+(sea>0)*9));
    W0=A.copy();mouth=st(1,6,rv+(sea>9)*9);lay('8fc3b4',st(-.5,1.5,sea)*mouth);lay('4fa3a6',st(3,14,shore)*(sea>0));lay('2f7f98',st(12,34,shore)*(sea>0));lay('21648a',st(30,75,shore)*(sea>0));lay('1b5478',st(80,190,shore+m1*60)*(sea>0))
    foam=(1-st(0,1.3,np.abs(shore-3.4-2*np.sin(m2*40))))*(sea>0)*st(.4,.6,noise(8,61));lay('e6f1e4',foam*.8)
    on=(sea>0);lay('d6bd84',(1-st(-1,1,isl))*on);lay('8d9447',(1-st(-9,-4,isl))*on);lay('6d8038',(1-st(-14,-8,isl))*on*st(.45,.6,m2))
    water=np.maximum(st(-1,1,-rv),wat*st(0,1,isl))
    rip=noise(5,71)*.6+noise(2.3,72)*.4;A[:]*=1+((rip-.5)*.16*water)[...,None]
    lay('d9efe8',water*st(.80,.9,noise(7,73)*.6+noise(3,74)*.4)*.22)
    # soft relief and blades of grass
    H=fbm(90,81,5);gx=np.gradient(H,axis=1)*K*9;gy=np.gradient(H,axis=0)*K*9
    A[:]*=1+(np.clip(-gx*1.2+gy*.6,-.12,.12)*(1-water)*(1-pave))[...,None];A[:]*=1+(((fine-.5)*.13+(grit-.5)*.17)*(1-water))[...,None]
    # airstrips
    for b in (49,719):
        sx=(np.abs(X-232)<12)&(np.abs(Y-b)<47);lay('6b6a66',sx*.95);lay('ece6d2',((np.abs(X-232)<.7)&(np.abs(Y-b)<42)&(((Y-b+100)%11)<6)));lay('ece6d2',((np.abs(np.abs(X-232)-10.4)<.5)&(np.abs(Y-b)<46)))
    img=bpy.data.images.new('paint',w,h);px=np.ones((h,w,4),'f4');px[...,:3]=np.clip(A,0,255)[::-1]/255;img.pixels.foreach_set(px.ravel());img.pack()
    # ground, rising into mountains beyond the battlefield
    nx,ny=600,440;gx=np.linspace(-SP-60,TW-SP+60,nx);gy=np.linspace(-VP-160,TH-VP+260,ny);GX,GY=np.meshgrid(gx,gy)
    def ridged(x,y,seed):
        r=np.random.default_rng(seed);t=np.zeros_like(x)
        for i in range(5):
            f=.011*2**i;p=r.random(4)*6.28;t+=(1-np.abs(np.sin(x*f+p[0]+1.3*np.sin(y*SY*f*.7+p[1]))*np.cos(y*SY*f+p[2]+1.1*np.sin(x*f*.8+p[3]))))**2*.5**i
        return t/1.9
    def height(x,y):
        x=np.asarray(x,float);y=np.asarray(y,float);inland=np.clip((coast(np.clip(y,-240,1000))-26-x)/40,0,1)
        edge=np.clip(np.maximum((-14-y)/90,(y-806)/90),0,1);left=np.clip((-250-x)/160,0,1)*np.clip((np.abs(y-384)-70)/80,0,1)*.55
        return (edge+left*(1-edge))*inland*(25+95*ridged(x,y,5)**1.6)
    GZ=height(GX,GY);V=np.stack([GX,-GY*SY,GZ],-1).reshape(-1,3);I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[1:,:-1],I[1:,1:],I[:-1,1:],I[:-1,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('ground');me.from_pydata(V.tolist(),[],F.tolist());uv=me.uv_layers.new();li=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li);U=np.stack([(GX+SP)/TW,1-(GY+VP)/TH],-1).reshape(-1,2)[li];uv.data.foreach_set('uv',U.astype('f4').ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    gm=bpy.data.materials.new('ground');gm.use_nodes=True;n=gm.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.1
    ti=n.nodes.new('ShaderNodeTexImage');ti.image=img;ti.extension='EXTEND'
    geo=n.nodes.new('ShaderNodeNewGeometry');sep=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(geo.outputs['Position'],sep.inputs[0]);mr=n.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=16;mr.inputs['From Max'].default_value=52;n.links.new(sep.outputs['Z'],mr.inputs['Value'])
    nt=n.nodes.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=.09;nt.inputs['Detail'].default_value=9;n.links.new(geo.outputs['Position'],nt.inputs['Vector']);cr=n.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[0].color=lin('6f6249')+[1];cr.color_ramp.elements[1].color=lin('b9a988')+[1];n.links.new(nt.outputs['Fac'],cr.inputs[0])
    mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';n.links.new(mr.outputs[0],mx.inputs[0]);n.links.new(ti.outputs[0],mx.inputs[6]);n.links.new(cr.outputs[0],mx.inputs[7]);n.links.new(mx.outputs[2],b.inputs['Base Color'])
    bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=3;ms=n.nodes.new('ShaderNodeMath');ms.operation='MULTIPLY';n.links.new(nt.outputs['Fac'],ms.inputs[0]);n.links.new(mr.outputs[0],ms.inputs[1]);n.links.new(ms.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal'])
    me.materials.append(gm);S.collection.objects.link(bpy.data.objects.new('ground',me))
    # trees: rough crowns, five shapes, thousands of instances
    leaf=[mat(c,.9,vary=.40,scale=.75) for c in ('437337','7d9936','266342','9eaa42','457d34')];pine=mat('235644',.9,vary=.35,scale=.7);bark=mat('584133')
    import bmesh
    def blob(g,x,y,z,r,m,sq=.85,seed=0):
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1);q=random.Random(seed)
        P=[]
        for v in bm.verts:k=r*(.80+.42*q.random());P.append((x+v.co.x*k,y+v.co.y*k,z+v.co.z*k*sq))
        g.add(P,[[v.index for v in f.verts] for f in bm.faces],m);bm.free()
    kinds=[]
    for i in range(7):
        g=Mesh();q=random.Random(i)
        if i<5:
            g.cyl(0,0,0,1.1,9,bark,.7,7)
            for j in range(5):a=j*1.3+i;blob(g,3.6*math.cos(a)*(j>0),3.6*math.sin(a)*(j>0),11+q.random()*4+(j==0)*4,4.6+q.random()*1.6,leaf[i],.85,i*9+j)
        else:
            g.cyl(0,0,0,.9,6,bark,.6,7)
            for j in range(5):
                r=6-j*1.05
                g.cyl(0,0,4+j*4.2,r,9-j*.6,pine if j<3 else mat('407856',vary=.36),.1,11)
                for a in range(6):
                    g.cyl(.55*r*math.cos(a+j),.55*r*math.sin(a+j),3.2+j*4.2,r*.53,4.5,pine,.1,5)
        o=g.make('t');o.hide_render=True;kinds.append(o.data);o.location=(0,0,-500)
    def clear(x,y,r=0):
        if x>float(coast(y))-9 or abs(y-float(river(x)))<float(rwidth(x))+7:return False
        for j in range(3):
            if 78<y<692 and abs(x-roads[j]-float(sway(j,y)))<17+r:return False
        for a,b,am,fr,ph in [(0,)+q for q in side[:4]]:
            if x<342 and abs(y-(b+am*math.sin(x*fr+ph)+am*.4*math.sin(x*fr*2.7)))<9:return False
        for j,ty in TOWN:
            if ((x-roads[j]-float(sway(j,ty)))/70)**2+((y-ty-3)/50)**2<1:return False
        if -8<x<350 and (abs(y-49)<48 or abs(y-719)<48):return False
        if any(-22<x-a<48 and -20<y-b<30 for a,b,_ in FIELDS) or any(abs(x-a)<20 and -26<y-b<17 for a,b in OIL+MINES):return False
        return True
    def tree(x,y,k,i=None):
        o=bpy.data.objects.new('t',kinds[random.randrange(7) if i is None else i]);o.location=(x,-y*SY,float(height(x,y)));o.scale=(k,k,k*random.uniform(.9,1.15));o.rotation_euler=(0,0,random.random()*6.28);S.collection.objects.link(o)
    woods=[(random.uniform(-10,350),random.uniform(120,650),random.uniform(18,34)) for _ in range(34)]+[(random.uniform(-580,-20),random.uniform(-60,830),random.uniform(35,95)) for _ in range(85)]
    cnt=0
    for cx,cy,r in woods:
        kind=random.random()
        for _ in range(int(r*r*.075)):
            a=random.random()*6.28;d=r*math.sqrt(random.random());x=cx+d*math.cos(a);y=cy+d*math.sin(a)*.62
            if clear(x,y) and (x<-4 or 112<y<656 ):tree(x,y,random.uniform(.62,.95),random.randrange(5,7) if kind<.22 else random.randrange(5));cnt+=1
    for _ in range(1500):
        x,y=random.uniform(-580,360),random.uniform(-150,960)
        if clear(x,y) and (-6<y<774 or random.random()<.7):tree(x,y,random.uniform(.5,.9));cnt+=1
    for a,b,rw,rh in ISL:
        for _ in range(int(rw*rh/42)):
            t=random.random()*6.28;d=math.sqrt(random.random())*.68;tree(a+rw*d*math.cos(t),b+rh*d*math.sin(t),random.uniform(.6,.9))
    print('trees',cnt)
    # wheat and vegetable plots
    wheat=[mat('d3a53c',.9,vary=.35,scale=1.3),mat('8f9a3f',.9,vary=.35,scale=1.1),mat('b98a3a',.9,vary=.35,scale=1.2)];g=Mesh()
    for a,b,k in FIELDS:
        at(g,a+12,b+4,45);
        g.box(0,0,.1,40,40,.5,mat('8a6a3c'))
        for i in range(13):
            for j in range(9):g.box(-18+i*3,-17.8+j*4.45,.4,2.1,4.2,3+random.random()*1.8 if k!=1 else 1.6+random.random(),wheat[k],.75)
        if k==0:at(g,a+12,b-13,45,.62);house(g,15,12,8,int(a)%6)
    for a,b in OIL:
        at(g,a,b,20);g.box(0,0,0,17,17,1,mat('6e5a3c'))
        for sx in (-1,1):
            for sy in (-1,1):
                for i in range(9):
                    u=6.4*(1-i/10);g.box(sx*u,sy*u,1+i*3.6,1.1,1.1,3.8,wood)
        for i in range(8):u=6.4*(1-i/10)*2+1;z=1+i*3.6;g.box(0,-u/2,z,u,.7,.8,wood);g.box(0,u/2,z,u,.7,.8,wood);g.box(u/2,0,z,.7,u,.8,wood);g.box(-u/2,0,z,.7,u,.8,wood)
        g.box(0,0,33,5,5,2,steel2);g.cyl(0,0,1,.5,32,steel,n=8);g.cyl(14,2,0,4,7,steel,n=16);g.cyl(14,-8,0,3.2,6,steel2,n=16);g.box(-13,3,0,8,9,6,brick)
    rock=mat('8b8069',.95,vary=.4,scale=.3)
    for a,b in MINES:
        at(g,a,b,0)
        for i in range(9):blob(g,random.uniform(-13,13),random.uniform(-3,17),random.uniform(1,6),random.uniform(5,9),rock,.8,int(abs(a)*7+i))
        at(g,a,b+3,30);g.box(0,-9,0,11,8,9,wood);g.box(0,-13.2,0,7,.8,7,dark);g.gable(0,-9,9,12,9,4,tile2,wood);g.box(9,-15,0,5,7,3,steel2);g.box(9,-15,3,4,6,1.6,gold)
    # bridges
    for j in range(3):
        for e in (0,):
            at(g,roads[j],384);ln=92*SY;g.box(0,0,.6,31,ln,1.6,conc);g.box(0,0,2.2,25,ln,.35,mat('a59a82',vary=.25,scale=.8))
            for s in (-1,1):
                g.box(s*14.6,0,2,2,ln,4,stone);
                for i in range(9):g.box(s*14.6,-ln/2+i*ln/8,0,4,5,9 if i%2==0 else 7,pale)
    # bases
    for t,b in ((1,49),(0,719)):
        c,c2=TEAM[t];f=1 if t==0 else -1
        at(g,143,b+3,-32,1.12);hall(g,t,0);at(g,284,b+4,30,1.15);works(g);at(g,36,b+6,-30,1.0);works(g)
        at(g,88,b+4,-32,1);g.box(0,0,0,30,24,1.4,stone2);g.box(0,0,1.4,26,20,11,stone);windows(g,0,0,2,26,20,10,win,4,5);g.dome(-3,0,12,9,white,1);g.box(-3,-4,13,2.4,12,8,dark,.6);g.box(9,0,12.4,8,14,4,c)
        for x,y in ((184,-9),(199,-3),(186,11),(201,16)):at(g,x,b+y);g.cyl(0,0,0,6.6,10,white,n=22);g.dome(0,0,10,6.6,conc,.35,22);g.cyl(0,0,5,6.75,2,c,n=22)
        for x,y,w in ((252,-16,13),(212,18,11)):at(g,x,b+y,45);g.box(0,0,0,15,13,6,green);g.cyl(0,-6.5,6,6.2,13,green,axis='y',n=18)
        for x,y,k in ((14,-22,1),(62,-24,2),(112,-25,0),(166,-26,3),(302,-22,5),(64,30,4),(116,32,1),(168,32,2),(270,32,0),(310,28,3),(322,2,1)):at(g,x,b+y,45 if k%2 else -45,.8);house(g,16,12,9,k)
        # docks
        for v in (-10,14):at(g,378,b+v);g.box(0,0,.5,84,14,2.4,wood);[g.box(x,s*6,-3,2,2,7,dark) for x in range(-40,41,10) for s in (-1,1)]
        at(g,345,b+2);
        for i in range(5):
            for q in range(2):at(g,336+q*12,b-10+i*6,0);g.box(0,0,0,10,6,5,[brick,TEAM[0][1],gold,green,tile][(i+q*2)%5]);(i%2==0) and g.box(0,0,5,10,6,5,[steel2,tile][q])
        at(g,372,b+3,0,1)
        for sx in (-5,5):
            for sy in (-5,5):g.box(sx,sy,2,1.3,1.3,26,gold)
        g.box(4,0,28,46,3,2.6,gold);g.box(-6,0,27,9,8,7,c);g.box(22,0,12,.5,.5,16,dark)
        # shore battery pier
        y=104 if t else 664
        at(g,418,y);g.box(0,0,.4,134,24*1.3,4,conc);g.box(0,0,4.4,130,24*1.2,.5,conc2)
        for x in range(-60,61,12):
            for s in (-1,1):g.box(x,s*15.4,-2,2.4,2.4,8,wood)
        for i in range(3):g.box(-40+i*20,-3,4.8,16,8,6,[c2,steel2,brick][i])
        for j in range(4):
            x=roads[j];at(g,x,y+(2 if j<3 else 0),0 if t==0 else 180,1,0 if j<3 else 4.6)
            g.cyl(0,0,0,15.5,2,stone2,n=28);g.cyl(0,0,2,13.5,8,stone,12.6,28);g.cyl(0,0,10,14,2,pale,n=28)
            for q in range(14):
                a=q*2*math.pi/14;g.box(13*math.cos(a),13*math.sin(a),12,3,3,2.6,pale)
            g.dome(0,0,11.5,8.6,c,.8,24);g.cyl(0,4,14.5,1.5,19,steel2,1.2,12,'y');g.cyl(0,21,14.5,2.1,4,dark,axis='y',n=12);flagpole(g,-11,-9,10,t,17)
    g.make('things',.18)
    camera(290,385,660,830,2.4,'inner.png');camera(TW/2-SP,TH/2-VP,TW,TH,1.1,'outer.png')

if job=='planes':
    # Seen from directly above so the game can turn them: propeller and jet, then drone, cruise and strategic, for each team.
    g=Mesh()
    for t in (0,1):
        for j in range(5):
            g.M=Matrix.Translation(((t*5+j)*64+32,-32,0))
            if j<2:plane_c(g,*TEAM[t],j)
            elif j==2:drone_c(g,TEAM[t][0])
            else:missile_c(g,['cruise','nuke'][j-3],TEAM[t][0])
    g.make('p',.15);camera(320,32,640,64,2.2,'planes.png',True,True)
