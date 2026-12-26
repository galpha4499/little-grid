# Buildings and cities in slate, concrete and glass, for the game camera in render.py.
#   python render_slate.py build|cities OUTDIR SCALE SAMPLES      (Blender 4.3, or pip install bpy==4.3.0)
#   python pack_slate.py OUTDIR
import sys
from pathlib import Path
from contextlib import contextmanager
job,dest,K,SP=sys.argv[1:5];K=float(K);ONLY=sys.argv[5].split(',') if len(sys.argv)>5 else None
art=Path(__file__).parent
sys.argv=['x',job,dest,SP]
src=(art/'render.py').read_text()
exec(src.split('def windows(')[0]);exec('def camera('+src.split('def camera(')[1].split('# ===')[0])
from math import cos,sin,pi,radians
L.angle=.11;L.energy=4.25;bg.inputs[1].default_value=.82;C.adaptive_threshold=.03;C.max_bounces=3
def solid(c,r=.75):return mat(c,r,vary=0)
con=mat('a9b0af',.9,vary=.14,scale=.45);conl=mat('d2d5cf',.88,vary=.09,scale=.4);cond=mat('6f7a80',.9,vary=.14,scale=.5)
slate_=mat('5a6e80',.55,.25,.07);slated=mat('3f5160',.6,.2,.07);edge=solid('91a3ad');black=solid('17212a');gun=mat('33404a',.45,.45,0);steel_=mat('7d8b95',.36,.55,0)
amber=mat('ffb53c',.4,vary=0,glow=1.5);sand=mat('a89a78',.95,vary=.2,scale=1.6);yel=solid('e8b23a');olive=mat('5d6450',.9,vary=.12)
@contextmanager
def local(g,x,y,z=0,rx=0,ry=0,rz=0,k=1):
    b=g.M;g.M=b@Matrix.Translation((x,y,z))@Matrix.Rotation(radians(rz),4,'Z')@Matrix.Rotation(radians(ry),4,'Y')@Matrix.Rotation(radians(rx),4,'X')@Matrix.Scale(k,4)
    try:yield
    finally:g.M=b
def prism(g,z,h,m,pts,top=1,cx=0,cy=0):
    n=len(pts);v=[(cx+x,cy+y,z) for x,y in pts]+[(cx+x*top,cy+y*top,z+h) for x,y in pts]
    g.add(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def octo(w,d,c):a,b=w/2,d/2;return [(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)]
cyan=mat('6fe3ff',.3,vary=0,glow=2.2)

# ---------------------------------------------------------------- parts
brk=mat('9c5f49',.9,vary=.2,scale=.9);brkd=mat('74463a',.9,vary=.2,scale=.9);stn=mat('d8cbb0',.88,vary=.1,scale=.5);stnd=mat('b7a889',.9,vary=.12,scale=.5);wht=mat('eceae2',.8,vary=.05)
wd=mat('8a6743',.85,vary=.25,scale=1.3);wdl=mat('b98f5f',.85,vary=.25,scale=1.3);logs=mat('94704a',.9,vary=.35,scale=1);soil=mat('6e5236',.95,vary=.25,scale=.8);tar=mat('4a5054',.95,vary=.12,scale=.7)
glas=mat('3f6d80',.1,.55,.1);glasd=mat('24414f',.12,.5,.1);warm=mat('ffc978',.4,vary=0,glow=.5);wind=mat('2c3c46',.2,.35,0);copper=mat('b8763f',.4,.7,.15);goldm=mat('d9a441',.3,.85,.08);hot=mat('ff8a2e',.4,vary=0,glow=3.2)
leafs=[mat(c,.95,vary=.3,scale=.9) for c in('4c7d38','6b953d','3b6a3c')];hay=mat('d9ad45',.95,vary=.3,scale=1.4)
def slab(g,w,d,c=6,h=1.2,m=None):prism(g,0,h,cond,octo(w,d,c));prism(g,h,.5,m or con,octo(w-2,d-2,c),.99)
def panes(g,x,y,z,w,d,h,sx=3.4,sz=4.4,ww=1.9,wh=2.7,lit=3,m=None,seed=1):
    q=random.Random(seed);n=max(1,int((w-1.5)/sx));k=max(1,int(h/sz))
    for j in range(k):
        v=z+1.2+j*sz
        for i in range(n):
            u=x+(i-(n-1)/2)*sx
            for s in(-1,1):
                g.box(u,y+s*(d/2+.12),v-.25,ww+.6,.3,wh+.5,edge);g.box(u,y+s*(d/2+.24),v,ww,.3,wh,warm if q.random()*9<lit*.42 else m or wind)
        e=max(1,int((d-1.5)/sx))
        for i in range(e):
            u=y+(i-(e-1)/2)*sx
            for s in(-1,1):
                g.box(x+s*(w/2+.12),u,v-.25,.3,ww+.6,wh+.5,edge);g.box(x+s*(w/2+.24),u,v,.3,ww,wh,warm if q.random()*9<lit*.42 else m or wind)
def flat(g,x,y,z,w,d,team=None,cap=1.5):
    if team:g.box(x,y,z-1.1,w+.5,d+.5,.95,team)
    g.box(x,y,z,w+1.3,d+1.3,.55,edge);g.box(x,y,z+.5,w+.9,d+.9,cap,slate_,.97);g.box(x,y,z+.35+cap,w-1,d-1,.25,slated)
def pitched(g,x,y,z,w,d,h,wall,m=None):
    g.gable(x,y,z,w,d,h,m or slate_,wall,1.1);g.box(x,y,z+h-.25,w+2.6,.9,.6,edge)
    n=int(w/2.4)
    for i in range(n+1):
        u=x-w/2+i*w/n
        for s in(-1,1):
            a=d/2+1.1;P=[(u-.18,y+s*a,z+.05),(u+.18,y+s*a,z+.05),(u+.18,y+s*.2,z+h+.1),(u-.18,y+s*.2,z+h+.1),(u-.18,y+s*a,z+.4),(u+.18,y+s*a,z+.4),(u+.18,y+s*.2,z+h+.45),(u-.18,y+s*.2,z+h+.45)]
            g.add(P,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],slated)
def vent(g,x,y,z,k=1):g.box(x,y,z,3.4*k,3.4*k,1.7*k,slated,.94);g.cyl(x,y,z+1.6*k,1.25*k,.35,black,n=16);g.cyl(x,y,z+1.85*k,.4*k,.3,steel_,n=8)
def door(g,x,y,z,w,h,m=None):g.box(x,y,z,w+1.4,.7,h+.9,slate_);g.box(x,y-.3,z,w,.5,h,m or steel_);[g.box(x,y-.62,z+.7+j*1.5,w-.6,.14,.25,slated) for j in range(int(h/1.5))]
def stack(g,x,y,z,r,h,team=None,m=None):
    g.cyl(x,y,z,r*1.25,1.6,cond,n=20);g.cyl(x,y,z+1,r,h-1,m or conl,r*.72,20)
    for f in(.55,.97):g.cyl(x,y,z+h*f,r*(1-.28*f)+.28,1.0,team if team and f>.9 else edge,n=20)
    g.cyl(x,y,z+h+.6,r*.55,.25,black,n=16)
def tank(g,x,y,z,r,h,team=None,m=None):
    g.cyl(x,y,z,r,h,m or wht,n=26);g.cyl(x,y,z+h,r+.25,.5,edge,n=26);g.cyl(x,y,z+h+.4,r*.98,.9,m or wht,r*.35,26)
    if team:g.cyl(x,y,z+h*.62,r+.16,h*.16,team,n=26)
    for i in range(int(h/1.3)):g.box(x+r*.72,y-r*.72,z+.6+i*1.3,1.1,.3,.2,gun)
def flag(g,x,y,z,h,team,w=8):
    g.cyl(x,y,z,.45,h,steel_,.28,8);g.cyl(x,y,z+h,.5,.7,goldm,n=10);P=[];F=[];n=7
    for i in range(n+1):
        u=i/n;v=y+.9*sin(u*5)*u;P+=[(x+.3+u*w,v,z+h-.6-u*.6),(x+.3+u*w,v,z+h-5.4+u*.7)]
    g.add(P,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],team,True)
def tree(g,x,y,z,k=1,i=0):
    q=random.Random(int(x*7+y*13+i));g.cyl(x,y,z,.45*k,3*k,wd,n=7)
    for j in range(6):
        a=j*1.1;r=1.9*k*(.8+.4*q.random());R=0 if j==0 else 1.25*k;ball(g,x+R*cos(a),y+R*sin(a),z+(3.6+q.random()*1.4+(j==0)*1.1)*k,r,leafs[(i+j)%3],q)
def ball(g,x,y,z,r,m,q=None,n=10,k=6,sq=.9,rough=.16):
    P=[];F=[]
    for j in range(k+1):
        a=-pi/2+j/k*pi
        for i in range(n):
            f=1+(q.random()-.5)*rough*2 if q else 1;P.append((x+r*f*cos(a)*cos(i*2*pi/n),y+r*f*cos(a)*sin(i*2*pi/n),z+r*f*sq*sin(a)))
    for j in range(k):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    g.add(P,F,m,True)
def beam(g,a,b,r,m,n=6):
    a=Vector(a);b=Vector(b);v=b-a;base=g.M;g.M=base@Matrix.Translation(a)@v.to_track_quat('Z','Y').to_matrix().to_4x4();g.cyl(0,0,0,r,v.length,m,n=n);g.M=base
def lattice(g,x,y,z,w,h,top,m,n=6,r=.34):
    c=lambda f,i:(x+(-1,1,1,-1)[i]*w*(1-f+f*top)/2,y+(-1,-1,1,1)[i]*w*(1-f+f*top)/2,z+h*f)
    for i in range(4):beam(g,c(0,i),c(1,i),r*1.25,m)
    for j in range(n):
        for i in range(4):
            beam(g,c(j/n,i),c((j+1)/n,(i+1)%4),r*.7,m,5);beam(g,c((j+1)/n,i),c((j+1)/n,(i+1)%4),r*.8,m,5)
def crates(g,x,y,z,team,n=3,seed=1):
    q=random.Random(seed)
    for i in range(n):
        w=2.6+q.random()*1.2;g.box(x+(i%2)*3.3,y+(i//2)*3.2,z,w,w,w*.8,[wdl,olive,team][(i+seed)%3]);g.box(x+(i%2)*3.3,y+(i//2)*3.2,z+w*.8,w*.8,.4,.2,slated)
def box20(g,x,y,z,m,rz=0):
    with local(g,x,y,z,rz=rz):
        g.box(0,0,0,9,3.6,3.7,m)
        for i in range(7):g.box(-3.8+i*1.27,-1.86,.4,.3,.15,2.9,black);g.box(-3.8+i*1.27,0,3.7,.3,3.3,.12,slated)
def fence(g,x0,y0,x1,y1,z,m=None):
    n=max(1,int(math.hypot(x1-x0,y1-y0)/4))
    for i in range(n+1):f=i/n;g.box(x0+(x1-x0)*f,y0+(y1-y0)*f,z,.4,.4,3.2,m or steel_)
    for h in(1.2,2.6):beam(g,(x0,y0,z+h),(x1,y1,z+h),.13,m or steel_,5)
def fort(g,team):
    # apron and sloping glacis
    prism(g,0,1.1,cond,octo(45,45,8));prism(g,1.1,3.4,con,octo(42.5,42.5,8),.945)
    # joints cut into the apron
    # curtain walls: pre-cast blast panels with armour coping
    for r in range(4):
        with local(g,0,0,4.4,rz=r*90):
            gate=r==0
            for i in range(5):
                x=(i-2)*4.6
                if gate and i==2:continue
                g.box(x,-17.4,0,4.35,3.1,8.2,conl if i%2 else con,.97,.72)
                g.box(x,-19.0,1.1,3.0,.5,3.6,cond)
                g.box(x,-17.3,8.1,4.5,2.9,1.35,slate_,.95)
                g.box(x,-18.65,8.35,1.7,.5,.55,black)
            if not gate:g.box(0,-19.05,5.35,16,.35,.75,team)
    # corner casemates
    for sx in(-1,1):
        for sy in(-1,1):
            cx,cy=sx*15.6,sy*15.6
            prism(g,1.1,12.2,con,octo(12.4,12.4,3.5),.86,cx,cy)
            prism(g,11.0,.9,team,octo(11.25,11.25,3.2),.99,cx,cy)
            prism(g,13.2,2.3,black,octo(9.6,9.6,2.8),1,cx,cy)
            for k_ in range(8):
                a=radians(k_*45+22.5);
            for rz in range(0,360,90):
                with local(g,cx,cy,13.5,rz=rz):
                    g.box(0,-4.75,.25,4.6,.35,1.15,amber)
            prism(g,15.3,2.3,slate_,octo(12.6,12.6,3.6),.8,cx,cy)
            prism(g,15.2,.5,edge,octo(12.95,12.95,3.7),1,cx,cy);prism(g,17.6,.55,slated,octo(8.2,8.2,2.4),.95,cx,cy)
            g.box(cx,cy-3.1,17.75,2.6,.7,.5,team)
            g.cyl(cx,cy,18.1,1.7,.7,gun,n=14);g.cyl(cx,cy,18.8,1.2,.45,steel_,n=14)
    # keep
    prism(g,4,13.6,con,octo(22,20,4.5),.9)
    for rz,w,o in((0,12,10),(90,10,11),(180,12,10),(270,10,11)):
        with local(g,0,0,0,rz=rz):
            for s in(-1,1):
                with local(g,s*w*.27,-o+.55,8.6,rx=-4):
                    g.box(0,0,0,w*.46,1.5,6.2,slate_,.93);g.box(0,-.82,1.0,w*.36,.3,.55,edge);g.box(0,-.8,3.6,w*.32,.35,.85,amber)
    prism(g,16.3,1.0,team,octo(20.8,18.8,4.3),.99)
    prism(g,17.25,.45,edge,octo(23.4,21.4,4.9),1);prism(g,17.7,1.5,slate_,octo(23,21,4.8),.9)
    prism(g,19.2,.5,slated,octo(19.6,17.6,4),.97)
    # roof: gun turret
    with local(g,1.4,-2.4,19.6,rz=24 ):
        g.cyl(0,0,0,5.2,1.0,gun,n=24)
        prism(g,1.0,4.0,slate_,[(-4.6,-3.6),(-2.4,-5.6),(2.4,-5.6),(4.6,-3.6),(4.6,3.6),(3,5),(-3,5),(-4.6,3.6)],.76)
        g.box(0,-.3,5.0,1.5,5.2,.22,team)
        for s in(-1,1):
            g.cyl(s*1.35,-15.4,3.0,.62,11,gun,n=12,axis='y');g.cyl(s*1.35,-16.6,3.0,.95,2.2,steel_,n=12,axis='y');g.box(s*1.35,-5.6,1.9,1.9,1.8,2.3,slated)
        g.cyl(-1.6,2,5.0,1.2,.6,black,n=14);g.box(1.8,1.6,5.0,1.4,1.6,1,gun)
    # radar and mast
    with local(g,-7.0,2.6,19.6):
        g.cyl(0,0,0,1.5,3.2,slated,1.0,14)
        with local(g,0,0,4.4,rz=30,rx=-14):
            g.box(0,0,-.4,8.6,.9,3.9,steel_);g.box(0,-.55,-.1,7.8,.25,3.2,gun)
            for i in range(5):g.box(-3.1+i*1.55,-.75,-.1,.2,.2,3.2,edge)
    g.cyl(6.6,5.4,19.6,.55,19,steel_,.32,10);g.box(6.6,5.4,30,3.6,.35,.35,steel_);g.box(6.6,5.4,33,2.4,.3,.3,steel_)
    g.cyl(6.6,5.4,38.4,.55,.9,amber,n=10)
    # pennant
    n=7;P=[];F=[]
    for i in range(n+1):
        u=i/n;y=5.4+.9*sin(u*5)*u
        P+=[(6.9+u*9.5,y-.0,36.9-u*.7),(6.9+u*9.5,y,31.6+u*.9)]
    for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2))
    g.add(P,F,team,True)
    # gatehouse: portal, blast doors, hazard sill, ramp
    g.box(-4.1,-18.4,3.4,3.2,5.2,11.2,slate_,.92);g.box(4.1,-18.4,3.4,3.2,5.2,11.2,slate_,.92)
    g.box(0,-18.2,12.4,12.2,5.6,2.8,slate_,.93);g.box(0,-21.0,13.2,8.6,.35,1.15,team)
    g.box(0,-17.7,4,5.4,2.4,8.5,black)
    for s in(-1,1):
        g.box(s*1.33,-19.1,4.2,2.5,.5,8,steel_);
        for j in range(3):g.box(s*1.33,-19.4,5.2+j*2.3,1.9,.25,.5,slated)
    for i in range(6):g.box(-3.1+i*1.25,-21.1,4.35,.62,.5,.55,yel if i%2==0 else black)
    g.add([(-3.6,-20.6,4.3),(3.6,-20.6,4.3),(4.4,-27,.1),(-4.4,-27,.1),(-3.6,-20.6,0),(3.6,-20.6,0)],[(3,2,1,0),(0,4,3),(2,5,1),(0,1,5,4)],conl)
    for s in(-1,1):g.box(s*5.6,-22.6,0,1.5,5.4,2.4,conl,.8,.95)
    g.cyl(-4.1,-21.2,11.2,.6,.5,amber,n=10,axis='y');g.cyl(4.1,-21.2,11.2,.6,.5,amber,n=10,axis='y')
    # yard clutter
    for i,(x,y) in enumerate(((-12.2,-6),(-12.2,-2.6),(-12.4,.9))):g.box(x,y,4.4,3,2.8,2.4,olive if i%2 else sand);g.box(x,y,6.8,2.7,.5,.3,slated)
    for i in range(3):g.cyl(12.6,-5+i*2.7,4.4,1.15,3,team if i==1 else gun,n=12)
    g.box(12.4,5,4.4,3.6,5.5,3.2,slated,.94);[g.box(12.4,3.2+i*1.2,7.6,3,.5,.3,edge) for i in range(4)]
    # sandbags beside the ramp
    for sx in(-1,1):
        for r_ in range(2):
            for i in range(4-r_):
                with local(g,sx*(9.2+i*2.1+r_),-24.2+abs(i-1.5)*.5,.1+r_*1.25,rz=sx*6*(i-1)):g.box(0,0,0,2.0,1.5,1.25,sand,.84)
def data(g,team):
    prism(g,0,1.2,cond,octo(50,38,5));prism(g,1.2,1.0,con,octo(48,36,5),.985)
    # server halls: ribbed armour with lit racks behind glass
    for i,(x,h) in enumerate(((-14.2,13.5),(0,17.5),(14.2,13.5))):
        g.box(x,2.5,2.2,12.6,25,h,con,.985,.985)
        g.box(x,2.5,2.2+h,13.4,25.8,1.5,edge,.985);g.box(x,2.5,3.2+h,12.6,25,1.4,slate_,.93)
        for j in range(4):
            u=x-4.35+j*2.9
            g.box(u,-10.4,4.0,2.0,.7,h-4.6,black);g.box(u,-10.75,4.4,1.1,.35,h-5.6,cyan)
        g.box(x,-10.5,2.2+h-2.0,12.9,.8,1.25,team)
        # roof chillers
        for a in(-3.1,3.1):
            for b in(-4.5,2.5,9.5):
                g.box(x+a,b,4.6+h,5,5.4,1.9,slated,.95);g.cyl(x+a,b,6.4+h,1.95,.45,black,n=18);g.cyl(x+a,b,6.75+h,.6,.3,steel_,n=10)
    # side face: louvres and light strips
    for j in range(6):
        y=-6.5+j*3.6
        g.box(20.6,y,4.2,.8,2.5,8.3,slate_);g.box(21.05,y,5.0,.35,1.5,1.0,cyan)
    g.box(20.7,2.5,13.3,.7,24,1.1,team)
    # link bridge, entrance and steps
    g.box(0,-13.4,2.2,9.5,6,6.2,slate_,.93);g.box(0,-16.5,2.6,3.8,.5,4,black);g.box(0,-16.7,6.9,6.2,.35,.95,team);g.box(0,-18,1.6,6,3,.8,conl)
    # AI core: glowing sphere held in a ring above the central hall
    g.cyl(0,-2.2,20.6,4.6,1.5,gun,n=26);g.cyl(0,-2.2,22.1,3.6,1.6,slate_,2.4,22)
    P=[];F=[];n=18;k=9;R=4.7;zc=29.2
    for j in range(k+1):
        a=-pi/2+j/k*pi
        for i in range(n):P.append((R*cos(a)*cos(i*2*pi/n),-2.2+R*cos(a)*sin(i*2*pi/n),zc+R*sin(a)))
    for j in range(k):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    g.add(P,F,mat('8feaff',.18,vary=0,glow=1.35),True)
    for q in range(24):
        a=q*2*pi/24
        with local(g,0,-2.2,zc,rx=18):
            g.box(6.5*cos(a),6.5*sin(a),-.75,1.9,1.9,1.5,team if q%6==0 else steel_)
    # generator, tanks and cooling pipes
    g.box(-20.5,-13.5,2.2,6,5,4,slated,.95);g.box(-20.5,-13.5,6.2,4.6,3.6,.5,edge)
    for i in range(2):g.cyl(16.5+i*4.2,-14.5,2.2,1.75,6.2,conl,n=18);g.cyl(16.5+i*4.2,-14.5,6.4,1.85,.9,team,n=18)
    g.cyl(-11.5,-14,3.2,.6,7,steel_,n=10,axis='x')
    # antenna with a warning light
    g.cyl(-17.5,11,17.6,.5,17,steel_,.28,10);g.box(-17.5,11,27,3,.3,.3,steel_);g.cyl(-17.5,11,34.5,.55,.8,amber,n=10)

# ---------------------------------------------------------------- the buildings. Front is -y, the camera also sees +x.
def farm(g,team,go):
    go(0,2,45);g.box(0,0,.05,40,40,.55,soil);q=random.Random(3)
    for i in range(14):
        for j in range(26):
            h=2.6+q.random()*1.7;g.box(-18.4+i*2.83,-18.6+j*1.49,.4,1.75,1.3,h,hay,.62);
            if q.random()<.35:g.box(-18.4+i*2.83,-18.6+j*1.49,.4+h,.7,.6,.9,goldm,.3)
    go(0,-15,45,.66);slab(g,24,19,3,.6);g.box(-2,0,1.2,14,11,7,brk);g.box(-2,0,1.2,14.6,11.6,1.4,stnd);panes(g,-2,0,2.2,14,11,5.6,4,5,1.8,2.6,6);pitched(g,-2,0,8.2,14,11,5.4,brk)
    door(g,5.3,-5.6,1.2,0.1,0.1) if 0 else None;tank(g,9,2,1,3,13,team,steel_);flag(g,-9.5,-7,1,16,team,7)
def camp(g,team,go):
    slab(g,46,36,5,.6)
    for x in(-9,0,9):
        for y in(-2,11):g.box(x,y,1,1.3,1.3,10,wd)
    g.box(0,4.5,1,17,10,2.6,cond);g.box(1,4.5,3.6,15,2.4,1.2,logs);g.cyl(2.5,3.1,4.3,3.1,.35,steel_,axis='y',n=30);g.cyl(2.5,2.9,4.3,.7,.7,gun,axis='y',n=12)
    pitched(g,0,4.5,11,24,17,5.6,wd);g.box(0,-4.4,10.9,25.5,.5,1.2,team)
    for j in range(4):
        for i in range(6-j):
            y=-15+i*3.05+j*1.52;g.cyl(-22.5,y,2.6+j*2.6,1.5,14,logs,axis='x',n=14);g.cyl(-8.45,y,2.6+j*2.6,1.15,.12,wdl,axis='x',n=14)
    for i,(x,y) in enumerate(((7,-11),(14,-11),(14,-4.5))):
        for j in range(4 if i else 3):g.box(x,y,1.1+j*1.35,6,5,1.05,wdl);[g.box(x+a,y,2.1+j*1.35,.5,5,.3,wd) for a in(-2,2)]
    g.box(17.5,9,1,5.5,6,8,conl);panes(g,17.5,9,2.4,5.5,6,5,3,5,1.8,2.4,6);flat(g,17.5,9,9,5.5,6,team,1)
    beam(g,(-15,10,1),(-15,10,17),.7,gun);beam(g,(-15,10,16.5),(-15,-9,18),.55,yel);beam(g,(-15,-8,18),(-15,-8,11.5),.12,black)
def mine(g,team,go):
    slab(g,46,34,5,.6)
    g.box(-1,7,1,22,14,12,con);g.box(-1,-.2,1,11,1,9.6,slate_);g.box(-1,-.8,1,8,1,8.2,black);[g.box(-1+x,-1.2,8.2,1.2,.5,.6,amber) for x in(-3,3)]
    for i in range(3):g.box(-9.5+i*8.5,7,13,1.1,14.6,.9,slated)
    flat(g,-1,7,13,22,14,team)
    lattice(g,2,6,15,9,21,.55,slate_,5,.42);g.cyl(2,3.4,37,4.2,.9,team,axis='y',n=28);g.cyl(2,3.2,37,3.2,1.3,black,axis='y',n=28);g.cyl(2,3,37,1,1.8,steel_,axis='y',n=12)
    for a in range(6):b=a*pi/3;beam(g,(2,3.8,37),(2+3.8*cos(b),3.8,37+3.8*sin(b)),.25,steel_)
    beam(g,(2,2,41),(-13,-1,14),.14,black)
    for y in(-13.2,-10.4):g.box(0,y,1,44,.6,.7,steel_)
    for i in range(14):g.box(-21+i*3.2,-11.8,.8,.9,4.6,.35,wd)
    q=random.Random(5)
    for i in range(3):
        x=-14+i*9.5;g.box(x,-11.8,2.2,7,4.4,3.4,gun,1.1);g.box(x,-11.8,2.8,7.3,4.7,.7,team if i==1 else edge)
        for j in range(9):ball(g,x-2.6+q.random()*5.2,-13+q.random()*2.4,5.6+q.random()*.8,1.05,[cond,steel_,copper][j%3],q,6,4,.8,.3)
        for a in(-2.2,2.2):g.cyl(x+a,-14.3,2,.95,.6,black,axis='y',n=12)
    with local(g,15.5,2,1):
        beam(g,(0,8,2),(0,-6,13),1.4,slate_);[beam(g,(0,8-i*3.4,2+i*2.7),(0,8-i*3.4,0),.45,steel_) for i in range(4)];g.box(0,-7,8.5,6.5,6,6,conl,.75);g.box(0,-7,14.3,6,5.4,.8,team)
        for j in range(24):ball(g,-1+q.random()*4,-9+q.random()*4,.5+q.random()*1.6,1.3,[cond,steel_][j%2],q,6,4,.8,.3)
def well(g,team,go):
    slab(g,34,26,4,.5);g.box(-1,0,.8,18,8,1.4,cond)
    for s in(-1.7,1.7):
        beam(g,(-4.5,s,2),(0,s,17),.55,slate_);beam(g,(4.5,s,2),(0,s,17),.55,slate_);beam(g,(-2.4,s,9),(2.4,s,9),.35,edge)
    with local(g,0,0,17.6,ry=-9):
        g.box(-.5,0,-.6,23,1.7,2.1,team);g.box(-.5,-.95,0,21,.25,.5,edge)
        prism(g,-3.2,6.6,slate_,[(10.5,-1.3),(13.6,-1.3),(13.6,1.3),(10.5,1.3)],1);g.box(-11.5,0,-3.6,3.2,4.4,5.4,gun)
    beam(g,(12.2,0,15),(12.2,0,2),.22,black);g.cyl(12.2,0,1,1.5,2.4,steel_,n=14);g.cyl(12.2,0,3.4,.8,1.4,copper,n=12)
    with local(g,-9.5,0,5):g.cyl(0,-2.9,0,3.6,1.1,gun,axis='y',n=22);g.box(0,-3.2,-5.2,1.6,.8,8,slate_);g.box(-1,0,-3.6,6,4.4,3.2,slated)
    tank(g,-11,9,1,3.8,8.5,team);tank(g,-2.2,10,1,3.3,7,None);beam(g,(12,2,1.6),(12,10,1.6),.4,steel_);beam(g,(12,10,1.6),(1,10,1.6),.4,steel_);g.box(11.5,8,1,5,4.5,4.6,conl);flat(g,11.5,8,5.4,5,4.5,None,.7)
def rig(g,team,go):
    for x in(-15,15):
        for y in(-12,12):g.cyl(x,y,-8,2.7,20,yel,2.3,18);g.cyl(x,y,1.5,3,1.2,slated,n=18)
    for y in(-12,12):beam(g,(-15,y,0),(15,y,10),.5,steel_);beam(g,(15,y,0),(-15,y,10),.5,steel_)
    beam(g,(15,-12,0),(15,12,10),.5,steel_);beam(g,(15,12,0),(15,-12,10),.5,steel_)
    g.box(0,0,11.5,40,32,2,slated);g.box(0,0,13.4,41,33,.7,edge);g.box(0,0,14,40,32,.7,cond);g.box(0,-16.6,12,34,.4,1.1,team);g.box(20.6,0,12,.4,26,1.1,team)
    fence(g,-19.5,-15.7,19.5,-15.7,14.6,yel);fence(g,19.7,-15.7,19.7,15.7,14.6,yel)
    lattice(g,-2,3,14.6,11,31,.28,slate_,7,.4);g.box(-2,3,45,4,4,1.2,team);g.cyl(-2,3,15,.5,30,steel_,n=8);g.box(-2,3,14.6,9,9,3,gun)
    g.box(11.5,8.5,14.6,13,11,5.4,wht);panes(g,11.5,8.5,15.2,13,11,4.6,2.6,4.8,1.5,2,6);g.box(11.5,8.5,20,13.6,11.6,.7,edge);g.box(11.5,8.5,20.6,11,9,4,wht);panes(g,11.5,8.5,21,11,9,3.6,2.6,4,1.5,1.8,6)
    g.cyl(11.5,8.5,24.8,7,1,slated,n=30);g.cyl(11.5,8.5,25.7,6.3,.2,team,n=30);g.cyl(11.5,8.5,25.85,5.4,.15,slated,n=30)
    for a in(-1.4,1.4):g.box(11.5+a,8.5,25.95,.8,4.4,.15,wht)
    g.box(11.5,8.5,25.95,2.4,.8,.15,wht)
    tank(g,-14.5,9,14.6,3.4,6.5,None);tank(g,-14.5,-6,14.6,3,5,team)
    for i in range(3):box20(g,6.5,-12.2+i*4.1,14.6,[team,slate_,olive][i])
    beam(g,(16.5,-11,14.6),(16.5,-11,23),.9,yel);beam(g,(16.5,-11,22.5),(4,-14,33),.5,yel);beam(g,(5,-13.8,32),(5,-13.8,22),.1,black)
    beam(g,(-18,14,14),(-30,20,31),.5,steel_);ball(g,-30.6,20.4,32.6,1.7,hot,None,10,6,1.35)
def univ(g,team,go):
    slab(g,48,38,6,.8)
    g.box(0,7,1.2,38,14,12,stn);panes(g,0,7,1.4,38,14,11,3.5,5.4,1.8,3.2,4);g.box(0,7,7,38.8,14.8,.6,stnd);pitched(g,0,7,13.2,38,14,6.4,stn)
    for x in(-15.5,15.5):g.box(x,-5,1.2,9.5,13,12,brk);panes(g,x,-5,1.4,9.5,13,11,3.1,5.4,1.7,3.2,4);g.box(x,-5,7,10.2,13.7,.6,stnd);flat(g,x,-5,13.2,9.5,13,team)
    g.box(0,-1.5,1.2,9.5,9,20,stn);panes(g,0,-1.5,9,9.5,9,8,3.4,5,1.7,3,4);g.box(0,-1.5,21,10.4,9.9,1,stnd);g.box(0,-1.5,22,8.6,8.2,6.4,stn);g.cyl(0,-5.7,25.2,2.5,.4,edge,axis='y',n=24);g.cyl(0,-5.9,25.2,2.1,.4,wht,axis='y',n=24);g.box(0,-6.15,25.2,.3,.15,1.6,black);g.box(.6,-6.15,25,1.3,.15,.3,black)
    g.box(0,-1.5,28.3,9.6,9.2,.7,edge);prism(g,29,8.5,slate_,octo(9,8.6,2),.08,0,-1.5);g.cyl(0,-1.5,37,.3,4,goldm,n=8);door(g,0,-6.2,1.2,3.6,5.4,wd)
    for i in range(5):g.box(0,-8.2-i*.9,1.2,7.4,.9,1.6-i*.32,stnd)
    g.box(0,-13.5,1.2,16,4.4,.4,leafs[1]);g.cyl(-7.5,-13.5,1.3,.1,.1,edge,n=6)
    for x,y in((-6,-12.8),(6,-12.8),(-22,-14),(22,-14.5),(-8.2,-3.4),(8.4,-3.6)):tree(g,x,y,1.2,1.0,int(x))
def library(g,team,go):
    for i in range(4):g.box(0,-1+i*.35,i*.8,46-i*2.6,36-i*2.6,.85,stnd if i%2 else stn)
    g.box(0,3.5,3.2,33,20,14,stn);panes(g,0,3.5,3.8,33,20,13,4.2,13,2,8.6,3)
    for i in range(9):x=-14.8+i*3.7;g.cyl(x,-9.6,3.2,1.45,.9,stnd,n=16);g.cyl(x,-9.6,4,1.12,11.6,wht,.94,16);g.box(x,-9.6,15.4,2.6,2.6,.9,stn)
    g.box(0,-7.6,16.2,35,8.6,1.7,stn);g.box(0,-11.95,16.5,28,.35,1,team)
    g.add([(-17.5,-12,17.9),(17.5,-12,17.9),(0,-12,23.6),(-17.5,3,17.9),(17.5,3,17.9),(0,3,23.6)],[(0,1,2),(1,4,5,2),(3,0,2,5),(4,3,5)],stn);g.add([(-18.6,-12.6,17.7),(0,-12.6,24.5),(0,3,24.5),(-18.6,3,17.7)],[(0,1,2,3)],slate_);g.add([(0,-12.6,24.5),(18.6,-12.6,17.7),(18.6,3,17.7),(0,3,24.5)],[(0,1,2,3)],slate_);g.cyl(0,-12.4,19.9,1.6,.4,goldm,axis='y',n=20)
    flat(g,0,7,17.2,33,13,None,1);g.cyl(0,5,18.4,8.2,1.4,stnd,n=30);g.cyl(0,5,19.6,7.2,6.4,wht,n=30)
    for i in range(16):a=i*pi/8;g.cyl(7.6*cos(a),5+7.6*sin(a),19.6,.55,6,stn,n=8);b=a+pi/16;g.box(7.15*cos(b),5+7.15*sin(b),20.6,1.3,1.3,3.8,wind)
    g.cyl(0,5,25.8,8.1,1,stn,n=30);g.dome(0,5,26.7,7.4,goldm,.95,30,9);g.cyl(0,5,33.5,1.4,2.2,wht,n=12);g.dome(0,5,35.6,1.4,goldm,1.1,12,4)
    for x in(-19.5,19.5):tree(g,x,-13,1,.95,int(x))
    for x in(-9,9):g.box(x,-15.4,1.5,1.6,1.6,3,stn);ball(g,x,-15.4,5.3,1,warm,None,10,5)
def market(g,team,go):
    slab(g,50,40,6,.7)
    g.box(-3,8,1.2,34,16,9,conl);panes(g,-3,8,1.4,34,16,8,4.2,8,3,5.6,7);g.box(-3,-.4,8.4,35,.6,1.5,team)
    n=9;P=[];F=[]                                        # barrel roof of glass and steel
    for i in range(n+1):a=i*pi/n;P+=[(-20.6,8-9*cos(a),10.2+7*sin(a)),(14.6,8-9*cos(a),10.2+7*sin(a))]
    for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2))
    g.add(P,F+[tuple(range(0,2*n+2,2)),tuple(range(1,2*n+2,2))[::-1]],glas,True)
    for q_ in range(9):
        x=-20.4+q_*4.35
        for i in range(n):a=i*pi/n;b=(i+1)*pi/n;beam(g,(x,8-9.15*cos(a),10.2+7.15*sin(a)),(x,8-9.15*cos(b),10.2+7.15*sin(b)),.32,edge,5)
    beam(g,(-20.6,8,17.4),(14.6,8,17.4),.5,slate_)
    for i,(x,y) in enumerate(((-17,-8),(-7,-9),(3,-8),(-12,-15.5),(-1,-15.5))):
        for a in(-3.2,3.2):
            for b in(-2.4,2.4):g.box(x+a,y+b,1.2,.45,.45,6,steel_)
        for j in range(5):g.add([(x-4.2+j*1.68,y-3.4,6.6),(x-2.52+j*1.68,y-3.4,6.6),(x-2.52+j*1.68,y+3,8.8),(x-4.2+j*1.68,y+3,8.8)],[(0,1,2,3)],[team,wht][(j+i)%2])
        g.box(x,y,1.2,6.4,3.4,2.6,wd);q=random.Random(i)
        for j in range(12):ball(g,x-2.6+(j%6)*1.05,y-.9+(j//6)*1.5,4.2,.6,[orange_,leafs[1],redf,yel][i%4],None,7,4)
    for i in range(3):box20(g,18.5,-13+i*5,1.2,[team,slate_,olive][i],0)
    box20(g,18.5,-10.6,4.9,team);crates(g,17.5,4,1.2,team,5,2);flag(g,20.5,14,1,22,team,8)
def barracks(g,team,go):
    slab(g,52,42,6,.7);g.box(2,-9,1.2,28,15,.15,tar)
    g.box(0,10,1.2,44,13,11,conl);panes(g,0,10,1.4,44,13,10.4,3.8,5,2.1,2.7,4);g.box(0,3.3,6.4,44.6,.4,.6,cond);pitched(g,0,10,12.2,44,13,5.6,conl);g.box(0,3,11.3,45,.6,1.1,team)
    g.box(-17,-7,1.2,12,18,9,con);panes(g,-17,-7,1.4,12,18,8.4,3.6,4.4,2,2.4,4);flat(g,-17,-7,10.2,12,18,team);vent(g,-18.5,-3,12.2,1.1);vent(g,-15.5,-10.5,12.2,1.1);door(g,0,3.2,1.2,5,6)
    lattice(g,20,-14,1.2,5.5,14,.9,slate_,3,.4);g.box(20,-14,15,8,8,.8,slated);g.box(20,-14,15.8,7.4,7.4,1.6,conl);[g.box(20+a,-14+b,17,.5,.5,3.6,steel_) for a in(-3.2,3.2) for b in(-3.2,3.2)];prism(g,20.6,2.6,slate_,octo(9.4,9.4,1),.35,20,-14);g.cyl(20,-18,17.6,.8,1.2,amber,axis='y',n=12)
    for i in range(5):g.box(-7+i*4.6,-15,1.2,.7,.7,6,wd);
    beam(g,(-7,-15,6.6),(11.4,-15,6.6),.4,wd);beam(g,(-7,-15,3.8),(11.4,-15,3.8),.4,wd)
    for i in range(3):g.box(-4+i*7,-7,1.35,4.4,.8,.2,wht);
    for i in range(9):
        with local(g,-8+i*2.2,-19.4,1.2+(i%2)*0,rz=(i%3-1)*5):g.box(0,0,0,2.1,1.5,1.2,sand,.85);g.box(1,0,1.15,2,1.4,1.1,sand,.85)
    crates(g,11,-3,1.2,team,5,4);flag(g,-6,-1,1,27,team,9)
def plant(g,team,go):
    slab(g,54,44,6,.7);g.box(4,-14,1.2,42,11,.15,tar)
    g.box(-1,6,1.2,44,24,11,con);panes(g,-1,6,1.4,44,24,10,4,9.5,2.4,3,2)
    for i in range(5):                                      # north-light roof
        x=-18.6+i*8.8;g.add([(x-4.4,-6.4,12.2),(x+4.4,-6.4,12.2),(x+4.4,18.4,12.2),(x-4.4,18.4,12.2),(x-4.4,-6.4,17.6),(x-4.4,18.4,17.6)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],slate_)
        g.box(x-4.5,6,13,.35,23,3.8,glas);g.box(x-4.4,6,17.4,1,25.4,.6,edge)
        for j in range(5):g.box(x-4.62,-4+j*5,13,.3,.5,4,edge)
    g.box(-1,-6.5,10.9,45,.7,1.5,team);g.box(21.4,6,10.9,.6,25,1.5,team)
    for i,x in enumerate((-15,-4.5,6)):door(g,x,-6.5,1.2,7.6,7.6,[steel_,black,steel_][i])
    # an armoured car leaving the line
    with local(g,-4.5,-13.5,1.4):
        for a in(-2.6,2.6):
            for b in(-3.4,0,3.4):g.cyl(a-.6,b,1.3,1.35,1.2,black,axis='x',n=14)
        g.box(0,0,1.4,4.6,10,2.6,slate_,.86);g.box(0,.6,4,3.2,4,1.7,team,.75);g.cyl(0,-4.4,4.9,.35,4,gun,axis='y',n=8)
    g.box(15,-15,1.2,9,8,7.5,conl);panes(g,15,-15,1.4,9,8,6.6,2.6,6,1.6,3,8);flat(g,15,-15,8.4,9,8,team,1.1);vent(g,15,-14,10,1)
    for i in range(3):[g.cyl(23,-6+i*4.2,1.2+j*1.15,1.75,1.05,black,n=16) for j in range(4-i%2)]
    for x in(-12,4,16):vent(g,x,16.5,12.6,1.2)
    crates(g,-23,-17,1.2,team,5,6);stack(g,20,15,1,1.7,27,team)
def works(g,team,go,big=True):
    g.box(-3,3,1.2,24,18,12,brk);g.box(-3,3,1.2,24.8,18.8,1.6,cond);panes(g,-3,3,2,24,18,10,4,9,2.4,5.6,8)
    for j in range(3):
        x=-11+j*8;g.add([(x-4,-6.4,13.2),(x+4,-6.4,13.2),(x+4,12.4,13.2),(x-4,12.4,13.2),(x-4,-6.4,18.4),(x-4,12.4,18.4)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],slate_);g.box(x-4.1,3,14,.35,17,3.6,glas);g.box(x-4,3,18.2,1,19.4,.6,edge)
    g.box(-3,-6.6,12,25,.6,1.4,team)
def factory(g,team,go):
    slab(g,56,44,6,.7);works(g,team,go)
    for y in(-1,7):stack(g,12.8,y,1,2.5,37,team,brk)
    g.box(20,8,1.2,11,16,9,con);panes(g,20,8,1.4,11,16,8,3.6,8,2.2,3.6,5);flat(g,20,8,10.2,11,16,team);vent(g,20,4.5,12.3,1.2);vent(g,20,11,12.3,1.2)
    door(g,-3,-6.6,1.2,7,8,black);g.box(-3,-7.4,1.4,5.6,.4,1,hot)
    beam(g,(8,-15,1),(8,-15,17),.8,yel);beam(g,(24,-15,1),(24,-15,17),.8,yel);g.box(16,-15,16.6,19,2,1.8,yel);g.box(14,-15,15.2,2.6,2.6,1.6,slated);beam(g,(14,-15,15),(14,-15,9.5),.12,black)
    g.cyl(9.5,-15,8.4,1.1,9,gun,axis='x',n=14);g.cyl(14,-17,3,1.2,9,steel_,axis='x',n=14);g.cyl(14,-13.4,3,1.2,9,steel_,axis='x',n=14)
    for i in range(3):g.box(-18+i*5,-14.5,1.2,3.8,6,2.2,[slate_,team,olive][i]);[g.cyl(-19+i*5+j*1.3,-14.5,3.4,.45,1.9,copper,.1,10) for j in range(3)]
    tank(g,-20,8,1,3.4,9,team,steel_);beam(g,(-17,8,8),(-14,8,8),.5,steel_)
def dock(g,team,go):
    for y in(-13,13):
        g.box(0,y,.2,62,9,2.6,conl);g.box(0,y,2.8,62.6,9.6,.5,edge);g.box(0,y,3.1,61,8.4,.3,tar)
        for x in range(-27,30,9):
            g.cyl(x,y-4.4,-6,1.15,7,cond,n=12);g.cyl(x,y+4.4,-6,1.15,7,cond,n=12);g.cyl(x+3,y-3.8,3.3,.6,1.1,yel,.8,10);g.cyl(x,y-4.95,1.4,.95,.7,black,axis='y',n=12)
    g.box(-25,0,.2,13,35,2.6,conl);g.box(-25,0,2.8,13.6,35.6,.5,edge);g.box(-25,0,3.3,11,20,9,con);panes(g,-25,0,3.6,11,20,8,3.6,4.2,2,2.4,5);pitched(g,-25,0,12.3,11,20,4.6,con);g.box(-25,-10.4,11.2,11.6,.5,1.2,team);g.box(-19.3,0,11.2,.5,20,1.2,team)
    # ship-to-shore crane
    for a in(-4.5,4.5):
        for b in(-3,3):beam(g,(6+a,13+b,3.4),(6+a*.8,13+b,24),.75,yel)
        beam(g,(6+a,10,13),(6+a,16,13),.5,yel)
    beam(g,(2,10,15),(10,10,15),.5,yel);g.box(6,13,23.6,10,7.4,1.8,yel);g.box(6,1.5,25.4,2.4,37,1.8,yel);g.box(6,1.5,27.2,1,36,.5,edge);g.box(6,19,25,6,6,4.6,team);beam(g,(6,13,34),(6,-15,27),.22,black);beam(g,(6,13,34),(6,20,29),.22,black);lattice(g,6,13,27,4,7,.3,yel,2,.3)
    beam(g,(6,-7,25),(6,-7,14.5),.12,black);box20(g,6,-7,11,team)
    for i in range(4):box20(g,-8+i*10.4,-14.6,3.4,[slate_,team,olive,orange_][i])
    for i in range(3):box20(g,-8+i*10.4,-10.8,3.4,[team,cond,slate_][i])
    box20(g,2.4,-14.6,7.1,wht);box20(g,12.8,-12.8,7.1,team);box20(g,22,14,3.4,slate_);box20(g,22,14,7.1,team);flag(g,-29,-15,3,20,team,8)
def arch(g,x,y,z,w,l,h,m,team,axis='x'):
    'Curved hangar, open end toward +x.'
    n=12;P=[];F=[]
    for i in range(n+1):a=i*pi/n;c=(w/2*cos(a),h*sin(a)**.8 if 0<i<n else 0);P+=[(x-l/2,y+c[0],z+c[1]),(x+l/2,y+c[0],z+c[1])]
    for i in range(n):F.append((2*i,2*i+2,2*i+3,2*i+1))
    g.add(P,F,m,True);g.add([p for p in P[::2]],[tuple(range(n+1))],con);g.add([(p[0]-.35,p[1],p[2]) for p in P[1::2]],[tuple(range(n+1))[::-1]],black)
    for q_ in range(5):
        u=x-l/2+.4+q_*(l-.8)/4
        for i in range(n):
            a=i*pi/n;b=(i+1)*pi/n;s=lambda t:(u,y+(w/2+.2)*cos(t),z+(h+.25)*max(0,sin(t))**.8);beam(g,s(a),s(b),.42 if q_<4 else .7,edge if q_<4 else team,5)
def airbase(g,team,go):
    g.box(6,-7,.05,20,80,.45,cond);g.box(6,-7,.45,18,78,.25,tar)
    for i in range(8):g.box(6,-40+i*9.4,.7,.8,5,.1,wht)
    for s in(-1,1):
        g.box(6+s*7.8,-7,.7,.4,76,.1,wht)
        for i in range(5):g.box(6+s*(1.6+i*1.3),-43.5,.7,.7,4,.1,wht)
    g.box(-14,2,.05,24,54,.6,con)
    for y in(9,-9):arch(g,-20,y,.6,15.5,17,9,slate_,team);g.box(-12.4,y,.6,1.2,12,7,gun) if y>0 else None
    g.cyl(-20,25,.6,4.6,3,cond,n=8);g.cyl(-20,25,3,3,13,conl,2.6,16);[g.box(-20,22.3,5+i*3.6,1.2,.8,1.8,wind) for i in range(3)]
    prism(g,16,1.2,edge,octo(9.6,9.6,2.8),1.12,-20,25);prism(g,17.2,4,glas,octo(9.4,9.4,2.7),1.14,-20,25);prism(g,21.2,1.5,slate_,octo(12,12,3.5),.88,-20,25);prism(g,20.9,.45,team,octo(12.2,12.2,3.6),1,-20,25)
    g.cyl(-20,25,22.6,1,1.4,gun,n=10);g.box(-20,25,24,7,.7,1.9,steel_);g.cyl(-22.6,27.4,22.6,.2,7,steel_,n=6)
    g.box(-24,-23,.6,9,8,5,conl);flat(g,-24,-23,5.6,9,8,team,1);tank(g,-14,-25,.6,2.7,5,team);tank(g,-8,-25,.6,2.7,5,None)
def silo(g,team,go):
    slab(g,52,44,7,1)
    for i,(x,y) in enumerate(((-13,-9),(4,-9),(-13,9.5))):
        prism(g,1.5,1.4,cond,octo(15.5,15.5,4.5),.94,x,y)
        for a in range(12):
            b=a*pi/6
            with local(g,x,y,2.9,rz=math.degrees(b)):g.box(0,-6.7,0,2.2,.9,.25,yel if a%2 else black)
        g.cyl(x,y,2.8,5.4,1.2,slate_,n=30);g.cyl(x,y,3.9,4.4,.25,black,n=30)
        if i<2:
            g.cyl(x,y,3,2.4,12.5,wht,n=22);g.cyl(x,y,15.4,2.4,6.2,[team,wht][i%2] if i==0 else wht,.18,22);g.cyl(x,y,12.6,2.5,1.2,team,n=22);g.cyl(x,y,8,2.48,.5,gun,n=22);g.box(x,y-2.35,9.4,1.2,.3,1.8,yel)
            with local(g,x-5.6,y+1.2,4.2,ry=-62):g.cyl(0,0,-.6,4.7,1.2,slate_,n=28);g.cyl(0,0,.6,3.6,.3,team,n=28)
        else:g.cyl(x,y,4,4.7,1,slate_,n=28);g.box(x,y,5,9,.5,.25,edge);g.cyl(x,y,5,1.6,.35,team,n=18)
    prism(g,1.5,7.5,con,octo(17,15,4),.84,14,10);panes(g,14,10,4.4,14.2,12.6,3,2.8,4,2,1.2,9,amber);prism(g,8.6,.8,team,octo(14.9,13.2,3.5),1,14,10);prism(g,9.4,1.7,slate_,octo(16.4,14.6,3.9),.88,14,10)
    with local(g,14,10,11):
        g.cyl(0,0,0,1.6,3.4,gun,1.1,14)
        with local(g,0,0,5.4,rx=52,rz=20):
            for i in range(6):g.cyl(0,0,-i*.42,5.6-i*i*.2,.45,wht if i else conl,n=28)
            g.cyl(0,0,.3,.3,3.4,gun,n=8);ball(g,0,0,3.8,.65,team,None,8,5)
    fence(g,-24.5,-20.5,24.5,-20.5,1.5);fence(g,24.8,-20.5,24.8,20,1.5);box20(g,17,-13,1.5,slate_,90);g.box(17,-5.4,1.5,4,3,2.6,olive)
def smelter(g,team,go):
    slab(g,46,38,5,.7)
    g.box(-5,5,1.2,26,18,10,con);panes(g,-5,5,1.6,26,18,9,4.4,9,2.8,5,7);pitched(g,-5,5,11.2,26,18,6,con);g.box(-5,-4.6,10.2,27,.6,1.3,team);door(g,-5,-4.2,1.2,7,7.4,black);g.box(-5,-4.9,1.4,6,.4,1.4,hot)
    g.cyl(13,3,1,5.6,8,brkd,4.6,20);g.cyl(13,3,9,4.6,11,brk,3,20);g.cyl(13,3,19.4,3.4,1.2,edge,n=20);g.cyl(13,3,20.2,2.6,.6,hot,n=18);[g.cyl(13,3,z,r,.7,gun,n=20) for z,r in((5,5.3),(12.5,4.4))];g.box(13,-2.4,1.8,3,1,3,hot)
    stack(g,5,13.5,1,1.9,33,team,brk);beam(g,(5,13,14),(13,5,16),.9,steel_)
    for i in range(4):g.box(-17+i*4.4,-13,1.2,3.4,7,1+i%2*1.2,[steel_,copper][i%2]);
    beam(g,(4,-13,1),(4,-13,13),.7,yel);beam(g,(4,-13,12.6),(15,-13,12.6),.55,yel);beam(g,(13,-13,12.4),(13,-13,6.5),.12,black);g.box(13,-13,3.6,4,4,3,gun);crates(g,16,-7.5,1.2,team,4,3)
def refinery(g,team,go):
    slab(g,50,40,6,.7)
    for i,(x,y,r,h) in enumerate(((-15,9,6.6,9),(-15,-7,6.6,9))):tank(g,x,y,1,r,h,team)
    for x,y,r,h in ((1,11,2.8,31),(8.6,11.5,2.3,25),(2,1,2.5,21)):
        g.cyl(x,y,1,r+.7,2,cond,n=18);g.cyl(x,y,2,r,h,steel_,n=22);g.dome(x,y,h+2,r,steel_,.8,22,5)
        for f in(.28,.55,.82):g.cyl(x,y,2+h*f,r+.9,.4,slated,n=22);g.cyl(x,y,2.6+h*f,r+.15,1,team if f>.8 else edge,n=22)
        for j in range(int(h/1.6)):g.box(x+r*.72,y-r*.78,3+j*1.6,1.2,.35,.25,yel)
    for z,y0,y1 in((8,-8,12),(13,-4,12)):
        for a in(0,1.4):beam(g,(5.4+a,y0,z),(5.4+a,y1,z),.5,[steel_,copper][z>9],10);beam(g,(-9,6+a,z),(16,6+a,z),.5,[steel_,copper][z>9],10)
    for y in(-7,-1,5):g.box(6,y,1.2,.8,.8,13,slate_)
    g.box(15,-9.5,1.2,13,11,8,conl);panes(g,15,-9.5,1.4,13,11,7,3.2,6.6,2,3.2,7);flat(g,15,-9.5,9.2,13,11,team);vent(g,13,-8,11.2,1.1);vent(g,17.4,-11,11.2,1.1)
    ball(g,15.5,3.4,6.8,4.4,wht,None,20,12,1,.0);[beam(g,(15.5+3.4*cos(a),3.4+3.4*sin(a),1),(15.5+3.4*cos(a),3.4+3.4*sin(a),6.4),.4,steel_) for a in np.arange(0,6.28,1.047)];g.cyl(15.5,3.4,6.3,4.5,.8,team,n=24)
    lattice(g,18,8,1,2.6,32,.5,steel_,8,.22) if 0 else None;g.cyl(18,8+3,1,.7,33,steel_,.5,10);ball(g,18,11,35.4,1.8,hot,None,10,6,1.4)
def tower(g,team,go):
    im=mat('5f6b73',.45,.45,.08);imd=mat('46525b',.5,.4,.08);n=18;U=lambda f:17*(1-f)**1.8+1.15
    prism(g,0,1,cond,octo(46,46,10));prism(g,1,.5,con,octo(44,44,9.6),.99)
    for sx in(-1,1):
        for sy in(-1,1):g.box(sx*17,sy*17,1.2,8,8,2.6,conl,.8)
    for i in range(n):
        a,b=U(i/n),U((i+1)/n);z,z2=3+i*4.35,3+(i+1)*4.35;C_=lambda u,k:((-1,1,1,-1)[k%4]*u,(-1,-1,1,1)[k%4]*u)
        for k_ in range(4):
            beam(g,(*C_(a,k_),z),(*C_(b,k_),z2),max(.42,1.5-i*.085),im)
            if i<3:
                for d in(.72,):beam(g,(*C_(a*d,k_),z),(*C_(b*d,k_),z2),.55,im);
            beam(g,(*C_(a,k_),z),(*C_(b,k_+1),z2),max(.2,.55-i*.02),imd,5);beam(g,(*C_(a,k_+1),z),(*C_(b,k_),z2),max(.2,.55-i*.02),imd,5);beam(g,(*C_(b,k_),z2),(*C_(b,k_+1),z2),max(.22,.6-i*.02),im,5)
        if i in(3,8,15):g.box(0,0,z2,2*b+5,2*b+5,1.5,im);g.box(0,0,z2+1.5,2*b+4,2*b+4,.9,team);g.box(0,0,z2+2.3,2*b+3,2*b+3,1.6,glas) if i==3 else None
    for r_ in range(4):
        with local(g,0,0,1.5,rz=r_*90):
            for i in range(8):a=i*pi/8;b=(i+1)*pi/8;beam(g,(-11.5*cos(a),-15.2,1+10.5*sin(a)),(-11.5*cos(b),-15.2,1+10.5*sin(b)),.6,im)
    g.cyl(0,0,80,.5,9,im,.16,8)
def collider(g,team,go):
    for i in range(48):
        a=i*2*pi/48;go(24*cos(a),13.8*sin(a),-math.degrees(a)*0);p=(0,0)
        g.cyl(0,0,0,3.1,1.4,cond,n=14);ball(g,0,0,4.2,3.0,[steel_,slate_,steel_,team][i%4],None,14,8,1.0,0)
        if i%6==0:g.box(0,0,1,7,7,7.4,slate_,.9);g.box(0,0,8.2,6,6,.7,edge);g.box(0,0,8.9,3,3,.8,team)
    go(0,-1,-32);prism(g,0,1,cond,octo(29,22,5));g.box(0,0,1,21,15,9.5,conl);panes(g,0,0,1.4,21,15,8.6,3.2,4.4,2,2.5,6,cyan if 0 else None);flat(g,0,0,10.6,21,15,team);g.cyl(0,0,12.6,6.8,1.2,edge,n=30);g.dome(0,0,13.6,6.3,mat('8feaff',.18,vary=0,glow=.8),.85,30,9)
    for i in range(10):
        a=i*pi/5
        for j in range(5):b=j*pi/10;c_=(j+1)*pi/10;beam(g,(6.45*cos(b)*cos(a),6.45*cos(b)*sin(a),13.6+5.5*sin(b)),(6.45*cos(c_)*cos(a),6.45*cos(c_)*sin(a),13.6+5.5*sin(c_)),.22,slate_,5)
    door(g,0,-7.7,1,3.6,5)
def liberty(g,team,go):
    v=mat('74a893',.6,.2,.12);vd=mat('4f8573',.65,.2,.12)
    star=[((21 if i%2==0 else 16)*cos(i*pi/8+pi/8),(21 if i%2==0 else 16)*sin(i*pi/8+pi/8)) for i in range(16)];prism(g,0,4.5,stnd,star,.95);prism(g,4.5,.8,stn,star,.93)
    g.box(0,0,5,23,23,5,stn,.93);g.box(0,0,10,18,18,1,stnd);g.box(0,0,11,14.5,14.5,13,stn,.88);panes(g,0,0,14,13.4,13.4,5,4,5,2,3.6,2);g.box(0,0,23.6,15,15,1.3,stnd);g.box(0,-7.7,19.5,8,.4,2.2,team);g.box(7.7,0,19.5,.4,8,2.2,team)
    n=22
    def robe(z,rx,ry,fold,ph=0):return [(rx*(1+fold*cos(i*2*pi/n*5+ph))*cos(i*2*pi/n),ry*(1+fold*cos(i*2*pi/n*5+ph))*sin(i*2*pi/n),z) for i in range(n)]
    R=[robe(24.9,5.2,4.9,.13),robe(30,4.7,4.3,.14,.3),robe(36,4.3,3.8,.13,.7),robe(41,3.9,3.3,.1,1.1),robe(45,4.2,3.1,.06,1.5),robe(48,4.3,2.7,.03),robe(49.6,3,2,.0),robe(50.4,1.3,1.2,0)]
    g.add([p for r_ in R for p in r_],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(R)-1) for i in range(n)],v,True)
    ball(g,0,0,53,2.1,v,None,14,9,1.2,0);g.cyl(0,.2,54.2,2.3,1,vd,n=16)
    for i in range(7):a=pi*(i+.5)/7;beam(g,(2*cos(a),-.3,54.8+1.2*sin(a)),(4.8*cos(a),-.6,55.2+4.6*sin(a)),.3,v,5)
    beam(g,(3.4,-.4,47.6),(5.6,-.8,53.5),1.25,v,10);beam(g,(5.6,-.8,53),(5.5,-.8,61.5),.95,v,10);g.cyl(5.5,-.8,61.4,.6,2.6,vd,1.4,12);g.cyl(5.5,-.8,64,1.7,.5,goldm,n=14);ball(g,5.5,-.8,66,1.5,goldm,None,10,6,1.5)
    beam(g,(-3.5,-.6,47.4),(-5.1,-2.4,41.6),1.2,v,10);beam(g,(-5.1,-2.4,41.6),(-3,-4,41.9),1,v,10)
    with local(g,-4.3,-4,41,ry=12):g.box(0,0,0,3.6,1,6,vd)
    for x,y in((-16,-16),(16,-16),(17,9)):tree(g,x,y,.2,1,int(x))
def space(g,team,go):
    prism(g,0,1.4,cond,octo(46,46,10));prism(g,1.4,1,con,octo(38,38,9),.98);g.box(-2,-1,2.4,17,15,3,slated,.94);g.box(-2,-1,5.2,18,16,.6,edge)
    with local(g,-2,-1,5.6):
        g.cyl(0,0,0,4.1,42,wht,n=30);g.cyl(0,0,42,4.1,3,wht,4.7,30);g.cyl(0,0,45,4.7,5,wht,n=30);P=[];m_=30
        g.cyl(0,0,50,4.7,4.5,wht,3.7,30);g.cyl(0,0,54.5,3.7,3.4,wht,1.9,30);g.dome(0,0,57.9,1.9,team,1.1,24,6)
        for z in(1,17,30,41.4):g.cyl(0,0,z,4.2,.9,slated,n=30)
        g.cyl(0,0,31,4.18,7,team,n=30);g.cyl(0,0,20,4.17,1.1,gun,n=30)
        for a in(-1,1):
            g.cyl(a*6.5,0,-.4,2.35,28,wht,n=22);g.cyl(a*6.5,0,27.6,2.35,6,team,.25,22);g.cyl(a*6.5,0,3,2.42,1,slated,n=22);g.cyl(a*6.5,0,20,2.42,1,slated,n=22);g.cyl(a*6.5,0,-2.6,1.5,2.4,gun,2,16)
            g.box(a*3.9,0,8,2.6,1,1,steel_);g.box(a*3.9,0,24,2.6,1,1,steel_)
        for s in(-1,1):g.box(0,s*4.6,0,.6,3,7,slated,1,.3)
    lattice(g,14,5,2.4,7,56,1,slate_,11,.42)
    for i in range(6):g.box(14,5,9+i*9.4,8.4,8.4,.7,edge)
    for z in(28,46):g.box(7,2.4,z,9,2,1.8,team)
    g.box(14,5,58.4,4.6,4.6,1,team);g.cyl(14,5,59,.35,9,steel_,.15,8);ball(g,14,5,68.4,.7,amber,None,8,5)
    g.box(-16,13,2.2,11,12,8,conl);panes(g,-16,13,2.6,11,12,7,3.4,6.4,2,3.4,6);flat(g,-16,13,10.2,11,12,team);tank(g,14.5,-13,2.2,4,8,team);ball(g,3.5,-15.5,5.4,3,wht,None,18,10,1,0);g.cyl(3.5,-15.5,2,1.6,2,steel_,n=12)
def site(g,team,go):
    prism(g,0,.5,soil,octo(44,36,6));g.box(0,0,.5,32,24,1.6,con);q=random.Random(4)
    for x in(-14,-5,5,14):
        for y in(-10,10):g.box(x,y,2,1.6,1.6,11,conl);[beam(g,(x+a,y+b,12.8),(x+a,y+b,15.6),.13,copper,4) for a in(-.5,.5) for b in(-.5,.5)]
    g.box(-4.5,0,9.4,22,22,1,con);g.box(-9.5,0,2,10,21,3.6,brk,1)
    for x in range(-16,17,4):beam(g,(x,-12.6,1),(x,-12.6,15),.2,steel_,5)
    for z in(5.4,10.2,14.6):beam(g,(-16,-12.6,z),(16,-12.6,z),.2,steel_,5);g.box(0,-11.9,z-.4,32,1.6,.25,wdl)
    lattice(g,17,10,.5,3.6,31,1,yel,8,.28);lattice_top=(17,10,31.5);g.box(17,10,31.2,4,4,2.6,slate_)
    for s in(-1,1):beam(g,(17,10+s*.8,34),(-13,10+s*.8,34),.3,yel)
    beam(g,(17,10,36.6),(-12,10,36.2),.25,yel);[beam(g,(17-i*3,10-.8,34),(15.5-i*3,10,36.4),.16,yel,4) for i in range(9)];beam(g,(17,10,34),(26,10,34),.6,yel);g.box(25,10,30.6,3.4,3.4,3.4,cond);beam(g,(17,10,41),(-8,10,36.4),.12,black);beam(g,(17,10,41),(25,10,34.4),.12,black);beam(g,(17,10,34),(17,10,41),.4,yel);beam(g,(-6,10,34),(-6,10,20),.1,black);g.box(-6,10,18.6,6,1.4,1.4,steel_)
    for i in range(3):g.box(9,-4+i*4,2,8,3,.9+i*.6,wdl);
    crates(g,-18,-14.5,.5,team,4,8)
    for i in range(5):g.box(-10+i*5.4,-17.2,.5,4.4,.7,2.2,[orange_,wht][i%2])
orange_=mat('e07b35',.7,vary=.1);redf=mat('cf4436',.7,vary=.1)
MODEL=dict(farm=farm,camp=camp,mine=mine,well=well,rig=rig,univ=univ,library=library,market=market,barracks=barracks,plant=plant,factory=factory,dock=dock,airbase=airbase,silo=silo,fort=lambda g,t,go:fort(g,t),data=lambda g,t,go:data(g,t),smelter=smelter,refinery=refinery,tower=tower,collider=collider,liberty=liberty,space=space,site=site)
BUILD=['farm','camp','mine','well','rig','univ','library','market','barracks','plant','factory','dock','airbase','silo','fort','data','','smelter','refinery','tower','collider','liberty','space','site']
SIZE=dict(barracks=.93,plant=.92,factory=.92,silo=.93,market=.94,univ=.95,refinery=.95,space=.97)
if job=='build':
    catcher();g=Mesh();cw=112
    for i,k in enumerate(BUILD):
        if not k or ONLY and k not in ONLY:continue
        for t,c in enumerate(('1189ff','ff4829')):
            px,py=(i%12)*cw+cw/2,(i//12*2+t)*cw+74
            def go(dx,dy,yw=0,s=1,z=0):at(g,px+dx,py+dy,yw,s*SIZE.get(k,1),z)
            go(0,0,-32);random.seed(i);MODEL[k](g,solid(c,.5),go)
    g.make('b',.13);camera(6*cw,2*cw,12*cw,4*cw,K,'build.png',True)

# ---------------------------------------------------------------- cities: three ages, two street plans. The avenue painted by the game runs through the middle.
def townhouse(g,w,d,h,q,team):
    wall=q.choice([brk,brkd,stn,stnd,wht]);g.box(0,0,0,w+1.2,d+1.2,1,cond);g.box(0,0,1,w,d,h,wall);panes(g,0,0,1.4,w,d,h-.6,3.4,4.4,1.6,2.6,4,None,q.random());g.box(0,0,h*.52+1,w+.5,d+.5,.4,stnd)
    pitched(g,0,0,h+1,w,d,d*.48,wall);g.box(w*.28,d*.16,h+d*.18,1.9,1.9,d*.42,brkd);g.box(w*.28,d*.16,h+d*.6,2.3,2.3,.5,edge);g.box(0,-d/2-.5,1,2.2,.8,3.6,wd);g.box(0,-d/2-1,4.9,3.8,2,.5,slate_)
    if q.random()<.45:g.box(-w*.2,-d*.3,h+1.6,2.6,3,3,wall);g.box(-w*.2,-d*.3,h+4.4,3.2,3.6,.6,slated);g.box(-w*.2,-d*.3-1.6,h+2.2,1.5,.3,1.8,warm)
def midrise(g,w,d,h,q,team):
    wall=q.choice([brk,stn,conl,con,stnd]);g.box(0,0,0,w+2,d+2,1.2,cond);g.box(0,0,1,w,d,4.6,slate_);[g.box(-w/2+2.2+i*3.6,-d/2-.2,1.6,2.8,.5,3.2,warm) for i in range(int(w/3.7))];[g.box(w/2+.2,-d/2+2.2+i*3.6,1.6,.5,2.8,3.2,warm) for i in range(int(d/3.7))];g.box(0,-d/2-1.1,5.2,w,2,.45,q.choice([team,slate_,edge]))
    g.box(0,0,5.6,w,d,h-5,wall);panes(g,0,0,5.9,w,d,h-5.6,3.1,4.1,1.8,2.6,4,None,q.random())
    for z in np.arange(9.6,h,8.2):g.box(0,0,z,w+.8,d+.8,.5,edge)
    flat(g,0,0,h+.6,w,d,None,1.2);g.box(w*.2,d*.14,h+2.4,w*.34,d*.34,3.2,wall);g.box(w*.2,d*.14,h+5.5,w*.38,d*.38,.5,slated);vent(g,-w*.24,-d*.2,h+2.5,1);vent(g,-w*.24,d*.16,h+2.5,.8)
    if q.random()<.5:g.box(0,-d*.05,h+2.5,w*.3,d*.5,.35,leafs[1])
def skyscraper(g,w,d,h,q,team):
    kind=q.randrange(4);skin=glas if kind%2 else glasd;g.box(0,0,0,w+4,d+4,1.2,cond);g.box(0,0,1.2,w+2,d+2,4.4,slate_);[g.box(-w/2+1.5+i*3.4,-d/2-1.1,1.8,2.6,.5,3,warm) for i in range(int(w/3.4)+1)];[g.box(w/2+1.1,-d/2+1.5+i*3.4,1.8,.5,2.6,3,warm) for i in range(int(d/3.4)+1)]
    tiers=[(1,1)] if kind==0 else [(1,.62),(.78,.38)] if kind==1 else [(1,.5),(.84,.3),(.62,.2)] if kind==2 else [(1,1)];z=5.6
    for n_,(f,p) in enumerate(tiers):
        W,D_,H_=w*f,d*f,h*p
        if kind==3:prism(g,z,H_,skin,octo(W,D_,W*.26),.86)
        else:g.box(0,0,z,W,D_,H_,skin)
        for j in range(int(H_/2.7)):
            v=z+1+j*2.7;t_=1-(.14*(v-z)/H_ if kind==3 else 0)
            if kind==3:prism(g,v,.55,edge,octo((W+.6)*t_,(D_+.6)*t_,W*.26*t_),1)
            else:g.box(0,0,v,W+.45,D_+.45,.5,edge)
            for i in range(int(W/2.6)):
                if q.random()<.3 and kind!=3:g.box(-W/2+1.5+i*2.6,-D_/2-.1,v+.55,1.9,.3,2.05,q.choice([warm,warm,cyan]))
            for i in range(int(D_/2.6)):
                if q.random()<.3 and kind!=3:g.box(W/2+.1,-D_/2+1.5+i*2.6,v+.55,.3,1.9,2.05,q.choice([warm,warm,cyan]))
        if kind!=3:
            for i in range(int(W/5.2)+1):
                x=-W/2+i*W/int(W/5.2);g.box(x,-D_/2-.25,z,.5,.5,H_,slated);g.box(W/2+.25,-D_/2+i*D_/int(W/5.2),z,.5,.5,H_,slated)
        z+=H_;f2=f*.86 if kind==3 else f;g.box(0,0,z,w*f2+1,d*f2+1,.9,edge);g.box(0,0,z+.8,w*f2,d*f2,.7,slate_);z+=1.3
    g.box(0,0,z,w*.3,d*.3,2.6,slated)
    if kind in(1,2):g.box(0,0,z+2.4,w*.34,d*.34,.6,team);g.cyl(0,0,z+2.8,.5,10,steel_,.12,8);ball(g,0,0,z+12.6,.55,amber,None,8,4)
    else:g.cyl(-w*.2,d*.15,z+.2,2.4,.5,slate_,n=20);g.box(w*.2,-d*.1,z+.1,2.4,3.6,1.4,slated)
def civic(g,team,era):
    for i in range(3):g.box(0,-1+i*.4,i*.9,42-i*3,35-i*3,.95,stnd if i%2 else stn)
    w=stn if era<2 else wht;g.box(0,2.5,2.7,30,20,15,w);panes(g,0,2.5,3.4,30,20,13.6,4,6.6,1.9,4.2,4);g.box(0,2.5,10,30.8,20.8,.6,stnd)
    for i in range(7):x=-12+i*4;g.cyl(x,-10.4,2.7,1.35,.9,stnd,n=14);g.cyl(x,-10.4,3.5,1.05,12,wht,.9,16);g.box(x,-10.4,15.3,2.4,2.4,.8,stn)
    g.box(0,-9,16,31,8,1.8,stn);g.box(0,-13.05,16.3,24,.3,1.1,team);pitched(g,0,2.5,17.8,31,21,5.4,w);g.add([(-15.6,-13,17.8),(15.6,-13,17.8),(0,-13,22.8),(-15.6,-8,17.8),(15.6,-8,17.8),(0,-8,22.8)],[(0,1,2)],stn);g.add([(-16.4,-13.6,17.6),(0,-13.6,23.5),(0,-8,23.5),(-16.4,-8,17.6)],[(0,1,2,3)],slate_);g.add([(0,-13.6,23.5),(16.4,-13.6,17.6),(16.4,-8,17.6),(0,-8,23.5)],[(0,1,2,3)],slate_);g.cyl(0,-13.4,19.6,1.4,.4,goldm,axis='y',n=18)
    g.cyl(0,2,19,7.9,2,stnd,n=30);g.cyl(0,2,21,7,7.6,w,n=30)
    for i in range(14):a=i*pi/7;g.cyl(7.4*cos(a),2+7.4*sin(a),21,.5,7.2,wht,n=8);b=a+pi/14;g.box(6.95*cos(b),2+6.95*sin(b),22.2,1.4,1.4,4.6,warm if i%3 else wind)
    g.cyl(0,2,28.5,7.9,1.1,stn,n=30);g.dome(0,2,29.5,7.3,glas if era==2 else slate_,1.05,30,9)
    for i in range(12):
        a=i*pi/6
        for j in range(6):b=j*pi/12;c_=(j+1)*pi/12;beam(g,(7.45*cos(b)*cos(a),2+7.45*cos(b)*sin(a),29.5+7.8*sin(b)),(7.45*cos(c_)*cos(a),2+7.45*cos(c_)*sin(a),29.5+7.8*sin(c_)),.2,edge if era<2 else team,5)
    g.cyl(0,2,36.8,1.5,2.6,wht,n=12);g.dome(0,2,39.3,1.5,goldm,1.1,12,4);flag(g,0,2,40.4,13,team,9)
    for x in(-15.6,15.6):
        h=22 if era else 16.5;g.box(x,-5.5,2.7,8.4,10.4,h,w);panes(g,x,-5.5,3.6,8.4,10.4,h-1.4,3,5,1.6,3.2,4);g.box(x,-5.5,h+2.4,9.4,11.4,.9,stnd);prism(g,h+3.2,7,slate_,octo(9.2,11,1.6),.06,x,-5.5);g.cyl(x,-5.5,h+9.6,.25,2.6,goldm,n=6);g.box(x,-10.9,h-6,2.6,.3,6.4,team)
def cityplan(g,era,v,ox,oy,team):
    spots=[(-43,-20),(-25,-24),(24,-25),(44,-19),(-46,0),(-27,-3),(56,6),(-44,19),(-26,17),(24,26),(44,25),(-34,34),(-54,-11),(-55,12),(30,-12),(-37,-34),(33,-36),(35,38),(-19,30)]
    if v:spots=[q for q in spots if q[0]<40]
    q=random.Random(era*31+v*7+3)
    for i,(x,y) in enumerate(spots):
        r_=((i*7+v*3)%5);at(g,ox+x+(r_-2)*.8,oy+y,-32 if (i+v)%3 else 58,.8)
        near=(x*x/3200+y*y/1500)<.75
        if era==0:townhouse(g,14+r_*1.1,11.5+r_%3,8+r_%2*3.4,q,team)
        elif era==1:midrise(g,15.5+r_%3*1.6,14.5+r_%2*1.5,(23 if near else 17)+r_*2.6,q,team) if i%5!=3 else townhouse(g,15,12.5,11,q,team)
        else:skyscraper(g,14.5+r_%3*1.7,14.5+r_%2*1.6,(38 if near else 27)+(i*13+v*9)%5*4.6,q,team) if i%5 not in(1,3) else midrise(g,16.5,15.5,25+r_*2.4,q,team)
if job=='cities':
    # Columns: ages 0-2 for plan 0, then plan 1. Rows: blue, red. The town centre sits at 95,84 of each cell.
    catcher();cw,ch=170,130;g=Mesh()
    for t,c in enumerate(('1189ff','ff4829')):
        for v in(0,1):
            for era in range(3):
                ox,oy=(v*3+era)*cw+95,t*ch+84;cityplan(g,era,v,ox,oy,solid(c,.5));at(g,ox+33,oy+5,-32,.8);civic(g,solid(c,.5),era)
    g.make('c',.13);camera(3*cw,ch,6*cw,2*ch,K,'cities.png',True)
