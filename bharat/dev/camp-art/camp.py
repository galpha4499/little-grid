"""Original early-medieval military camp and outpost. Native Singularity scene/camera."""
from pathlib import Path
import sys,math,random
P=Path('/tmp/umayyad-grand-camp')
MODE=sys.argv[-1] if sys.argv[-1] in ('camp','outpost','burned') else 'camp'
src=Path('/tmp/umayyad-round2/w/lf.py').read_text()
sys.argv=['camp','armour',str(P),'24']
exec(src.split('def windows(')[0]);exec('def camera('+src.split('def camera(')[1].split('# ===')[0])
C.max_bounces=2;C.diffuse_bounces=1;C.glossy_bounces=1;C.adaptive_min_samples=8;C.samples=24;C.use_denoising=False
L.angle=.145;L.energy=4.2;bg.inputs[1].default_value=.8;S.render.threads_mode='FIXED';S.render.threads=2
R=random.Random(712);g=Mesh();burned=MODE=='burned'
cloth=[
 [mat('c5ad87',.94,vary=.16,scale=1.6),mat('d1ba96',.95,vary=.14,scale=1.55),mat('b39b76',.95,vary=.17,scale=1.7)],
 [mat('c8bb9c',.95,vary=.14,scale=1.45),mat('d1c3a6',.95,vary=.18,scale=1.6),mat('b3a388',.94,vary=.16,scale=1.6)],
 [mat('ae956f',.95,vary=.16,scale=1.55),mat('c3aa82',.93,vary=.15,scale=1.5),mat('9c8563',.95,vary=.18,scale=1.65)]]
burncloth=[mat('85705a',.96,vary=.24,scale=1.5),mat('a18c6d',.96,vary=.28,scale=1.8),mat('6b5946',.95,vary=.25,scale=1.6)]
edge=mat('887047',.97,vary=.22,scale=1.6);seam=mat('aa9571',.94,vary=.16,scale=1.8)
timber=[mat(v,.88,vary=.24,scale=1.1) for v in ['74583b','806144','634a33','97744a']]
rope=mat('837252',.96,vary=.38,scale=1.8);red=mat('8e392d',.94,vary=.16,scale=1.55)
interior=mat('5b4d39',.96,vary=.23,scale=1.6);cloth_dark=mat('947c5f',.94,vary=.18,scale=1.5)
soil=[mat(v,.98,vary=.2,scale=2.4) for v in ['9c855e','ad9670','88734f']]
def rod(p,q,r,m,n=6,r2=None):
    M=g.M;v=Vector(q)-Vector(p)
    g.M=M@Matrix.Translation(Vector(p))@v.to_track_quat('Z','Y').to_matrix().to_4x4()
    g.cyl(0,0,0,r,v.length,m,r2,n)
    g.M=M
def place(x,y,rot=0):
    g.M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rot),4,'Z')
def poly(v,m):
    g.add(v,[tuple(range(len(v)))],m)
def roofsurface(w,d,h,e,side,cloths,variant):
    # Canvas has gentle ridgeline sag, curved tension, and a lightly irregular edge.
    nx,ny=6,10;P=[];F=[]
    for i in range(nx+1):
        u=i/nx
        for j in range(ny+1):
            v=j/ny;y=(v-.5)*d;z=h+(e-h)*u-.47*math.sin(math.pi*u)*math.sin(math.pi*v)-.19*(1-u)*math.sin(math.pi*v)
            x=side*w/2*u; x+=side*.26*math.sin(v*math.pi*4)*u**4
            P.append((x,y,z))
    for j in range(ny):
        for i in range(nx):
            f=(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1)
            F.append(f if side==1 else f[::-1])
    g.add(P,F,cloths[0 if side<0 else 1],True)
    # Fine canvas stitch seams run down the roof. Never add a broad painted stripe.
    for j in (2,5,8):
        v=j/ny;y=(v-.5)*d
        for i in range(nx):
            a=i/nx;b=(i+1)/nx
            p=(side*w/2*a,y,h+(e-h)*a-.47*math.sin(math.pi*a)*math.sin(math.pi*v)-.19*(1-a)*math.sin(math.pi*v)+.04)
            q=(side*w/2*b,y,h+(e-h)*b-.47*math.sin(math.pi*b)*math.sin(math.pi*v)-.19*(1-b)*math.sin(math.pi*v)+.04)
            rod(p,q,.07,seam,4)
    rod((side*w/2,-d/2,e),(side*w/2,d/2,e),.12,edge,5)
def tent(x,y,w,d,h,rot,variant=0,chief=False):
    place(x,y,rot);c=burncloth if burned else cloth[variant%len(cloth)]
    e=2.3 if chief else 1.35;front=-d/2;back=d/2
    # A genuine interior: rear closed gable, front cloth parted, ground visible through the flap.
    poly([(-w/2,back,e),(0,back,h),(w/2,back,e),(w/2,back,.18),(-w/2,back,.18)],c[2])
    for side in (-1,1):
        roofsurface(w,d,h,e,side,c,variant)
        poly([(side*w/2,front,e),(side*w/2,back,e),(side*w/2,back,.17),(side*w/2,front,.17)],c[2])
    # Darkened parted front flaps, with rolled canvas and genuine entrance recess.
    a=w*(.22 if chief else .18);z=h*.50
    poly([(-w/2,front,e),(0,front,h),(-a,front-.55,z),(-a,front-.78,.25),(-w/2,front,.17)],c[0])
    poly([(0,front,h),(w/2,front,e),(w/2,front,.17),(a,front-.72,.25),(a,front-.50,z)],c[2])
    poly([(-a,front-.55,z),(0,front,h),(a,front-.50,z)],c[1])
    for side in (-1,1):
        rod((side*a,front-.48,z),(side*a,front-.77,.18),.21,cloth_dark,7)
        rod((side*w/2,front,e),(side*w/2,front,.15),.15,timber[1],5)
        for q in (-1,1):
            xx=side*w/2; yy=q*(d/2-1.1)
            rod((xx,yy,e),(xx+side*2.7,yy+q*.6,.22),.065,rope,5)
            g.cyl(xx+side*2.7,yy+q*.6,0,.16,.75,timber[2],.11,n=6)
    rod((0,front,h),(0,back,h),.16,seam,6)
    # A subdued ridge pole and small projecting awning distinguish the command tent.
    for q in (-1,1):rod((0,q*d/2,.22),(0,q*d/2,h+.2),.19,timber[0],6,.15)
    if chief:
        aw=10.4;awz=h*.48;dy=front-6.9
        poly([(-aw/2,front-.1,awz+2.0),(aw/2,front-.1,awz+2.0),(aw/2,dy,awz),(-aw/2,dy,awz)],c[1])
        poly([(-aw/2,dy,awz),(aw/2,dy,awz),(aw/2,dy,awz-.82),(-aw/2,dy,awz-.82)],red if not burned else cloth_dark)
        for sg in (-1,1):
            rod((sg*aw/2,dy,.1),(sg*aw/2,dy,awz),.22,timber[1],8,.17)
            rod((sg*aw/2,dy,awz),(sg*aw/2,front,awz+1.4),.13,timber[0],5)
        # Pennant at the pavilion front; team red only on cloth trim and pennant.
        rod((0,front-.9,h+.1),(0,front-.9,h+6.4),.145,timber[1],7,.09)
        pts=[]
        for i in range(6):
            xx=i*1.1;yy=front-.9+math.sin(i*1.25)*.43
            pts.extend([(xx,yy,h+3.8),(xx,yy,h+6.4-i*.13)])
        g.add(pts,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(5)],red)
def fence(rad):
    # Hand-hewn low posts with horizontal wood rails; gap centred on the front road.
    g.M=Matrix.Identity(4);N=math.ceil(math.tau*rad/6.0);pts=[]
    for j in range(N):
        a=j/N*math.tau;rr=rad+R.uniform(-.6,.6);p=(rr*math.cos(a),rr*math.sin(a))
        gap=p[1]<0 and abs(p[0])<(17 if rad>50 else 10)
        pts.append((p,gap or burned and R.random()<.35))
    for i,((x,y),gap) in enumerate(pts):
        if gap:continue
        h=R.uniform(3.25,4.2) if rad>50 else R.uniform(2.7,3.6)
        g.cyl(x,y,0,.48,h,R.choice(timber),.32,n=7)
        ((u,v),bad)=pts[(i+1)%N]
        if bad:continue
        for z in (1.0,2.6):rod((x,y,z),(u,v,z+R.uniform(-.12,.12)),.21,timber[i%len(timber)],5)
def camp():
    # Original ground lot 86×50 projected radii; clear central plaza and entrance aisle.
    small=[(-43,54,17,20,-8),(-15,57,18,20,6),(17,55,17,21,-5),(45,51,18,21,10),
           (-59,21,17,22,9),(-34,24,16,20,-9),(34,24,18,20,8),(59,20,17,21,-10),
           (-53,-15,18,22,-8),(51,-18,17,21,10),(-40,-45,19,22,7),(40,-45,18,22,-7)]
    for i,(x,y,w,d,rot) in enumerate(small):
        if burned and i%2:continue
        tent(x,y,w,d,11.8+(i%3)*1.0,rot,i)
    if not burned:tent(0,-5,33,27,23,0,1,True)
    fence(84)
def outpost():
    for i,(x,y,w,d,rot) in enumerate([(-23,15,15,17,-8),(1,24,15,17,8),(23,15,15,17,-8)]):
        tent(x,y,w,d,10.9+(i%2)*1.1,rot,i)
    tent(0,-11,21,17,16.5,0,1,True)
    fence(43)
(camp if MODE in ('camp','burned') else outpost)()
g.M=Matrix.Identity(4)
o=g.make('Original Umayyad military camp',.025)
if MODE=='outpost':W,H,AX,AY=114,108,57,70
else:W,H,AX,AY=204,176,102,112
o.matrix_world=Matrix.Translation((AX,-AY*SY,0))
catcher()
camera(W/2,H/2,W,H,3,MODE+'-raw.png',True)
