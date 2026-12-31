# Power, industry and conveyor art for The Singularity: Earth, built from the parts in ../../little-front-v7/art/render_slate.py.
#   pip install bpy numpy pillow
#   python render_works.py works|works2|belts|town|walls OUTDIR SCALE SAMPLES
#   python pack_works.py OUTDIR
#   python render_works.py build OUTDIR 3 64 farm,camp,mine,well,rig,refinery
#   python pack_works.py OUTDIR resources
import sys
from pathlib import Path
ARGV=sys.argv[:];what,dest,scale,spp=sys.argv[1:5];old=Path(__file__).resolve().parents[2]/'little-front-v7'/'art'
__file__=str(old/'render_slate.py');sys.argv=['x','none',dest,scale,spp]
exec((old/'render_slate.py').read_text())
coalm=mat('23272b',.7,vary=.5,scale=1.6);rubber=mat('45474a',.95,vary=.12,scale=1.2);frame=mat('77858c',.6,.3,.1);circ=mat('57d79a',.35,vary=0,glow=1.3)
# Keep fittings in building coordinates so both teams share the same wear.
def apron(g,x,y,width,depth):
    q=random.Random(75)
    for i in range(36):
        u=x+q.uniform(-.44,.44)*width
        v=y+q.uniform(-.42,.42)*depth
        g.box(u,v,1.355,q.uniform(.35,1.7),.16,.025,cond if i%4 else gun)
    for u in range(-int(width/2)+2,int(width/2)-1,4):
        g.box(x+u,y-depth*.44,1.36,2,.28,.04,con)

def fan(g,x,y,z):
    g.cyl(x,y,z,2.32,.24,frame,n=24)
    g.cyl(x,y,z+.22,2,.16,black,n=24)
    for a in range(0,360,60):
        with local(g,x,y,z+.38,rz=a):
            g.box(1.14,.14,0,1.32,.52,.14,steel_)
    g.cyl(x,y,z+.38,.52,.28,edge,n=12)

def ladder(g,x,y,z,h):
    for u in (-.74,.74):
        g.cyl(x+u,y,z,.13,h,steel_,n=8)
    for i in range(int(h/1.3)):
        g.box(x,y,z+.5+i*1.3,1.55,.24,.19,edge)

def gantry(g,x,y,z,w):
    g.box(x,y,z,w,1.9,.38,slated)
    for u in (-.47,0,.47):
        g.box(x+w*u,y-.86,z,.23,.23,2.1,steel_)
    g.box(x,y-.86,z+2,w,.22,.24,edge)

yelw=mat('e0ab1e',.55,vary=.12);white=mat('e9ebe8',.6,vary=.06);pipe=mat('9fb0b6',.4,.5,.05);warn=mat('d8692a',.6,vary=.1);louv=mat('54636c',.7,.15,.08)
def genset(g,x,y,z,team,rz=0,k=1):
    'A containerised generator: louvres, a fuel base and an exhaust stub.'
    with local(g,x,y,z,rz=rz,k=k):
        g.box(0,0,0,7.6,3.4,.8,cond);g.box(0,0,.8,7.2,3.2,3.3,white);g.box(0,0,3.2,7.3,3.3,.5,team)
        for i in range(4):g.box(-2.6+i*1.1,-1.65,1.2,.8,.12,1.7,louv)
        g.box(3.65,0,1.1,.12,2.4,2.2,black);g.cyl(2.2,.4,4.1,.42,2.6,gun,n=10);g.cyl(2.2,.4,6.6,.5,.3,black,n=10);g.box(-1.4,0,4.1,3,2.2,.35,slated)
def cooler(g,x,y,z,n=3,w=5.4):
    'A dry cooler: a slim box on legs with a row of fans.'
    L=n*4.1;g.box(x,y,z+.7,w,L,1.7,louv);g.box(x,y,z+2.4,w+.3,L+.3,.25,edge)
    for a in(-1,1):
        for b in range(n+1):g.box(x+a*w*.42,y-L/2+.3+b*(L-.6)/n,z,.35,.35,.8,gun)
    for i in range(n):
        b=y-L/2+2.05+i*4.1;g.cyl(x,b,z+2.6,1.85,.45,steel_,n=22);g.cyl(x,b,z+3.0,1.6,.1,black,n=22);g.cyl(x,b,z+3.05,.45,.2,edge,n=10)
        for q in range(3):
            with local(g,x,b,z+3.06,rz=q*60+15):g.box(0,0,0,3.0,.3,.1,steel_)
def trafo(g,x,y,z,k=1):
    with local(g,x,y,z,k=k):
        g.box(0,0,0,3.6,3.2,.5,cond);g.box(0,0,.5,2.8,2.4,2.8,slated);[g.box(s*1.75,0,.8,.45,2.2,2.2,louv) for s in(-1,1)]
        for a in(-.8,0,.8):g.cyl(a,0,3.3,.26,1.6,brkd,.14,8)
def heap(g,x,y,z,r,h,m,seed=1,n=60):
    q=random.Random(seed);prism(g,z,h*.72,m,[(r*cos(i*pi/6),r*.82*sin(i*pi/6)) for i in range(12)],.22,x,y)
    for i in range(n):
        a=q.random()*6.28;f=q.random()**.6;ball(g,x+r*f*cos(a),y+r*.82*f*sin(a),z+h*.74*(1-f)+.3,.75+q.random()*.75,m,q,6,4,.8,.35)
def chute(g,a,b,w=2.6):
    'A covered, inclined conveyor on trestles.'
    a=Vector(a);b=Vector(b);n=4
    for i in range(1,n):
        p=a.lerp(b,i/n)
        for s in(-1,1):beam(g,(p.x+s*1.3,p.y,1),(p.x+s*.7,p.y,p.z),.32,steel_)
    v=b-a;base=g.M;g.M=base@Matrix.Translation(a)@v.to_track_quat('Z','Y').to_matrix().to_4x4();g.box(0,0,0,w,w,v.length,conl);g.box(0,w*.5,0,w+.7,.5,v.length,slate_);g.M=base
def power(g,team,go):
    slab(g,56,46,6,.7);g.box(4,-16,1.2,44,10,.15,tar)
    g.box(-9,5,1.2,30,20,12,brk);g.box(-9,5,1.2,30.8,20.8,1.7,stnd);panes(g,-9,5,2.4,30,20,9.6,4.3,9.4,2.5,6.4,7);pitched(g,-9,5,13.2,30,20,5.4,brk);g.box(-9,-5.4,12.1,31,.7,1.4,team)
    g.box(-17,11,1.2,13,11,23,con);panes(g,-17,11,14,13,11,9,3.4,5,1.9,2.8,6);flat(g,-17,11,24.2,13,11,team);vent(g,-19,11,26.2,1.2);vent(g,-14.6,11,26.2,1.2)
    for x in(-6,4):stack(g,x,14,1,2.7,46,team,conl)
    # cooling tower
    P=[];F=[];n=30;k=11;H=25
    for j in range(k+1):
        z=j/k;r=9.4*math.sqrt(1+1.35*(z-.74)**2)*.8
        for i in range(n):P.append((17+r*cos(i*2*pi/n),7+r*sin(i*2*pi/n),1.2+z*H))
    for j in range(k):
        for i in range(n):F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    g.add(P,F,conl,True);g.cyl(17,7,H-.2,7.5,.3,black,n=30)
    for z,r in((H+.6,7.8),(H*.66,7.65)):g.cyl(17,7,z,r,.7 if z>H else 1.5,edge if z>H else team,n=30)
    # turbine doors, transformers and the switchyard
    door(g,-15,-5.2,1.2,6,7,black);door(g,-5,-5.2,1.2,6,7)
    for i in range(3):
        x=5.5+i*6.4;g.box(x,-13.5,1.2,4,5,4.6,slated);g.box(x,-13.5,5.8,4.5,5.5,.5,edge)
        for a in(-1.2,0,1.2):g.cyl(x+a,-13.5,6.2,.32,2.6,copper,.2,8)
        for a in(-1.9,1.9):g.box(x+a,-13.5,1.8,.5,4.4,3.2,gun)
    beam(g,(3,-13.5,1),(3,-13.5,12.5),.4,steel_);beam(g,(22,-13.5,1),(22,-13.5,12.5),.4,steel_);beam(g,(3,-13.5,12.2),(22,-13.5,12.2),.34,steel_)
    heap(g,-20,-14,1.2,6.4,5.4,coalm,3);chute(g,(-20,-11,4),(-20,6,20));flag(g,-1,-6.6,1,1,team,1) if 0 else None
    apron(g,4,-16,44,10)
    # Intake slots, rim and soot-stained stack mouths.
    for i in range(24):
        with local(g,17,7,1.3,rz=i*15):
            g.box(9.34,0,0,.55,1.65,2.3,gun,.8)
    g.cyl(17,7,26.15,7.9,.32,conl,n=40)
    g.cyl(17,7,26.43,7.05,.12,black,n=40)
    for x in (-6,4):
        g.cyl(x,14,46.9,2.1,.7,gun,n=24)
        g.cyl(x,14,47.58,1.55,.13,black,n=24)
        for z in (10,19,33,41):
            g.cyl(x,14,z,2.96-.016*z,.35,frame,n=24)
    gantry(g,-10,-6.4,9.5,19)
    for x in (5.5,11.9,18.3):
        for k in range(5):
            g.box(x,-16.08,2+k*.65,3.8,.4,.24,frame)
        beam(g,(x,-13.5,8.7),(x,-13.5,12.2),.11,gun)
    # Precipitators and ducts between boiler house and stacks, aviation bands, a pipe rack
    for x in(-6,4):g.cyl(x,14,43,2.36,1.4,white,n=24);g.cyl(x,14,40.4,2.42,1.4,warn,n=24);g.cyl(x,14,37.8,2.46,1.4,white,n=24)
    g.box(-1,18.2,1.2,12,4.4,12,louv);[g.box(-6+i*2.5,20.5,2,.3,.4,11,edge) for i in range(5)]
    for y in(-9.3,-8.3):g.cyl(-22,y,5.8,.42,24,pipe if y<-9 else warn,axis='x',n=10)
    for x in(-21,-13,-5,1):g.box(x,-8.8,1.2,.35,1.8,4.6,gun)
    for i in range(7):
        with local(g,17,7,1.2,rz=200+i*22):g.box(8.9,0,0,.28,.28,25,edge)
def coal(g,team,go):
    slab(g,48,38,5,.6)
    g.box(-9,8,1,20,13,10,wd);g.box(-9,8,1,20.8,13.8,1.8,cond);panes(g,-9,8,2.6,20,13,7,4,6.4,2,3.2,6);pitched(g,-9,8,11,20,13,5,wd);g.box(-9,1.2,10,21,.6,1.2,team)
    # headframe with raking legs and two winding wheels
    for s in(-2.7,2.7):
        beam(g,(8+s,9,1),(8+s*.6,5,33),.75,slate_);beam(g,(8+s,-8,1),(8+s*.6,4,33),.75,slate_)
        for z in(9,17,25):f=z/33;beam(g,(8+s*(1-.4*f),9-4*f,z),(8+s*(1-.4*f),-8+12*f,z),.35,edge)
    for z in(9,17,25,32):f=z/33;beam(g,(8-2.7*(1-.4*f),-8+12*f,z),(8+2.7*(1-.4*f),-8+12*f,z),.38,edge)
    g.box(8,4.5,32.4,6.2,5.4,.8,slated)
    for x in(6.7,9.3):
        g.cyl(x-.35,4.5,36.4,3.7,.7,team,axis='x',n=26);g.cyl(x-.42,4.5,36.4,2.8,.85,black,axis='x',n=26);g.cyl(x-.6,4.5,36.4,.8,1.3,steel_,axis='x',n=10)
    beam(g,(8,4.5,40),(-6,9,15),.13,black);g.box(8,2,1,7,7,4.4,cond);g.box(8,-1.7,1.4,4.4,.5,3.6,black)
    heap(g,-14,-10,1,7.6,7,coalm,5,90);heap(g,-3,-13,1,4.6,4,coalm,8,40);chute(g,(9,-6,5),(-9,-10,11.5),2.4)
    for y in(-15.6,-12.8):g.box(14,y,.9,20,.55,.6,steel_)
    for i in range(6):g.box(6+i*3.3,-14.2,.7,.8,4.4,.3,wd)
    q=random.Random(2)
    for i in range(2):
        x=9.5+i*9;g.box(x,-14.2,2,7,4.4,3.3,gun,1.1);g.box(x,-14.2,2.7,7.3,4.7,.7,team if i else edge)
        for j in range(12):ball(g,x-2.7+q.random()*5.4,-15.5+q.random()*2.5,5.3+q.random()*.8,1.0,coalm,q,6,4,.8,.35)
        for a in(-2.2,2.2):g.cyl(x+a,-16.7,1.9,.95,.6,black,axis='y',n=12)
    tank(g,19.5,8,1,3,10,team,steel_)
    for x in (6.7,9.3):
        for i in range(8):
            a=i*pi/4
            beam(g,(x+.46,4.5,36.4),(x+.46,4.5+2.9*cos(a),36.4+2.9*sin(a)),.17,edge)
    gantry(g,8,1.7,32.4,7.2)
    for z in (9,17):
        for s in (-1,1):
            beam(g,(8+s*2,-8+12*z/33,z),(8-s*2,-8+12*(z+8)/33,z+8),.2,frame)
    ladder(g,19.5,4.9,1.2,10)
    for x in (9.5,18.5):
        for u in (-2.8,0,2.8):
            g.box(x+u,-16.5,2.2,.32,.32,3.2,frame)
def pylon(g,team,go):
    for x in(-4.6,4.6):
        for y in(-4.6,4.6):g.box(x,y,0,3,3,1.3,cond)
    lattice(g,0,0,1,9.4,44,.17,edge,7,.42)
    for z,w in((29,12.5),(36.5,9.5)):
        for s in(-1,1):
            beam(g,(0,-.9,z+2.2),(s*w,0,z),.36,edge);beam(g,(0,.9,z+2.2),(s*w,0,z),.36,edge);beam(g,(0,0,z-1.2),(s*w,0,z),.32,edge)
            for j in range(4):g.cyl(s*w,0,z-1-j*.95,.75,.5,brkd,n=10)
    g.box(0,0,44.6,1.6,1.6,1.6,team);g.box(0,-1.5,22,4.6,.4,2.4,team)
    for z,w in ((29,12.5),(36.5,9.5)):
        for s in (-1,1):
            g.cyl(s*w,0,z-4.5,.22,4.7,gun,n=8)
            g.cyl(s*w,0,z-4.8,.51,.52,copper,n=10)
            for k in (1,2,3):
                t=k/4
                beam(g,(s*w*t,-.9*(1-t),z+2.2*(1-t)),(s*w*(t-.2),0,z-1.2*(1.2-t)),.16,steel_)
    for x in (-4.6,4.6):
        for y in (-4.6,4.6):
            g.box(x,y,1.3,2,2,.85,slated)
def chip(g,team,go):
    slab(g,56,44,6,.7)
    g.box(-4,5,1.2,42,24,9.5,wht);g.box(-4,5,1.2,42.7,24.7,1.5,cond);panes(g,-4,5,3.4,42,24,6,4.3,5.4,3.1,3.6,8);flat(g,-4,5,10.7,42,24,team)
    # clean-room hall
    g.box(-8,7,12.4,28,16,6.4,conl);g.box(-8,7,14.2,28.4,16.4,1.9,glas);flat(g,-8,7,18.8,28,16,None,1.1)
    # the roof carries the shape of a chip
    g.box(-8,7,20.5,12,12,1.5,slated,.96);g.box(-8,7,22,7,7,.7,black);g.box(-8,7,22.6,4.4,4.4,.35,circ)
    for i in range(5):
        for s in(-1,1):g.box(-12.4+i*2.2,7+s*6.7,20.5,1,1.9,.7,goldm);g.box(-8+s*6.7,2.6+i*2.2,20.5,1.9,1,.7,goldm)
    for y in(1.5,7,12.5):vent(g,11.5,y,12.7,1.45)
    vent(g,3.6,10.5,20.4,1);vent(g,-19.6,3.4,20.4,1) if 0 else None
    for i,x in enumerate((19.6,19.6)):tank(g,x,[10,2][i],1,3.3,14,team if i==0 else None)
    for y in(2,10):beam(g,(17,y,11),(14,y,11),.45,steel_)
    door(g,-17,-7.2,1.2,6,6);g.box(-4,-9.2,1.2,10,4.6,6,slate_,.95);g.box(-4,-11.6,1.8,5,.4,4,warm);g.box(-4,-11.7,6.2,8.6,.4,1,team)
    g.box(11,-14,1.2,22,10,.15,tar);crates(g,5,-15.5,1.2,team,5,4);box20(g,17,-13,1.2,team);tree(g,-20,-15,1,1.1,1);tree(g,-13.5,-16.5,1,.9,2);flag(g,-25,-12,1,22,team,8)
    apron(g,11,-14,22,10)
    for x in range(-21,6,3):
        g.box(x,-1.27,14,.35,.45,2.6,steel_)
    for y in (2,10):
        for z in (5,12):
            g.cyl(19.6,y,z,3.46,.33,frame,n=24)
    for s in (-1,1):
        g.box(-4+s*1.35,-11.87,1.8,.23,.27,4,slated)
        for i in range(3):
            g.box(-8+s*(8+i*.9),7,20.51,.35,9-i*2,.14,edge)
    ladder(g,19.6,-1.45,1.4,13)
    # A fab breathes: scrubber stacks, a pipe bridge and bulk gas
    for x,h in((10,9),(14.4,9)):g.cyl(x,14.4,12.6,1.0,h,white,.9,16);g.cyl(x,14.4,12.6+h,1.15,.5,edge,n=16);g.cyl(x,14.4,16,1.12,.8,team,n=16)
    for i in range(14):g.box(-24.3+i*3,-7.25,8.6,.5,.35,1.9,conl)
    for z in(12.6,13.7):g.cyl(-24,-6.2,z,.42,41,pipe if z<13 else goldm,axis='x',n=10)
    for x in(-20,-10,0,10):g.box(x,-6.2,11.4,.35,1.5,2.7,gun)
    for x in(22.2,25):g.cyl(x,-5,1.2,1.15,7.2,white,n=16);g.dome(x,-5,8.4,1.15,white,.5,16,5);g.cyl(x,-5,5.6,1.2,.6,team,n=16)
def server(g,team,go):
    slab(g,56,44,6,.7);g.box(4,-14.5,1.2,44,11,.15,tar)
    for i,x in enumerate((-15,1.5)):
        g.box(x,5,1.2,15.4,24,13,con);g.box(x,5,1.2,16,24.6,1.5,cond);g.box(x,-7.1,3,12.6,.6,9.4,black)
        for j in range(4):g.box(x-4.6+j*3.07,-7.5,3.6,2.1,.5,8.2,slated);[g.box(x-4.6+j*3.07,-7.85,4.3+k*1.9,1.3,.3,.75,cyan) for k in range(4)]
        g.gable(x,5,14.2,15.4,24,.01,slate_,con,.8);flat(g,x,5,14.2,15.4,24,team)
        for a in(-3.6,3.6):
            for b in(-2.5,5,12.5):g.box(x+a,b,16.3,5.6,5.6,1.8,slated,.95);g.cyl(x+a,b,18,2.05,.45,black,n=18);g.cyl(x+a,b,18.35,.6,.3,steel_,n=8)
    g.box(-6.7,3,1.2,2,20,10,slate_)
    g.box(18,6,1.2,14,20,8.4,brk);panes(g,18,6,2.6,14,20,6,3.8,6,2.3,3.4,6);pitched(g,18,6,9.6,14,20,.01,brk) if 0 else flat(g,18,6,9.6,14,20,None,1.1);stack(g,22,13,1,1.8,26,team,brk)
    for y in(.5,8):vent(g,16,y,11.4,1.3)
    door(g,18,-4.2,1.2,8,6.6,black)
    for i,(x,y) in enumerate(((-17,-15.5),(-11,-15.5),(-14,-12))):
        g.box(x,y,1.4,3.6,3.2,5.6,slated);g.box(x,y-1.7,2.2,2.3,.25,4,black);[g.box(x,y-1.86,2.7+k*1.1,1.5,.15,.45,cyan) for k in range(3)]
    crates(g,14,-15.5,1.2,team,4,3);box20(g,2.5,-14.5,1.2,slate_);flag(g,25.4,-13,1,20,team,8)
    apron(g,4,-14.5,44,11)
    for x in (-15,1.5):
        for a in (-3.6,3.6):
            for b in (-2.5,5,12.5):
                fan(g,x+a,b,18.09)
        for u in (-6.7,6.7):
            g.box(x+u,-7.45,2.6,.65,.9,10.5,frame)
        g.box(x,-8,12.7,14.8,2.5,.42,edge)
    ladder(g,23,-4.5,1.4,10)
    # Assembly hall: a loading dock with parked trailers, and cable trays between the halls
    for z in(12.2,):
        for y in(-1,6):g.box(-6.7,y,14.2,3.4,1.1,.5,goldm)
    for x in(-15,1.5):g.box(x,-7.95,11.4,15.6,.35,.9,team);[g.box(x-7.7+j*3.08,-7.6,1.6,.3,.6,11,conl) for j in range(6)]
    for y in(1.6,8.2):g.cyl(12,y,10.9,.5,-0+4,pipe,axis='x',n=10)
    g.box(18,-7.4,8.2,11,6,.45,team,.98);[g.box(18+s*5,-10,1.2,.35,.35,7,gun) for s in(-1,1)]
    g.box(18,-7.4,1.2,10,5,1.3,conl)
def store(g,team,go):
    slab(g,56,44,6,.7);g.box(0,-15.5,1.2,50,9,.15,tar)
    # warehouse with loading bays
    g.box(-8,3,1.2,34,20,1.8,cond);g.box(-8,3,3,33,19,9,brk);g.box(-8,3,3,33.6,19.6,1.2,stnd);pitched(g,-8,3,12,33,19,6.2,brk);g.box(-8,-6.9,11,34,.6,1.3,team)
    for i,x in enumerate((-19,-11.5,-4,3.5)):door(g,x,-6.6,3,5.4,6,[steel_,black,steel_,black][i]);g.box(x,-8.3,1.2,6,3,1.7,conl)
    g.box(-15.2,-9.6,8.8,15,5.4,.5,team,.98);g.box(-.2,-9.6,8.8,14,5.4,.5,team,.98)
    for x in(-14,-2):vent(g,x,3,17.4,1.1)
    # grain silos and the elevator that fills them
    for x,y,r,h in((15.5,12,5.2,22),(15.5,1,5.2,22),(24,6.5,3.4,17)):
        g.cyl(x,y,1,r+.5,1.4,cond,n=26);g.cyl(x,y,2.2,r,h,conl if r>4 else steel_,n=28);g.cyl(x,y,h+2.2,r+.3,.5,edge,n=28);g.cyl(x,y,h+2.6,r,2.8,steel_,.7,28)
        for f in(.25,.5):g.cyl(x,y,2.2+h*f,r+.1,.35,edge,n=28)
        g.cyl(x,y,2.2+h*.76,r+.14,1.5,team,n=28)
        for j in range(int(h/1.5)):g.box(x+r*.72,y-r*.72,3+j*1.5,1.2,.35,.22,gun)
    lattice(g,8.4,8,1,3.4,31,.9,steel_,7,.26);g.box(8.4,8,31.5,4.6,4.6,3.2,slate_);beam(g,(8.4,8,32),(15.5,11,27),.55,steel_);beam(g,(8.4,8,32),(15.5,2,27),.55,steel_)
    for i,(x,y) in enumerate(((13,-9),(17.4,-9),(15.2,-12.6),(21,-10))):
        with local(g,x,y,1.3,rz=i*17):g.box(0,0,0,3.8,2.8,2.4,hay);[g.box(a,0,-.02,.3,2.9,2.5,wd) for a in(-1,1)]
    crates(g,-24,-14,1.2,team,5,6);crates(g,-14,-15,1.2,team,3,2)
    apron(g,0,-15.5,50,9)
    for x in (-19,-11.5,-4,3.5):
        for u in (-2.5,2.5):
            g.box(x+u,-11.8,1.36,.28,3.6,.05,conl)
            g.cyl(x+u,-10.25,1.4,.28,2.5,gun,n=8)
            g.cyl(x+u,-10.25,3.25,.3,.45,goldm,n=8)
        g.box(x,-9.6,9.31,.32,5.4,.2,frame)
    for y in (1,12):
        for u in (-.65,.65):
            g.cyl(19.25+u,y-3.75+u,2.6,.15,22,gun,n=8)
        g.cyl(15.5,y,27.4,.95,.8,gun,n=16)
    gantry(g,8.4,5.5,31.4,6)
def atom(g,team,go):
    slab(g,56,46,6,.7);g.box(6,-16.5,1.2,40,9,.15,tar)
    # reactor building: a ribbed drum under a shallow dome
    g.cyl(-13,5,1.2,12.4,1.8,cond,n=40);g.cyl(-13,5,3,11.6,15,conl,n=40);g.cyl(-13,5,14.6,11.75,1.7,team,n=40);g.cyl(-13,5,18,12,.8,edge,n=40)
    g.dome(-13,5,18.8,11.3,wht,.62,40,9);g.cyl(-13,5,25.6,1.7,1.1,slated,n=16);g.cyl(-13,5,26.7,.35,4,steel_,n=8)
    for i in range(16):
        a=i*pi/8
        with local(g,-13,5,3,rz=math.degrees(a)):g.box(11.7,0,0,.7,1.1,11.4,con)
    with local(g,-13,5,1.2,rz=-90):g.box(12,0,0,3.4,6,6.4,slated);g.box(13.8,0,.4,.3,4.2,4.8,black);g.box(13.9,0,5.4,.3,5.4,.7,goldm)
    # turbine hall
    g.box(13.5,7.5,1.2,25,16,9.6,con);g.box(13.5,7.5,1.2,25.6,16.6,1.5,cond);panes(g,13.5,7.5,2.8,25,16,6.6,4,5.4,2.6,3.6,6);flat(g,13.5,7.5,10.8,25,16,team)
    for x in(6,13.5,21):vent(g,x,10,12.6,1.5)
    for y in(3.4,6.2):beam(g,(-2,y,9),(3,y,9),.75,steel_)
    # squat stack, water tanks and switchgear
    g.cyl(-22,16,1.2,1.25,29,conl,1,18);g.cyl(-22,16,24,1.2,1.8,team,n=18);g.cyl(-22,16,30.2,1.05,.3,black,n=18)
    for x in(-23,-16.5):g.cyl(x,-13.5,1.2,2.7,5.2,conl,n=22);g.cyl(x,-13.5,6.4,2.8,.5,edge,n=22);g.cyl(x,-13.5,4.2,2.78,.7,cyan,n=22)
    for i in range(3):
        x=5+i*6.6;g.box(x,-7,1.2,4,4.4,4.4,slated);g.box(x,-7,5.6,4.4,4.8,.45,edge);[g.cyl(x+a,-7,6,.3,2.2,copper,.18,8) for a in(-1.2,0,1.2)]
    door(g,20,-.7,1.2,6,6.4);fence(g,-26,-20.5,26,-20.5,1.2,edge);flag(g,25.5,-13,1,18,team,8)
    # Hoop bands, a personnel lock and a polar-crane rail on the drum; emergency diesels; double fence
    for z in(6.8,10.6):g.cyl(-13,5,z,11.75,.45,con,n=40)
    for i in range(24):
        with local(g,-13,5,18.8,rz=i*15):g.box(11.5,0,0,.2,.2,1.6,edge)
    g.cyl(-13,5,20.2,11.62,.22,edge,n=40);g.cyl(-13,5,20.0,11.3,.6,wht,n=40)
    genset(g,19,-15.3,1.3,team,0,.95);genset(g,10.4,-15.3,1.3,team,0,.95)
    for x in(4.4,9,13.6,18.2):g.box(x,-.75,2,.5,.5,8.4,conl)
    for p in((-26,-19.4),(0,-20.6),(26,-19.4)):g.box(p[0],p[1],1.2,.4,.4,5.2,gun);g.box(p[0],p[1]-.4,6.2,1.3,.7,.5,warm)
def deep(g,team,go):
    # Fat, ribbed white pressure hulls in a yellow lifting frame, with the pumps on top
    for i,y in enumerate((-8.4,0,8.4)):
        L=36 if i!=1 else 40;R=4.0
        g.cyl(-L/2,y,2.6,R,L,white,axis='x',n=32)
        for s in(-1,1):
            with local(g,s*L/2,y,2.6,ry=90*s):g.dome(0,0,0,R*.985,white,.52,32,9);g.cyl(0,0,1.75,1.0,.45,slated,n=16)
        for j in range(9):x=-L/2+2+j*(L-4)/8;g.cyl(x-.28,y,2.6,R+.32,.56,conl,axis='x',n=32)
        for x in(-L/2+3.8,L/2-5.2):g.cyl(x,y,2.6,R+.1,1.5,team,axis='x',n=32)
    for i,y in enumerate((-8.4,)):
        for x in(-9.6,-3.2,3.2,9.6):
            with local(g,x,y,2.6,rx=34):g.cyl(0,-4.3,0,.85,.5,slated,axis='y',n=14);g.cyl(0,-4.5,0,.55,.4,cyan,axis='y',n=14)
    for x in(-20,20):
        for y in(-14,14):
            g.cyl(x,y,-6,1.7,15,yelw,n=18);g.cyl(x,y,9,2.3,.7,yelw,n=18);g.cyl(x,y,9.7,.9,.8,slated,n=12)
            ball(g,x,y,11.2,.6,circ if x*y>0 else cyan,None,10,6,1,0)
    for y in(-14,14):
        for z in(.8,7.6):g.cyl(-20,y,z,.62,40,yelw,axis='x',n=12)
        for x in(-10,0,10):beam(g,(x,y,.8),(x,y,7.6),.42,yelw)
        for x in(-15,5):beam(g,(x-5,y,.8),(x+5 if x<0 else x+5,y,7.6),.3,yelw)
    for x in(-20,-7,7,20):
        g.cyl(x,-14,7.6,.62,28,yelw,axis='y',n=12)
    for x in(-20,20):g.cyl(x,-14,.8,.62,28,yelw,axis='y',n=12)
    # Pump deck: grating, sea-water pumps, manifolds
    g.box(-1,0,8.1,22,12,.45,yelw);g.box(-1,0,8.5,21,11,.12,gun)
    for x in(-9,-5.4):
        for y in(-3.4,3.4):g.cyl(x,y,8.6,1.05,2.9,white,n=16);g.cyl(x,y,11.5,.75,.7,slated,n=12)
    for y in(-4.6,-3.4,3.4,4.6):g.cyl(-10,y,9.4,.4,17,pipe if abs(y)>4 else gun,axis='x',n=10)
    for x in(-12.6,-14.6):beam(g,(x,-3.4,9.2),(x,-7.4,6.2),.45,pipe);beam(g,(x,3.4,9.2),(x,7.4,6.2),.45,pipe)
    g.box(3.4,0,8.6,7.6,7.4,4.4,white);panes(g,3.4,0,9.2,7.6,7.4,3.2,2.4,3.2,1.5,1.7,6);g.box(3.4,0,13,8.2,8,.6,team);cooler(g,3.4,0,13.4,1,4)
    lattice(g,8.9,2.6,8.6,1.9,21,.4,steel_,5,.18);ball(g,8.9,2.6,30.2,.8,circ,None,12,7,1,0);g.cyl(5.4,2.4,14,1.5,.5,wht,1.9,18)
    # Striped rail and the cable that brings power from the dock
    for i in range(20):g.box(-19+i*2,-14.7,10.4,2,.3,.45,yelw if i%2 else white)
    for x in range(-18,20,6):beam(g,(x,-14.5,7.6),(x,-14.7,10.5),.18,yelw)
    g.cyl(20,6,3,.55,6,black,axis='x',n=10)
def data(g,team,go):
    slab(g,56,46,6,.7);g.box(4,-17.5,1.2,44,8,.15,tar)
    # Three long low halls of precast panels; the middle one stands a little higher
    for i,(x,h) in enumerate(((-14.5,10.5),(0,13),(14.5,10.5))):
        g.box(x,3.5,1.2,13,27,h,con,.99,.99);g.box(x,3.5,1.2,13.5,27.5,1.3,cond);g.box(x,3.5,1.2+h,13.7,27.7,1.1,edge);g.box(x,3.5,2+h,12.7,26.7,.7,slate_)
        for j in range(5):g.box(x-6.45+j*3.22,-10.15,2.4,.35,.3,h-1.4,conl)
        # Lit rack rooms behind narrow glass, a louvred intake above
        for j in range(4):
            u=x-4.83+j*3.22;g.box(u,-10.2,3.2,2.1,.4,h-6,black);g.box(u,-10.45,3.6,1.15,.25,h-6.9,cyan)
        for k in range(3):g.box(x,-10.25,h-1.7+k*.75,12.4,.45,.32,louv)
        g.box(x,-10.35,h+.55,13.4,.5,1.1,team)
        if i!=1:
            for a in(-3.1,3.1):cooler(g,x+a,4.2,2.7+h,5,5.2)
        else:
            for a in(-3.1,3.1):cooler(g,x+a,8.3,2.7+h,3,5.2)
    # Side wall: buttresses, louvres and a warm-air duct
    for j in range(7):y=-8+j*3.9;g.box(21.15,y,1.4,.5,.6,9.8,conl);g.box(21.1,y+1.95,4.6,.3,2.5,4,louv) if j<6 else None
    for y in(-2,6,14):g.box(21.3,y,9,.3,1.5,.8,cyan)
    g.box(21.3,3.5,10.7,.4,27.4,1.0,team)
    # Chilled water mains over the roof
    for y in(-7.6,-6.5):g.cyl(-20,y,14.6,.5,40,pipe if y<-7 else team,axis='x',n=12);[g.box(x,y,12.4,.3,.3,2.3,gun) for x in(-18,-9,9,18)]
    # The AI core, set into the roof of the middle hall
    g.cyl(0,-2.6,15,5.0,1.0,cond,n=30);g.cyl(0,-2.6,15.9,4.3,.9,gun,n=30);ball(g,0,-2.6,18.2,3.7,mat('8feaff',.18,vary=0,glow=1.3),None,24,12,1,0)
    for q_ in range(8):
        with local(g,0,-2.6,15.9,rz=q_*45):g.box(4.4,0,0,.9,1.2,3.1,team if q_%4==0 else steel_,.7)
    # Entrance, generator row, transformers and fence
    g.box(0,-12.6,1.2,8.6,4.6,4.8,slate_,.95);g.box(0,-15,1.6,3.6,.4,3.4,warm);g.box(0,-15.1,5.2,6.4,.4,.8,team)
    for x in(-20,-11.2):genset(g,x,-15.6,1.2,team)
    for x in(9.5,14.2,18.9):trafo(g,x,-15.4,1.3)
    beam(g,(7.6,-15.4,1),(7.6,-15.4,8.4),.28,steel_);beam(g,(21,-15.4,1),(21,-15.4,8.4),.28,steel_);beam(g,(7.6,-15.4,8.2),(21,-15.4,8.2),.24,steel_)
    lattice(g,-20.5,14.5,13.4,1.6,13,.4,steel_,4,.18);g.cyl(-20.5,14.5,26.4,.45,.7,amber,n=8)
    fence(g,-26,-21.6,24,-21.6,1.2,edge)
WORKS=['power','coal','pylon','chip','server','store']
if what=='works':
    catcher();g=Mesh();cw=112;size=dict(power=.88,pylon=.8,chip=.93,server=.93,store=.95)
    for i,k in enumerate(WORKS):
        for t,c in enumerate(('1189ff','ff4829')):
            at(g,i*cw+cw/2,t*cw+74,-32,size.get(k,1));random.seed(i);globals()[k](g,solid(c,.5),None)
    g.make('b',.13);camera(3*cw,cw,6*cw,2*cw,K,'works.png',True)
# Goods lorries: 16 bearings. Rows, for blue then red: hay, logs, crates, sealed container, empty.
if what=='carts':
    catcher();g=Mesh();cw=32
    tire=solid('1b2024')
    brake=mat('e94e2f',glow=.5)
    def wheel(x,y,r=1.5):
        for radius,width,m in ((r,.9,tire),(.91,.97,steel_),(.63,1,black),(.34,1,edge)):
            g.cyl(x-width/2,y,r,radius,width,m,axis='x',n=16)
    def lorry(team,load):
        # Cab-over rigid. Keep axle centres, bumper ends, bed and roof height.
        for y in (5.2,-3.2,-6.4):
            for x in (-2.55,2.55):wheel(x,y)
        g.box(0,-.6,1.5,3.4,16.4,.8,gun)
        g.box(0,8,1.2,5.4,.9,1.4,slated)
        prism(g,2.1,2.6,conl,octo(5.4,4.6,.45),.98,0,5.4)
        prism(g,4.35,.48,team,octo(5.4,4.6,.46),.98,0,5.4)
        prism(g,4.8,1.78,wind,octo(5.22,4.42,.52),.91,0,5.38)
        prism(g,6.54,.71,team,octo(5.02,4.25,.54),.87,0,5.32)
        g.box(0,3.38,4.55,4.65,.55,2.03,conl)
        g.box(0,7.7,2.5,3.17,.27,1.85,black)
        for z in (2.8,3.43,4.06):g.box(0,7.84,z,3,.12,.14,edge)
        g.box(0,5.05,7.16,2.2,1.4,.09,frame)
        for d in (-1,1):
            beam(g,(d*2.13,7.56,4.72),(d*1.94,7.36,6.63),.14,conl)
            g.box(d*2.43,3.87,4.62,.32,1.2,2,conl)
            g.box(d*2.77,6.77,5.05,.42,.46,1.02,slated)
            g.box(d*2,7.75,2.61,1,.38,.68,warm)
            g.box(d*2.49,5.15,3.05,1,3.35,.32,gun)
            g.box(d*2.24,.3,1.1,.95,3.33,1.18,steel_)
            g.box(d*2.67,-3.1,2.18,.55,10.65,.58,slated)
            g.box(d*2.08,-8.47,1.92,1,.33,.58,brake)
            for y in (-7,-3.2,.7):g.box(d*2.93,y,2.36,.12,1.14,.23,conl)
        g.box(0,-3.1,2.3,5.8,10.6,.55,wd)
        g.box(0,2.1,2.8,5.8,.4,2.4,slate_)
        if load=='empty':
            for x in range(-2,3):g.box(x,-3.1,2.84,.89,10,.08,wdl if x%2 else wd)
        if load in ('hay','empty','crates'):
            height=1.3 if load=='empty' else 1.7
            for d in (-1,1):
                g.box(d*2.8,-3.1,2.8,.3,10.6,height,frame)
                g.box(d*2.8,-3.1,2.7+height,.36,10.6,.19,edge)
                for y in (-8,-4.8,-1.6,1.6):g.box(d*2.89,y,2.75,.21,.29,height,slated)
            g.box(0,-8.3,2.8,5.8,.3,1.3,frame)
        if load=='hay':
            for i,(x,y,z) in enumerate(((-1.35,.2,0),(1.35,.2,0),(-1.35,-3,0),(1.35,-3,0),(-1.35,-6.2,0),(1.35,-6.2,0),(0,-1.4,2.3),(0,-4.8,2.3))):g.box(x,y,2.85+z,2.55,3,2.25,hay,.96);g.box(x,y,2.8+z,2.65,.35,2.35,wd)
        if load=='logs':
            for i,(x,z) in enumerate(((-1.8,0),(0,0),(1.8,0),(-.9,1.5),(.9,1.5),(0,3))):g.cyl(x,-8.7,3.75+z,.92,11,logs,axis='y',n=12);g.cyl(x,-8.8,3.75+z,.68,.15,wdl,axis='y',n=12)
            for y in(-6.6,-.2):[g.box(x,y,2.8,.35,.5,4.2,gun) for x in(-2.75,2.75)]
        if load=='crates':
            for i,(x,y,h,m) in enumerate(((-1.3,.2,2.8,wdl),(1.3,.1,2.3,wd),(-1.3,-3.1,2.3,cond),(1.3,-3.2,3,wdl),(-1.2,-6.3,2.8,wd),(1.4,-6.2,2.2,team))):g.box(x,y,2.85,2.4,2.8,h,m,.97);g.box(x,y,2.85+h*.45,2.5,2.9,.3,gun)
        if load=='box':
            g.box(0,-3.1,2.85,5.5,10.4,4.8,conl,.99);g.box(0,-3.1,7.6,5.7,10.6,.4,edge);g.box(0,-3.1,4.6,5.62,10.5,1,team);[g.box(0,y,2.85,5.68,.3,4.8,cond) for y in(-7.2,-5.2,-1,1)];g.box(0,-8.35,3.3,4.6,.2,3.8,slated)
            for x in (-1.23,1.23):
                g.box(x,-8.48,3.18,2.27,.15,4.12,con)
                g.box(x*.48,-8.58,3.29,.16,.15,3.9,gun)
            for y in range(-7,2):g.box(0,y,7.95,5.1,.25,.05,frame)
    for t,c in enumerate(('1189ff','ff4829')):
        for j,load in enumerate(('hay','logs','crates','box','empty')):
            for i in range(16):at(g,i*cw+16,(t*5+j)*cw+20,-i*22.5,.88);lorry(solid(c,.5),load)
    g.make('b',.07);camera(8*cw,5*cw,16*cw,10*cw,K,'carts.png',True)
# The death robot: a hunched walker with a siege cannon, a rotary gun and two missile pods.
# One sheet a side, without shadows, which the game casts from the same picture. 16 bearings clockwise from away. Rows: standing, six walking, firing.
if what in('robot0','robot1'):
    g=Mesh();cw,ch=80,84;from contextlib import contextmanager;team=mat(('0f74dc','ea4024')[what=='robot1'],.42,.15,.2,.5)
    ar=mat('8e938f',.52,.35,.26,.42);arl=mat('c3c4bb',.55,.2,.22,.42);ard=mat('4f575b',.5,.45,.16,.5);jt=mat('252a2e',.5,.5,.05);amb=mat('ff8a1e',.4,vary=0,glow=1.6);vis=mat('ff6a14',.3,vary=0,glow=2.4)
    # Armour is lofted from rounded rings, so every plate curves. (height, width, depth, x, y)
    def sq(v,e):return math.copysign(abs(v)**e,v)
    def loft(rings,m,e=.55,n=0):
        # Octagons with cut corners give crisp chamfers. The chest and head pass n for a true curve.
        P=[];F=[];k=len(rings);c=.29 if e<.7 else .33
        pts=[(1,-1+2*c),(1,1-2*c),(1-2*c,1),(-1+2*c,1),(-1,1-2*c),(-1,-1+2*c),(-1+2*c,-1),(1-2*c,-1)] if not n else [(sq(cos((i+.5)*2*pi/n),e),sq(sin((i+.5)*2*pi/n),e)) for i in range(n)]
        N=len(pts)
        for z,w,d,x,y in rings:P+=[(x+w/2*a,y+d/2*b,z) for a,b in pts]
        for j in range(k-1):
            for i in range(N):F.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
        F.append(tuple(reversed(range(N))));F.append(tuple(range((k-1)*N,k*N)));g.add(P,F,m,bool(n))
    def pad(x,y,z,w,d,h,m,t=1,e=.5,r=.13):
        'A cushion-edged block'
        q=[(0,1-2.1*r),(r*.3,1-.8*r),(r,1),(1-r,1),(1-r*.3,1-.8*r),(1,1-2.1*r)]
        loft([(z+h*f,w*u*(1+(t-1)*f),d*u*(1+(t-1)*f),x,y) for f,u in q],m,e)
    @contextmanager
    def along(a,b):
        'z runs from a to b, and y stays on the forward side'
        a=Vector(a);b=Vector(b);z=(b-a);l=z.length;z=z/l;y=Vector((0,1,.35));y=(y-z*y.dot(z)).normalized();x_=y.cross(z);old=g.M
        g.M=old@Matrix(((x_.x,y.x,z.x,a.x),(x_.y,y.y,z.y,a.y),(x_.z,y.z,z.z,a.z),(0,0,0,1)))
        yield l
        g.M=old
    def disc_(x,y,z,r,h,m,axis='x'):g.cyl(x,y,z,r,h,m,axis=axis,n=28)
    def leg(e,step,lift,drop):
        hip=Vector((e*7,-1,28-drop));foot=Vector((e*12.5,step,3+lift));mid=(hip+foot)/2;v=foot-hip;reach=math.sqrt(max(1.5,15.4**2-(v.length/2)**2));fw=Vector((e*.3,1,.25));fw=(fw-v.normalized()*fw.dot(v.normalized())).normalized();knee=mid+fw*reach*.8
        ball(g,*hip,4.6,jt,None,24,14,1,0)
        with along(hip,knee) as l:
            g.cyl(0,0,0,2.4,l,jt,2.1,20)
            loft([(1.2,5,5,0,.2),(2.2,7.6,7.4,0,.5),(l*.42,9,9.2,e*.3,1),(l*.72,7.4,8,0,1),(l-2.4,5.4,6,0,.6)],ar,.72)
            loft([(3,3.4,2,e*.2,4.4),(4.6,5.2,3.4,e*.2,4.6),(l*.6,5.6,3.2,e*.2,4.9),(l-3.6,3.6,2,0,4)],arl,.7)
            loft([(l*.26,1,3.4,e*4.3,.8),(l*.34,1.6,5,e*4.5,.9),(l*.6,1.5,4.6,e*4.1,1),(l*.7,.8,3,e*3.7,1)],team,.7)
        ball(g,*knee,3.9,jt,None,24,14,1,0)
        with along(knee,foot) as l:
            g.cyl(0,0,0,2.2,l,jt,2,20)
            for s in(-1,1):disc_(s*3.9-.45,0,0,2.5,.9,arl);disc_(s*4.2-.4,0,0,1.3,.8,ard)
            # kneecap, then a shin that swells at the calf and flares over the foot
            loft([(-4,3.4,2,0,3.6),(-2.8,5.6,3.6,0,4),(0,7,4.4,0,4.6),(2.6,6,3.8,0,4.6),(4.4,3.6,2,0,4)],team,.72)
            loft([(1.6,5,5,0,-.4),(3,7,7.4,0,-.6),(l*.4,8.2,9.2,0,-1),(l*.72,7.8,8.6,0,-.4),(l*.95,9.4,9.8,0,.4),(l+.6,8.4,8.8,0,.6)],ar,.72)
            loft([(4.6,2.6,1.6,0,3.2),(5.8,4.4,3,0,3.4),(l*.7,5,3.2,0,3.8),(l*.92,6,3.4,0,4.6),(l,4.8,2,0,4.6)],arl,.7)
            for s in(-1,1):g.cyl(s*2.6,-4.8,2.4,.75,l-5,steel_,n=12)
        with local(g,foot.x,foot.y,foot.z-3,rz=-e*8):
            loft([(0,8,12.6,0,1),(.7,9.4,14.4,0,1),(2,9,13.6,0,.8),(3.6,7.4,9.6,0,-.2),(4.8,5.4,6.4,0,-.8)],ard,.62)
            loft([(2.4,6.6,6,0,3.4),(3.2,6.4,6.6,0,3),(4.4,5,5,0,1.8),(5,3.6,3.4,0,1.2)],arl,.7)
            for s in(-1,0,1):
                with local(g,s*2.9,7.6,.1,rz=-s*8):loft([(0,2.2,4.4,0,0),(.6,2.7,5.2,0,0),(1.6,2.4,4.4,0,-.3),(2.5,1.4,2.6,0,-1)],jt,.7)
            loft([(0,4,3.2,0,-6.6),(.8,4.8,4,0,-6.6),(2.2,3.4,3,0,-6)],jt,.7)
    def robot(row):
        walk=1<=row<=6;fire=row==7;p=(row-1)*pi/3;sw=cos(p)*7.8 if walk else 0;bob=abs(sin(p))*1.5 if walk else 0;drop=2.4-bob+(1.1 if fire else 0)
        for e in(-1,1):
            st=e*sw if walk else (5.8 if e<0 else -4.8);li=max(0,-e*sin(p))*5 if walk else 0;leg(e,st,li,drop)
        rec=3.6 if fire else 0
        with local(g,0,-.4-rec*.25,28-drop,rx=-8+(5 if fire else 0),rz=(-sw*.9 if walk else -6)):
            # hips and waist
            loft([(-4.4,6,5,0,.4),(-3.4,10,7.6,0,.3),(-.6,13.4,9.4,0,0),(1.6,11.6,8.6,0,0),(2.6,8.4,7,0,0)],ard,.7)
            loft([(-5.4,2.6,1.6,0,4.6),(-4,4.8,2.8,0,4.8),(-1,6.4,3.2,0,4.6),(1.2,5,2.2,0,4)],team,.7)
            for s in(-1,1):loft([(-3.4,3,4.4,s*7,1),(-2,4.6,6.4,s*7.2,1),(1,4.4,6,s*6.8,.6),(2.2,2.8,4,s*6.4,.4)],ar,.7)
            g.cyl(0,0,2,4.9,3.6,jt,n=28);g.cyl(0,0,3.4,5.4,.7,steel_,n=28)
            # hull: a barrel chest under a sloping collar
            loft([(4.4,9,8,0,.2),(5.6,13.4,11.6,0,.4),(9,18,15.6,0,.5),(13,20.4,17.2,0,0),(16.6,18.8,16,0,-.6),(19.6,14,12.4,0,-1.4),(21.2,8.6,8,0,-1.8)],ar,.84,14)
            loft([(5.4,6,2.4,0,6),(6.6,8.8,4,0,7),(10,10.6,4.4,0,8),(12.4,8.6,3.4,0,7.8)],arl,.74);[g.cyl(-2.8,10.15+i*.12,7.2+i*1.3,.36,5.6,jt,axis='x',n=10) for i in range(3)]
            for s in(-1,1):
                loft([(7,3.4,4,s*7.4,5.2),(8.4,5,6.4,s*7.6,5.2),(12.6,5.6,7.2,s*7.6,4.6),(15.4,4,5,s*7.2,3.4)],arl,.72)
                loft([(13.6,3,3.2,s*6.6,5.6),(14.6,4.8,5,s*6.8,5.4),(16.4,4.6,4.6,s*6.4,4),(17.8,2.8,2.6,s*6,2.8)],team,.72)
                g.cyl(s*3.5,-9.4,8.6,1.7,11.4,jt,1.35,18);g.cyl(s*3.5,-9.4,19.8,1.75,.8,arl,n=18);g.cyl(s*3.5,-9.4,20.5,1.2,.25,amb,n=18)
            loft([(6,8,3,0,-7),(7.6,11,5,0,-7.4),(14,11,5,0,-7.6),(17,7,3,0,-6.6)],ard,.7)
            for z in(9.2,16.4):loft([(z,18.6 if z<10 else 19.3,16 if z<10 else 16.5,0,.45 if z<10 else -.55),(z+.45,18.8 if z<10 else 19.1,16.1 if z<10 else 16.4,0,.4 if z<10 else -.6)],jt,.84,14)
            pad(0,-3,20.4,5.6,5.2,1.1,arl,.8);pad(-6,-3.6,18.6,3,4.4,1.6,ard,.85);pad(6,-3.6,18.6,3,4.4,1.6,ard,.85)
            # sunken head with one long visor
            g.cyl(0,4.4,15.4,5.8,1.6,ard,5.2,32);loft([(15.6,10,9.6,0,4.4),(18,10.6,10.2,0,4.4),(20.4,8.4,8,0,3.8),(22,4.6,4.6,0,3.2)],ar,.72)
            loft([(15.6,7.6,2.4,0,8.2),(16.3,8.8,3.4,0,8.2),(17.9,8.8,3.4,0,8),(18.6,7.4,2.4,0,7.6)],jt,.75);loft([(16.5,6.2,1,0,9.7),(16.8,6.8,1.3,0,9.75),(17.5,6.8,1.3,0,9.7),(17.8,6,1,0,9.55)],vis,.8)
            loft([(18.4,7,3,0,7.4),(19.2,7.6,4,0,6.8),(20.8,5,5,0,5.4),(21.8,2.4,3.4,0,4.4)],team,.8);g.cyl(4.6,-1,20,.2,8,steel_,n=8)
            for s in(-1,1):
                # rounded shoulders carrying the pods
                ball(g,s*12.6,-.4,14.4,5.2,jt,None,24,14,1,0)
                loft([(11,6,8.4,s*15.6,-.4),(12.6,9.4,11.8,s*15,-.4),(16,10.6,12.6,s*14.4,-.4),(18.8,8.4,10.4,s*13.8,-.6),(20.2,5,7,s*13.4,-.8)],ar,.84)
                loft([(12.4,1.4,5,s*19.6,-.4),(14,2,7.4,s*19.8,-.4),(16.4,1.8,7,s*19.2,-.4),(17.8,1,4.4,s*18.4,-.4)],team,.76)
                with local(g,s*13.8,-1.6,20.8,rx=10,ry=s*8):
                    pad(0,-.2,0,10.6,12.2,8,ar,.97,.42,.15);pad(0,-.6,7.2,8.6,10,1.6,arl,.92,.45,.3);pad(0,-.8,8.3,4,8,.9,team,.9,.5,.3);pad(s*5.1,-.4,1.5,1.4,8.8,4.8,team,1,.5,.2)
                    loft([(.3,9.6,1.8,0,5.4),(.9,10.4,2.4,0,5.5),(6.9,10.4,2.4,0,5.5),(7.6,9.6,1.8,0,5.4)],team,.42);loft([(1,8.4,1.4,0,6.3),(1.4,9,1.6,0,6.3),(6.4,9,1.6,0,6.3),(6.8,8.4,1.4,0,6.3)],jt,.4)
                    for i in range(3):
                        for j in range(2):g.cyl(-2.9+i*2.9,6.7,2.45+j*2.9,1.25,.7,ard,axis='y',n=20);g.cyl(-2.9+i*2.9,7.1,2.45+j*2.9,.95,.42,amb,.6,20,'y')
            # siege cannon on the right
            el=(17,1.6,7.6)
            with along((13.6,-.4,13.6),el) as l:g.cyl(0,0,0,2.6,l,jt,n=20);loft([(.4,4.4,4.6,0,0),(1.6,6.4,6.8,0,0),(l-1.6,6,6.4,0,0),(l-.4,4,4.4,0,0)],ar,.75)
            ball(g,*el,3.9,jt,None,24,14,1,0);disc_(20.2,1.6,7.6,2.4,.9,arl)
            with local(g,17.2,1.5-rec,7,rx=-3):
                with local(g,0,-3.6,0,rx=-90):
                    loft([(0,5,5,0,0),(1,7.4,7.4,0,0),(5,9,9.2,0,0),(9,8.8,9,0,0),(11.6,7.6,7.8,0,0),(12.6,6,6.2,0,0)],ar,.78)
                    loft([(1.6,3.4,1.6,0,-4),(2.8,5.2,2.6,0,-4.2),(8.6,5.4,2.6,0,-4.3),(10.6,3.4,1.6,0,-3.8)],arl,.72);loft([(4.4,2.6,.8,0,-5.4),(5,3.4,1,0,-5.5),(7.4,3.4,1,0,-5.5),(8,2.6,.8,0,-5.4)],team,.6)
                    loft([(2.4,1,3.6,4.3,0),(3.4,1.6,5,4.5,0),(8,1.6,5,4.5,0),(9.4,1,3.4,4.1,0)],team,.7)
                for y,r,h,m,r2 in((8.6,3.7,1.4,ard,3.7),(10,3.05,14,ar,2.8),(12.4,3.5,1.1,arl,3.5),(15.6,3.4,1.1,arl,3.4),(18.8,3.3,1.1,arl,3.3),(22,3.3,1.2,ard,4.1),(23.2,4.1,3.2,ard,4.1),(26.4,4.1,.8,ard,3.6),(27.1,2.7,.25,black,2.7)):g.cyl(0,y,0,r,h,m,r2,32,'y')
                for a in range(6):g.cyl(3.9*cos(a*pi/3),23.8,3.9*sin(a*pi/3),.55,2,jt,axis='y',n=10)
            # rotary gun on the left
            el=(-17,2.4,7.8)
            with along((-13.6,-.4,13.6),el) as l:g.cyl(0,0,0,2.6,l,jt,n=20);loft([(.4,4.4,4.6,0,0),(1.6,6.4,6.8,0,0),(l-1.6,6,6.4,0,0),(l-.4,4,4.4,0,0)],ar,.75)
            ball(g,*el,3.8,jt,None,24,14,1,0);disc_(-21,2.4,7.8,2.3,.9,arl)
            with local(g,-17,2.4,7,rx=-3,rz=3):
                with local(g,0,-2.4,0,rx=-90):
                    loft([(0,4,4.2,0,0),(1,6.4,6.6,0,0),(4.6,7.8,8,0,0),(8.4,7.4,7.6,0,0),(10.4,5.8,6,0,0)],ar,.78);loft([(1.6,3,1.4,0,-3.4),(2.8,4.6,2.4,0,-3.6),(7,4.6,2.4,0,-3.7),(8.8,3,1.4,0,-3.2)],arl,.72);loft([(2.4,1,3,-3.7,0),(3.4,1.6,4.4,-3.9,0),(6.8,1.6,4.4,-3.9,0),(8,1,3,-3.5,0)],team,.7)
                g.cyl(0,7.6,0,3.1,2.4,ard,2.7,28,'y')
                for i in range(6):g.cyl(1.6*cos(i*pi/3),9.6,1.6*sin(i*pi/3),.74,10.4,steel_,axis='y',n=14);g.cyl(1.6*cos(i*pi/3),19.95,1.6*sin(i*pi/3),.42,.12,black,axis='y',n=10)
                for y in(12.4,18):g.cyl(0,y,0,2.65,1,ard,axis='y',n=28)
    for row in range(8):
        for i in range(16):at(g,i*cw+cw/2,row*ch+60,-i*22.5,.98);robot(row)
    g.make('b',.16);camera(8*cw,4*ch,16*cw,8*ch,K,what+'.png',True)
if what=='works2':
    catcher();g=Mesh();cw=112
    for i,(k,z) in enumerate((('atom',.92),('deep',.9),('data',.94))):
        for t,c in enumerate(('1189ff','ff4829')):
            at(g,i*cw+cw/2,t*cw+74,-32,z);random.seed(i);globals()[k](g,solid(c,.5),None)
    g.make('b',.13);camera(1.5*cw,cw,3*cw,2*cw,K,'works2.png',True)
# Homes, shops, parks and clock towers that grow around a city.
if what=='town':
    exec('def townhouse('+(old/'render_slate.py').read_text().split('def townhouse(')[1].split('def skyscraper(')[0])
    catcher();g=Mesh();cw,ch=44,60;sl=slate_
    def plot(w=25,d=22):prism(g,0,.5,sand,octo(w,d,3));prism(g,.5,.35,stnd,octo(w-2.4,d-2.4,2.4))
    def lamp(x,y):g.cyl(x,y,.5,.28,7.5,gun,.2,8);g.box(x,y,7.8,1.1,1.1,.9,warm)
    def doorstep(f,v):
        # Paths and planting follow the increasing footprint of each home.
        d=11.5+v if f<2 else 13+v%2
        y=-d/2
        for i in range(3):
            g.box(0,y-1-i,1.15-i*.1,3.6-i*.35,1,.22,conl)
        if f<2:
            for x in (-1.5,1.5):
                g.cyl(x,y-1.5,1,.16,4,wdl,n=8)
            g.box(0,y-1,5.35,4.2,2.4,.24,edge)
            g.box(0,y-.96,3.3,1.35,.18,.78,warm)
        else:
            # Recessed windows between projecting balcony rails.
            for j in range(f-1):
                with local(g,3.4,y-1,6.1+j*4.1):
                    g.box(0,0,0,5,2,.34,conl)
                    g.box(0,-.92,1.35,5,.2,.22,slated)
                    for u in (-2.3,0,2.3):
                        g.box(u,-.92,.3,.17,.2,1.1,gun)
        for x in (-5,5):
            g.box(x,-8.6,.86,4.2,1.5,.74,brkd)
            for j in range(3):
                ball(g,x+1.25*(j-1),-8.6,1.75,.92,leafs[(j+v)%3],q,8,5,.85,.15)
    def shop(q):
        for x in range(-7,8,2):
            g.box(x,-4.65,1,.28,.32,4.3,wd)
        for x in (-7.7,7.7):
            g.cyl(x,-8.15,.9,.16,3.8,steel_,n=8)
        g.box(0,2,.8,18,12,8,brk);panes(g,0,2,4.6,18,12,4,3.6,4,1.8,2.4,5);g.box(0,-4.3,1.2,15.5,.5,4,warm);pitched(g,0,2,8.8,18,12,4.6,brk)
        for i in range(8):g.add([(-8+i*2,-4.4,6.4),(-6+i*2,-4.4,6.4),(-6+i*2,-8.4,4.7),(-8+i*2,-8.4,4.7),(-8+i*2,-4.4,6.1),(-6+i*2,-4.4,6.1),(-6+i*2,-8.4,4.4),(-8+i*2,-8.4,4.4)],[(3,2,1,0),(4,5,6,7),(2,3,7,6)],[wht,redf][i%2])
        crates(g,-6,-9.5,.8,wdl,3,3)
    def clock(q):
        g.box(0,1,.8,10.5,10.5,19,brk);g.box(0,1,.8,11.6,11.6,2.2,stnd)
        for z in(8,14.4):g.box(0,1,z,11.2,11.2,.6,stnd)
        panes(g,0,1,3,10.5,10.5,10.6,3.4,5.4,1.7,3,4);g.box(0,1,19.8,11.6,11.6,.9,stn)
        g.box(0,1,20.6,9.4,9.4,7.4,stn);g.box(0,1,27.8,10.6,10.6,.8,stnd);prism(g,28.6,9,sl,octo(10.4,10.4,1.2),.05,0,1);g.cyl(0,1,37,.25,3,goldm,n=6)
        for x,y,axis in ((0,-4.05,'y'),(4.7,1,'x')):
            g.cyl(x,y,24.3,3.38,.55,slated,axis=axis,n=32)
            g.cyl(x,y,24.3,2.93,.63,wht,axis=axis,n=32)
        g.cyl(0,-4.17,24.3,2.93,.16,wht,axis='y',n=32)
        g.box(0,-4.6,1,3,.8,4.7,wd)
        g.box(0,-4.9,5.7,4,1.6,.55,slate_)
        g.box(0,-4.28,24.3,.45,.3,2.1,black);g.box(.7,-4.28,24.1,1.5,.3,.45,black);g.box(5.43,1,24.3,.3,.45,2.1,black);g.box(5.43,1.7,24.1,.3,1.5,.45,black)
    def park(q):
        prism(g,.86,.12,leafs[1],octo(20.5,17.5,2.4));g.box(0,0,.95,20,2.2,.12,sand);g.box(0,0,.95,2.2,17,.12,sand)
        g.cyl(0,0,.9,4.4,1.1,stnd,n=26);g.cyl(0,0,1.95,3.8,.1,mat('58b9cf',.12,vary=.1),n=26);g.cyl(0,0,1.6,1.1,2.6,stn,.7,14);g.cyl(0,0,4,1.8,.4,stn,n=16);g.cyl(0,0,4.4,.25,1.8,wht,.1,6)
        for i,(x,y) in enumerate(((-7,5.6),(7,5.6),(-7,-5.6),(7,-5.6))):tree(g,x,y,.9,1.05,i)
        for x in (-3.6,3.6):
            for u in (-1.4,1.4):
                g.box(x+u,-7,1,.32,1.1,.9,gun)
            g.box(x,-7,1.9,3.8,1.2,.26,wdl)
            g.box(x,-7.55,2.1,3.8,.25,.95,wd)
        for i in range(12):
            with local(g,0,0,2,rz=i*30):
                g.box(4.08,0,0,.67,1.95,.27,conl)
    for i in range(15):
        at(g,i*cw+22,46,-32,.72);q=random.Random(i*7+5);random.seed(i);plot()
        if i<12:
            f,v=i//3,i%3
            if f<2:townhouse(g,15+v*1.6,11.5+v,7.4+f*4.4,random.Random([3,11,6][v]),sl)
            else:midrise(g,14.5+v,13+v%2,[14.5,20.5][f-2]+v*.8,random.Random([5,2,9][v]),sl)
            doorstep(f,v)
            tree(g,-9.4,-8,.8,.8,v);lamp(9.8,-8.6)
        else:[shop,park,clock][i-12](q);i==13 or lamp(9.8,-9);i==13 or tree(g,-10,-7.6,.8,.75,i)
    g.make('b',.1);camera(15*cw/2,ch/2,15*cw,ch,K,'town.png',True)
# Straight pieces every 7.5 degrees as they look on screen, then the bends, then the goods.
if what=='belts':
    catcher();g=Mesh();cw=32;N=24;LEN=12
    def piece(px,py,a,pipe):
        dx,dy=cos(a)*LEN/2,sin(a)*LEN/2;g.M=Matrix.Translation((px,-py*SY,0));p=Vector((-dx,dy*SY,0));q=Vector((dx,-dy*SY,0));v=q-p;l=v.length;u=v/l;w=Vector((-u.y,u.x,0));base=g.M
        g.M=base@Matrix(((u.x,w.x,0,0),(u.y,w.y,0,0),(0,0,1,0),(0,0,0,1)));e=l+.5
        if pipe:
            g.cyl(-e/2,0,3.1,1.25,e,steel_,axis='x',n=14)
            for sign in (-1,1):
                g.cyl(sign*1.12-.16,0,3.1,1.49,.32,gun,axis='x',n=16)
                g.cyl(sign*1.46-.12,0,3.1,1.33,.24,edge,axis='x',n=16)
            g.cyl(-.55,0,3.1,1.75,1.1,edge,axis='x',n=14);g.box(0,0,0,1.4,3.4,2.4,cond,.8);return
        for x in(-l*.27,l*.27):g.box(x,-3.1,0,.8,.8,2.2,gun);g.box(x,3.1,0,.8,.8,2.2,gun);g.box(x,0,0,1.6,8,.45,cond)
        g.box(0,0,2.1,e,5.6,.9,rubber)
        for s in(-1,1):g.box(0,s*3.35,1.7,e,.95,1.9,frame);g.box(0,s*3.35,3.6,e,.5,.22,edge)
        for side in (-1,1):
            for x in (-l*.27,l*.27):
                g.box(x,side*3.35,2.1,.8,1.14,1.85,slated)
                g.cyl(x,side*3.35,3.94,.25,.14,edge,n=8)
            g.box(0,side*2.45,3,.16+l,.2,.07,gun)
        n=max(2,int(l/2.4))
        for i in range(n):g.box(-l/2+(i+.5)*l/n,0,3.0,.28,5.5,.12,cond)
    for j in range(2):
        for i in range(N):piece(i*cw+cw/2,j*cw+cw/2+2,i*pi/N,j)
    def cell(i):g.M=Matrix.Translation((i*cw+cw/2,-(2*cw+cw/2+2)*SY,0))
    cell(0);g.cyl(0,0,0,3.4,1.8,cond,n=18);g.cyl(0,0,1.7,4.35,1.9,frame,n=26);g.cyl(0,0,3.6,4.1,.2,edge,n=26);g.cyl(0,0,3.75,3.1,.2,rubber,n=24)
    for i in range(8):
        with local(g,0,0,4,rz=i*45):
            g.box(2.1,0,0,1.8,.27,.11,frame)
    cell(1);ball(g,0,0,3.1,1.7,steel_,None,14,8,1,0);g.box(0,0,0,2.4,2.4,2.2,cond,.8)
    q=random.Random(4);z=.05
    cell(2)
    with local(g,0,0,z,rz=-32):g.box(0,0,0,4.4,3.2,2.7,hay);[g.box(x,0,-.02,.35,3.35,2.85,wd) for x in(-1.2,1.2)]
    cell(3)
    with local(g,0,0,z,rz=-24):[g.cyl(-3,y,1+k*1.5,.95,6,logs,axis='x',n=12) for y,k in((-1,0),(1,0),(0,1))];[g.cyl(2.95,y,1+k*1.5,.7,.12,wdl,axis='x',n=12) for y,k in((-1,0),(1,0),(0,1))]
    cell(4);[ball(g,(q.random()-.5)*3.6,(q.random()-.5)*3,.9+q.random()*1.2,1.25,[steel_,conl,copper][j%3],q,7,5,.85,.3) for j in range(9)]
    cell(5);[ball(g,(q.random()-.5)*3.8,(q.random()-.5)*3.2,.9+q.random()*1.2,1.25,coalm,q,7,5,.85,.3) for j in range(10)]
    cell(6)
    with local(g,0,0,z,rz=-32):g.box(0,0,0,4.4,3.8,1.5,slated);g.box(0,0,1.5,2.3,2.1,.45,circ);[g.box(x,s*2.1,.4,.5,.6,.5,goldm) for x in(-1.4,0,1.4) for s in(-1,1)]
    with local(g,0,0,z,rz=-32):
        g.box(0,0,1.95,1.2,1,.19,gun)
    cell(7)
    with local(g,0,0,z,rz=-32):g.box(0,0,0,3.4,3,4.6,slated);[g.box(0,-1.6,.7+k*1.2,2.3,.2,.5,cyan) for k in range(3)];g.box(1.8,0,.7,.15,2,3,edge)
    with local(g,0,0,z,rz=-32):
        for j in range(4):
            g.box(0,-.9+j*.6,4.6,2.5,.3,.18,frame)
    # Loading hatches, one for each side of a works yard: 0 right-front, then a quarter turn each
    for i in range(4):
        cell(8+i)
        with local(g,0,0,0,rz=-32+90*i):
            g.box(-1.6,0,-.1,8.2,10.6,1.5,cond);g.box(-2.2,-4.6,1.3,6.4,1.3,6.8,slated);g.box(-2.2,4.6,1.3,6.4,1.3,6.8,slated);g.box(-2.2,0,7.6,7,10.8,1.5,slate_);g.box(-2.2,0,9.1,5.6,9.2,.6,edge)
            g.box(-4.6,0,1.3,1.4,8,6.3,black);g.box(1.15,0,6.9,.4,8.2,.9,goldm);g.box(.6,0,1.2,5.2,5.6,1.3,rubber)
            for s in(-1,1):g.box(1.3,s*4.6,1.4,.35,.9,5.4,goldm)
            # Raised folded seams on the canopy and paired guide rails. Leave
            # the mouth dark so the moving belt is visible between the jambs.
            for y in (-4,0,4):
                g.box(-2.2,y,9.68,5.8,.4,.25,frame)
            for s in (-1,1):
                g.box(-2.2,s*5.31,4.9,5.6,.24,.64,frame)
                g.box(.64,s*3.15,1.28,5.2,.6,1.75,frame)
                g.box(1.45,s*4.6,1.5,.38,1.15,1.42,gun)
                g.box(1.48,s*4.6,4.07,.33,1,.7,slated)
            for x in (-.7,.7,2.1):
                g.cyl(x,-2.7,2.5,.3,5.4,steel_,axis='y',n=10)
            g.box(1.34,0,7.9,.4,10.9,.45,edge)
    g.make('b',.08);camera(N*cw/2,1.5*cw,N*cw,3*cw,K,'belts.png',True)
if what=='walls':
    # 24 columns of 48 x 56. Rows: timber run, stone run, both worn, timber gate shut (12 angles) and open (12), stone gate the same, then posts and pennants.
    catcher();g=Mesh();cw=48;ch=56;N=24;LEN=13.4;SX=Matrix
    logd=mat('6b4a30',.9,vary=.3,scale=1.4);logl=mat('86613f',.9,vary=.3,scale=1.4);cut=mat('b08a5a',.9,vary=.15);rope=mat('b7a37c',.95,vary=.1)
    st1=mat('8d9298',.9,vary=.3,scale=1.2);st2=mat('767c84',.9,vary=.3,scale=1.2);st3=mat('a3a7aa',.9,vary=.25,scale=1.2);red=mat('ff4829',.6,vary=0);blue=mat('1189ff',.6,vary=0)
    def put(c,r,a=0):
        ux,uy=cos(a),-sin(a);l=math.hypot(ux,uy*SY);u=Vector((ux,uy*SY,0))/l;w=Vector((-u.y,u.x,0))
        g.M=Matrix.Translation((c*cw+cw/2,-(r*ch+44)*SY,0))@Matrix(((u.x,w.x,0,0),(u.y,w.y,0,0),(0,0,1,0),(0,0,0,1)));return LEN*l
    def stake(x,y,h,r,m,q):
        # Faceted axe cuts. Keep the lower radius and centre line of the run.
        g.cyl(x,y,-.3,r,h-.65,m,r*.95,9)
        ring=[]
        for j in range(9):
            a=j*2*pi/9
            ring.append((x+.95*r*cos(a),y+.95*r*sin(a),h-.54+q.uniform(-.34,.34)))
        foot=[(u,v,h-.97) for u,v,z in ring]
        g.add(foot+ring,[(j,(j+1)%9,9+(j+1)%9,9+j) for j in range(9)],m)
        tip=(x+q.uniform(-.39,.39),y+q.uniform(-.25,.25),h+q.uniform(.82,1.95))
        for j in range(9):
            g.add([ring[j],ring[(j+1)%9],tip],[(0,1,2)],cut if j%3 else logl)
        for side in (-1,1):
            beam(g,(x,side*r+y,h*.5),(x+.18,side*r*.95+y,h-.9),.077,logd)
    def timber(e,worn=0,seed=1):
        q=random.Random(seed);n=max(3,round(e/2.15))
        for i in range(n):
            x=-e/2+(i+.5)*e/n;h=10.6+q.random()*1.3
            if worn and q.random()<.4:h*=.35+q.random()*.4
            stake(x,(q.random()-.5)*.3,h,1.13,[logd,logl][q.random()<.45],q)
        for z in(3.3,7.7):
            for s in(-1,1):
                if worn and z>5:continue
                g.cyl(-e/2-.2,s*1.35,z,.5,e+.4,logl,axis='x',n=8)
                for x in (-e*.25,e*.25):
                    for d in (-.24,.24):
                        g.cyl(x+d-.16,s*1.35,z,.62,.32,rope,axis='x',n=9)
    def blockstone(x,y,z,w,d,h,m,q):
        # A chipped corner, recessed mortar and a lighter exposed top edge.
        pts=octo(w,d,min(w*.28,q.uniform(.2,.52)))
        prism(g,z,h,m,pts,.96,x,y)
        prism(g,z+h-.08,.13,st3,[(a*.96,b*.96) for a,b in pts],.92,x,y)
    def stone(e,worn=0,seed=1,H=9.6):
        q=random.Random(seed);g.box(0,0,-.2,e+.4,6.2,1.5,st2)
        rows=4;bh=(H-1.2)/rows
        if not worn:
            g.box(0,0,1.2,e,4.51,H-1.25,cond)
        for k in range(rows):
            n=max(2,round(e/3.6));off=(k%2)*.5
            for i in range(-1,n+1):
                a=max(-e/2,-e/2+(i+off)*e/n);b=min(e/2,-e/2+(i+1+off)*e/n)
                if b-a<.5 or worn and k>1 and q.random()<.42:continue
                blockstone((a+b)/2,0,1.2+k*bh,b-a-.1,5+q.uniform(-.32,.32),
                           bh-.19,q.choice((st1,st2,st3,st1)),q)
        if not worn:
            n=max(2,round(e/4.4))
            for i in range(n):
                blockstone(-e/2+(i+.5)*e/n,0,H,e/n-.06,5.72,.67,st2,q)
            for i in range(n):
                x=-e/2+(i+.5)*e/n
                for s in(-1,1):g.box(x,s*2.1,H+.7,e/n*.56,1.5,2,st1);g.box(x,s*2.1,H+2.7,e/n*.62,1.7,.35,st3)
        else:
            for i in range(5):ball(g,(q.random()-.5)*e,(3.6+q.random()*1.8)*(-1 if q.random()<.7 else 1),.5,.7+q.random()*.6,st1,q,6,4,.8,.3)
    def gate(e,isstone,op):
        start=len(g.v)
        X=e/2+.4
        for s in(-1,1):
            if isstone:
                g.box(s*X,0,-.2,6.6,7.6,1.8,st2);q=random.Random(5+s)
                for k in range(6):
                    for y in (-1,1):
                        blockstone(s*X+(k%2-.5)*.18,y*1.7,1.6+k*2.35,
                                   5.7,3.3,2.18,q.choice((st1,st3,st2)),q)
                for side in (-1,1):
                    g.box(s*X,side*3.44,8,.87,.27,3.85,gun)
                    g.box(s*X,side*3.51,11.85,1.74,.5,.44,st3)
                g.box(s*X,0,15.7,6.6,7.4,.8,st3)
                for a in(-1,1):
                    for b in(-1,1):g.box(s*X+a*2.1,b*2.4,16.5,1.9,2,2.2,st1)
            else:
                for a in(-1,1):
                    for b in (-1,1):
                        stake(s*X+a*1.5,b*1.6,15+a*.5,1.35,logl if a>0 else logd,random.Random(9*s+3*a+b))
                for z in(3.6,9,12.8):g.box(s*X,0,z,6.2,6.4,.75,rope if z==9 else logl)
        top=13.2 if isstone else 12.4
        if isstone:g.box(0,0,top,e-4,4.4,2.4,st1);g.box(0,0,top+2.4,e-3.6,5,.6,st3)
        else:g.box(0,0,top,e-3,2.6,1.7,logd);g.box(0,0,top+1.7,e-3,4.6,.5,logl)
        half=(e-5.4)/2 if e>9 else 2.2
        for s in(-1,1):
            base=g.M
            with local(g,s*half,0,0,rz=(-s*76 if op else 0)):
                n=4
                for i in range(n):g.box(-s*(i+.5)*half/n,0,.3,half/n-.12,1.1,top-.9,[logl,logd][i%2])
                for z in(2.2,8.6):g.box(-s*half/2,-.75,z,half-.2,.45,.9,gun);g.box(-s*half/2,.75,z,half-.2,.45,.9,gun)
                # Brace each leaf from the low hinge to the high latch.
                for side in (-1,1):
                    beam(g,(-s*.7,side*.63,2.6),(-s*(half-.7),side*.63,8.6),.44,cut)
                    for z in (2.2,8.6):
                        for f in (.12,.88):
                            g.cyl(-s*half*f,side*1.04-.12,z+.42,.25,.25,edge,axis='y',n=8)
                    g.cyl(-s*half*.8,side*1.02-.24,6,.55,.5,steel_,axis='y',n=10)
        # Bevel just the projecting foot of steep gates. With only 12 units
        # below the pivot, the original plinth spilled into the following row.
        limit=g.M.translation.y-11.3*SY
        for i in range(start,len(g.v)):
            x,y,z=g.v[i]
            if y<limit and z<.5:
                g.v[i]=(x,limit,z)
    for i in range(N):
        a=i*pi/N
        e=put(i,0,a);timber(e,0,i+1);e=put(i,1,a);stone(e,0,i+1);e=put(i,2,a);timber(e,1,i+1);e=put(i,3,a);stone(e,1,i+1)
    for i in range(12):
        for j,(r,k) in enumerate(((4,0),(5,1))):
            for op in(0,1):e=put(i+12*op,r,i*pi/12)*20/LEN;gate(e,k,op)
    put(0,6)
    for x,y in ((-.9,-.6),(.9,.6)):
        stake(x,y,13,1.5,logl if x>0 else logd,random.Random(x))
    for z in (3,8):
        prism(g,z,.8,rope,octo(4.8,4.3,.9))
    put(1,6)
    q=random.Random(18)
    blockstone(0,0,-.2,7.4,7.4,1.8,st2,q)
    for k in range(5):
        blockstone((k%2-.5)*.2,0,1.6+k*2.3,6.2,6.2,2.15,(st1,st3,st2)[k%3],q)
    blockstone(0,0,13.1,7.2,7.2,.7,st3,q)
    for x in (-1,1):
        for y in (-1,1):
            blockstone(x*2.3,y*2.3,13.8,2,2,2,st1,q)
    for c,m in((2,blue),(3,red)):put(c,6);g.cyl(0,0,0,.35,11,steel_,.25,8);[g.box(1.2+k*1.7,0,6.6+k*.35,1.75,.35,3.9-k*.7,m) for k in range(4)]
    g.make('b',.07);camera(N*cw/2,3.5*ch,N*cw,7*ch,K,'walls.png',True)
# ---------------------------------------------------------------- resource buildings for base/build.webp, closer to their real counterparts
stub=mat('c9b27a',.95,vary=.25,scale=1.2);orem=mat('7a5a46',.9,vary=.45,scale=1.4);chips=mat('c99a5e',.95,vary=.3,scale=1.1);rust=mat('8a5236',.75,.2,.3);lifeb=mat('e8702a',.6,vary=.08)
def grainbin(g,x,y,z,r,h,team=None):
    'A corrugated steel grain bin with a cone roof and a ring of stiffeners.'
    g.cyl(x,y,z,r+.45,.8,cond,n=26);g.cyl(x,y,z+.8,r,h,steel_,n=30)
    for i in range(int(h/1.05)):g.cyl(x,y,z+1.25+i*1.05,r+.07,.2,edge,n=30)
    if team:g.cyl(x,y,z+.8+h*.84,r+.12,.55,team,n=30)
    g.cyl(x,y,z+.8+h,r+.4,r*.55,steel_,.95,30);g.cyl(x,y,z+.8+h+r*.55,1,.55,edge,n=12)
    for i in range(int(h/1.3)):g.box(x+r*.74,y-r*.7,z+1.4+i*1.3,1,.3,.2,gun)
    for i in range(10):
        with local(g,x,y,z+.8,rz=i*36):
            g.box(r+.08,0,0,.2,.22,h,frame)
            beam(g,(r,0,h+.18),(.85,0,h+r*.55),.08,edge)

def tyres(g,y,r,outer,width):
    # Keep the original wheel tracks. Raised lugs and inset metal hubs.
    for side in (-1,1):
        with local(g,0,y,r,rz=0 if side==1 else 180):
            g.cyl(outer-width,0,0,r,width,rubber,axis='x',n=20)
            g.cyl(outer-.05,0,0,r*.65,.14,gun,axis='x')
            g.cyl(outer+.08,0,0,r*.49,.12,edge,axis='x')
            g.cyl(outer+.19,0,0,r*.24,.17,steel_,axis='x')
            for angle in range(0,360,30):
                with local(g,0,0,0,rx=angle):
                    g.box(outer-width/2,0,r-.08,width,.26,.17,black)

def cab(g,y,z,h,roof):
    g.box(0,y,z,2.47,2.48,h,glas,.91)
    for x in (-1.18,1.18):
        for v in (-1.18,1.18):
            beam(g,(x,y+v,z),(x*.92,y+v*.92,z+h),.13,gun)
    g.box(0,y,z+h,2.94,3,.34,roof)
    for x in (-.98,.98):
        g.box(x,y-1.49,z+h-.23,.45,.26,.28,conl)
    g.cyl(.91,y+.84,z+h+.34,.23,.34,warn,n=8)

def tractor(g,x,y,z,rz,team):
    with local(g,x,y,z,rz=rz):
        tyres(g,1.8,2.1,2.65,1.1)
        tyres(g,-3,1.25,2.25,.8)
        g.box(0,-1.6,1.4,2.2,4.6,2,olive,.92)
        g.box(0,-1.6,3.35,2.18,4.6,.31,team)
        g.box(0,-3.94,1.7,1.8,.22,1.47,gun)
        g.box(0,-4.26,1.2,2.58,.72,.5,slated)
        for side in (-1,1):
            g.box(side*2,1.8,4.27,1.39,2.95,.3,olive)
            g.box(side*.78,-4.12,2.95,.44,.22,.36,conl)
        cab(g,1.3,2.63,2.85,team)
        g.cyl(.78,-1.59,3.4,.2,2.46,black,n=8)

def loader(g,x,y,z,rz,team,k=1):
    'Articulated loader with a hydraulic grapple and three cut logs.'
    with local(g,x,y,z,rz=rz,k=k):
        for y0 in (-2.3,2.5):
            tyres(g,y0,1.45,2.6,1)
        g.box(0,.4,1.2,3.1,7.8,1.9,slated)
        g.box(0,2.6,3.1,3,2.8,1.8,yel)
        g.box(0,.4,2.95,3.25,7.9,.35,team)
        cab(g,-.3,3.1,2.7,yel)
        for i in range(4):
            g.box(0,1.93+i*.48,4.89,2.34,.25,.09,gun)
        for s in (-1,1):
            beam(g,(s*1.1,-1.4,3.2),(s*1.1,-6,2.6),.36,yel)
            beam(g,(s*1.1,-2,2),(s*1.1,-5.7,2.55),.22,steel_)
            beam(g,(s*1.25,-6,1.6),(s*1.25,-8.1,1.6),.26,gun)
            beam(g,(s*1.25,-6,2.1),(s*1.25,-6.5,4.26),.27,gun)
            beam(g,(s*1.25,-6.5,4.26),(s*1.25,-7.95,3.16),.27,gun)
        g.box(0,-6,1.5,3.6,.7,1.5,gun)
        for u,v in ((-.6,0),(.6,0),(0,1.04)):
            g.cyl(-4.5,-7.18+u,2.25+v,.59,9,logs,axis='x',n=10)
            g.cyl(4.48,-7.18+u,2.25+v,.47,.08,stub,axis='x',n=10)

def headframe(g,x,y,z,h,team):
    'A steel headframe: two legs, raking back-legs and twin sheave wheels.'
    for s in(-3.4,3.4):
        for e in(-1.1,1.1):beam(g,(x+s,y+e,z),(x+s*.5,y+e*.7,z+h),.42,slate_)
        beam(g,(x+s,y+13,z-1),(x+s*.5,y+1,z+h-.6),.6,slate_)
        for f in(.2,.4,.6,.8):
            beam(g,(x+s*(1-.5*f),y-1.1,z+h*f),(x+s*(1-.5*f),y+1.1,z+h*f),.22,edge);beam(g,(x+s*(1-.5*f),y+1.1,z+h*f),(x+s*(1-.5*f),y+13-12*f,z-1+(h+.4)*f),.22,edge)
            beam(g,(x+s*(1-.5*f),y-1.1,z+h*f),(x+s*(1-.5*(f+.2)),y+1.1*.7,z+h*(f+.2)),.16,edge)
    for f in(.2,.4,.6,.8,.98):beam(g,(x-3.4*(1-.5*f),y-1.1,z+h*f),(x+3.4*(1-.5*f),y-1.1,z+h*f),.28,edge)
    g.box(x,y+.3,z+h-.2,5.4,5,.8,slated)
    for u in(-1,1):
        g.cyl(x+u-.3,y,z+h+3.4,3.6,.6,team,axis='x',n=28);g.cyl(x+u-.36,y,z+h+3.4,2.8,.75,black,axis='x',n=28);g.cyl(x+u-.5,y,z+h+3.4,.7,1.05,steel_,axis='x',n=10)
        for i in range(8):a=i*pi/4;beam(g,(x+u+.42,y,z+h+3.4),(x+u+.42,y+2.9*cos(a),z+h+3.4+2.9*sin(a)),.15,edge)
    g.cyl(x-2.2,y,z+h+3.4,.54,4.4,steel_,axis='x')
    gantry(g,x,y-2.6,z+h-.2,6)
    for k in range(5):
        f=k/5
        u=(-1)**k*3.4
        beam(g,(x+u*(1-.5*f),y-1,z+h*f),(x-u*(.9-.5*f),y-1,z+h*(f+.2)),.25,frame)
    for u in (-1,1):
        beam(g,(x+u,y-3.55,z+h+3.4),(x+u,y-2.25,z+5),.15,gun)

def farm2(g,team,go):
    go(0,2,45);g.box(0,0,.05,40,40,.55,soil);q=random.Random(3)
    for i in range(18):
        u=-18.7+i*2.2
        if i in(6,12):continue                                # tram lines
        if i>=15:
            g.box(u,0,.55,1.9,38.6,.45,stub)                  # harvested strip
            continue
        for j in range(24):
            h=2.5+q.random()*.9;g.box(u+q.uniform(-.15,.15),-18.6+j*1.62,.45,1.95,1.5,h,hay,.7)
            if q.random()<.25:g.box(u,-18.6+j*1.62,.45+h,.8,.7,.6,goldm,.3)
    # The harvester leaves wheel marks and a row of bound bales clear of the tractor.
    for u in (13.5,18):
        g.box(u,0,1,.68,38.4,.06,wdl)
    for v in (-15,7,14):
        g.cyl(13.91,v,2.55,1.61,3.7,hay,axis='x',n=20)
        g.cyl(17.58,v,2.55,1.29,.11,stub,axis='x',n=18)
        for u in (14.6,16.7):
            g.cyl(u,v,2.55,1.65,.23,wdl,axis='x',n=20)
    with local(g,15.7,-4.2,1,k=2.0):
        tractor(g,0,0,0,0,team)
    go(0,-15.5,45,.8);slab(g,24,19,3,.6);g.box(-4,0,1.2,12,11,7,brk);g.box(-4,0,1.2,12.6,11.6,1.4,stnd);panes(g,-4,0,2.2,12,11,5.6,4,5,1.8,2.6,6);pitched(g,-4,0,8.2,12,11,5.4,brk)
    grainbin(g,6.6,-3.2,1,3.1,9,team);grainbin(g,7.6,4.2,1,2.6,7.5,None)
    lattice(g,9.8,.4,1,1.6,17,.8,steel_,5,.2);beam(g,(9.8,.4,17.5),(6.6,-3.2,13.8),.22,steel_);beam(g,(9.8,.4,17.5),(7.6,4.2,12),.22,steel_);flag(g,-10.5,-7,1,16,team,7)
    g.box(9.8,.4,17.6,2.6,2.5,1.8,slated)
    ladder(g,9.8,-.66,1,16)

def camp2(g,team,go):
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
    heap(g,20.3,.2,1,3.9,5.4,chips,4,40);chute(g,(12,3.5,4),(18.6,1,8.2),1.6)
    for x in (-8.3,0,8.3):
        for side in (-1,1):
            beam(g,(x,-2,7),(x+side*3,-2,10.9),.34,wdl)
    # Roller table under the eaves, steel straps round the sawn bundles.
    for i in range(8):
        g.cyl(-6+i*1.7,-2.7,3.51,.53,3,steel_,axis='y',n=10)
    for x,y,h in ((7,-11,4.05),(14,-11,5.4),(14,-4.5,5.4)):
        for u in (-1.74,1.74):
            g.box(x+u,y,1,.34,5.17,h+.2,gun)
    loader(g,-.8,-11.5,1.08,-90,team,1.9)
def mine2(g,team,go):
    slab(g,46,34,5,.6)
    g.box(-1,7,1,22,14,12,con);g.box(-1,-.2,1,11,1,9.6,slate_);g.box(-1,-.8,1,8,1,8.2,black);[g.box(-1+x,-1.2,8.2,1.2,.5,.6,amber) for x in(-3,3)]
    for i in range(3):g.box(-9.5+i*8.5,7,13,1.1,14.6,.9,slated)
    flat(g,-1,7,13,22,14,team)
    for x in (-8,6):
        for j in range(2):
            g.box(x,-.19,4.2+j*4,3.6,.5,2.6,glasd)
            g.box(x,-.52,4+j*4,4,.38,.37,edge)
            g.box(x,-.5,4.2+j*4,.27,.26,2.6,frame)
    for x in (-6,3):
        vent(g,x,8,14.9,1.45)
    for x in (-3,1):
        g.box(x,-5.5,1,1,9.8,.35,steel_)
    headframe(g,15.5,-3,1,34,team)
    g.box(15.5,-3,1,6,5,7,cond);g.box(15.5,-5.6,1.4,3.6,.4,4.6,black);beam(g,(14.5,-3,39.8),(9,7,13.6),.13,black);beam(g,(16.5,-3,39.8),(9.5,9,13.6),.13,black)
    for y in(-13.2,-10.4):g.box(0,y,1,44,.6,.7,steel_)
    for i in range(14):g.box(-21+i*3.2,-11.8,.8,.9,4.6,.35,wd)
    q=random.Random(5)
    for i in range(3):
        x=-14+i*9.5
        g.box(x,-11.8,1.98,8.52,4.52,.91,gun)
        g.box(x,-11.8,2.84,6.21,4.16,3.27,rust,1.29)
        g.box(x,-11.8,5.98,8.23,5.55,.47,team if i==1 else edge)
        if i<2:
            g.box(x+4.75,-11.8,2,1.3,.76,.6,steel_)
        for j in range(13):
            ball(g,x-2.9+q.random()*5.8,-13+q.random()*2.4,6+q.random()*.94,
                 1.08,[orem,cond,copper][j%3],q,6,4,.8,.3)
        for u in (-2.45,2.45):
            g.cyl(x+u,-14.72,2.65,1.06,.75,black,axis='y',n=14)
            g.cyl(x+u,-14.84,2.65,.52,.24,steel_,axis='y',n=12)
        for u in (-3,0,3):
            beam(g,(x+u*.8,-14,2.9),(x+u,-14.62,6.16),.22,slated)
    heap(g,20,-8.6,1,3.6,4.6,orem,9,40)
def pumphead(g):
    'The horse head: its face is an arc round the bearing, so the rod hangs straight.'
    R=12.6;A=[-.33+i*.08 for i in range(9)];P=[]
    for y in(-1,1):P+=[(R*cos(a),y,R*sin(a)) for a in A]+[(9.6,y,R*sin(A[-1])*.85),(9.6,y,R*sin(A[0])*.7)]
    n=len(A)+2;g.add(P,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],slate_)
def well2(g,team,go):
    slab(g,34,26,4,.5);g.box(-2,0,.8,22,7,1.2,cond)
    for s in(-1,1):
        beam(g,(-4.2,s*2.4,2),(0,s*.6,15),.5,slate_);beam(g,(3.8,s*2.4,2),(0,s*.6,15),.5,slate_);beam(g,(-2.4,s*1.7,8),(2.1,s*1.7,8),.3,edge)
    g.box(0,0,14.4,2.2,2.6,1.4,gun)
    with local(g,0,0,16.2,ry=-8):
        g.box(-.5,0,-.7,22.6,1.3,1.9,slate_)
        g.box(-.5,0,.84,22.6,1.68,.44,team)
        g.box(-.5,0,-.8,22.6,1.66,.31,edge)
        pumphead(g)
        g.box(-11.2,0,-1.6,1.1,4.6,1,gun)
        g.cyl(0,-1.36,0,.87,2.72,steel_,axis='y')
        g.cyl(0,-1.52,0,.43,.24,gun,axis='y')
        for side in (-1,1):
            g.cyl(10.84,side*1.05-.12,0,1.1,.24,frame,axis='y')
            g.cyl(10.84,side*1.2-.11,0,.67,.22,slated,axis='y')
    for s in(-1,1):beam(g,(-11,s*2.1,13.6),(-10.45,s*2.5,6.75),.36,steel_)
    g.box(-10.5,0,2,4.4,3.4,4.2,gun)
    for s in(-1,1):
        with local(g,-11.4,s*2.5,6.2,ry=-30):g.box(-1,0,-.8,5.4,.7,1.6,slated);g.cyl(-3.4,-.53,0,2.04,1.06,slated,axis='y',n=22)
    g.box(-15.4,0,2,3,2.4,2.5,steel_);g.box(-13.4,-1.6,2.2,3.8,.6,2.4,yel)
    for s in (-.54,.54):
        beam(g,(12.41,s,16),(11.55,s*.86,6.8),.14,gun)
    g.cyl(-11.4,-3.3,6.2,.85,6.6,frame,axis='y')
    g.cyl(-11.4,-3.52,6.2,.39,.3,gun,axis='y')
    for x in (-16.4,-15.7,-15,-14.3):
        g.box(x,0,4.44,.28,2.48,.23,gun)
    g.box(11.55,0,6.6,.5,1.4,.35,gun);beam(g,(11.55,0,6.8),(11.55,0,3),.16,steel_)
    g.cyl(11.55,0,1,1.4,1.4,steel_,n=14);g.cyl(11.55,0,2.4,.7,1.2,gun,n=10);g.box(11.55,0,2.8,3.2,.5,.5,team);g.cyl(13.1,0,2.5,.45,.7,goldm,axis='x',n=8)
    tank(g,-11,9,1,3.8,8.5,team);tank(g,-2.4,10,1,3.3,7,None);g.cyl(5,9.5,1,1.3,6,steel_,.9,14);g.dome(5,9.5,7,1.3,steel_,.8,14,4)
    beam(g,(12,1.5,1.7),(12,10,1.7),.35,steel_);beam(g,(12,10,1.7),(6,10,1.7),.35,steel_);beam(g,(4,10,1.7),(-.5,10,1.7),.35,steel_)
    g.box(11.5,-8,1,5,4.5,4.4,conl);flat(g,11.5,-8,5.2,5,4.5,None,.7);fence(g,15.2,-11.5,15.2,11,1)
    for x,y,z in ((-11,9,10.78),(-2.4,10,9.28)):
        g.cyl(x,y,z,.88,.4,gun,n=14)
        g.cyl(x,y,z+.4,.94,.2,edge,n=14)
    for x in (-10,-6,-2,2):
        g.box(x,-7.6,1,1.3,1.4,1.1,cond)
    for y in (-8,-7.2):
        beam(g,(-11,y,2.15),(5,y,2.15),.29,steel_)
        beam(g,(5,y,2.15),(5,7.5,2.15),.29,steel_)
    g.box(11.5,-10.35,1,2.5,.32,3.66,slated)
    for i in range(4):
        g.box(14,-8,2+i*.56,.33,2.66,.3,gun)

def rig2(g,team,go):
    # Neutral cargo, with the national bands confined to deck and helipad.
    rig(g,slate_,go)
    g.box(0,-16.68,12,34,.43,1.1,team)
    g.box(20.68,0,12,.43,26,1.1,team)
    g.cyl(11.5,8.5,25.73,6.3,.1,team,n=30)
    g.box(-2,3,45.4,4.15,4.15,.75,team)
    # Crane backstay, hook block, main winch and operator's cab.
    g.box(16.5,-11,16,3.25,3.25,5.5,slate_)
    g.box(16.5,-11,19.3,3.45,3.45,1.6,glas)
    g.box(16.5,-11,21,3.8,3.8,.45,edge)
    beam(g,(16.5,-9,21),(17,-9,29),.29,gun)
    beam(g,(17,-9,29),(4,-14,33),.16,steel_)
    g.box(5,-13.8,21.7,.86,.8,1.32,yel)
    # Flare support and travelling-block platform.
    beam(g,(-18,14,17),(-30,20,31),.36,slated)
    for i in range(5):
        a=i/5
        beam(g,(-18-12*a,14+6*a,14+17*a),(-20.4-12*a,15.2+6*a,19.8+14*a),.17,edge)
    gantry(g,-2,-.93,31,8.4)
    ladder(g,-4.2,-1,18,13)
    for i in range(5):
        g.cyl(-10,-13.7+i*.92,15.26,.43,10.8,steel_,axis='x',n=10)
    for x in (-15,15):
        for y in (-12,12):
            g.cyl(x,y,8,2.8,1.46,slate_,n=18)
            g.cyl(x,y,10.5,3.3,1.2,frame,n=18)
    for x in(-12,2):                                           # lifeboats on davits
        with local(g,x,-16.8,17.6):g.box(0,0,0,5.6,2.3,1.6,lifeb,.82);g.box(0,0,1.5,4.2,1.8,.6,lifeb,.8);[beam(g,(u,.4,4.2),(u,.4,1.8),.12,steel_) for u in(-2.2,2.2)];[g.box(u,.6,4.1,.4,1.8,.4,steel_) for u in(-2.2,2.2)]
        g.box(x,-17.92,18.93,3.2,.3,.61,wind)
        for u in (-1.55,1.55):
            g.box(x+u,-16.8,19.57,.34,1.65,.25,conl)

def floater(g,x,y,z,r,h,team):
    'A floating-roof tank: low and wide, with a wind girder and a stair.'
    # An open shell leaves the deck visible below the rim. Solid cylinders
    # at the wind girders would cap the entire tank.
    g.cyl(x,y,z,r,h-1.1,wht,n=40)
    g.cyl(x,y,z+h-1.1,r,.21,slated,n=40)
    g.cyl(x,y,z+h-.92,r-.61,.24,conl,n=40)
    g.cyl(x,y,z+h-.7,1.07,.29,frame,n=16)
    if team:
        g.cyl(x,y,z+h*.48,r+.09,.76,team,n=40)
    for i in range(40):
        with local(g,x,y,z+h,rz=9*i):
            g.box(r-.18,0,-1.17,.38,r*.16,1.17,wht)
            g.box(r-.15,0,-.15,.61,r*.16,.35,edge)
            g.box(r,0,-1.35,.82,r*.17,.25,frame)
    # Stair wraps the near side. A rolling ladder reaches the floating deck.
    for i in range(12):
        with local(g,x,y,z,rz=-107+i*7):
            rise=(i+1)*h/12
            g.box(r+.68,0,rise-.22,1.46,1.06,.22,slated)
            if i%2==0:
                g.box(r+1.3,0,rise,.18,.18,1.58,steel_)
            beam(g,(r+1.3,-.53,rise+1.2),(r+1.3,.54,rise+1.78),.13,steel_)
    for y0 in (-.56,.56):
        beam(g,(x+1.15,y+y0,z+h-.52),(x+r,y+y0,z+h+.42),.16,steel_)
    for i in range(6):
        g.box(x+1.6+i,y,z+h-.46+i*.16,.18,1.34,.16,gun)

def refinery2(g,team,go):
    slab(g,50,40,6,.7)
    floater(g,-15,9,1,7,6.5,team);floater(g,-15,-7,1,7,6.5,None)
    for x,y,r,h in ((1,11,2.6,33),(8.6,11.5,2.1,26),(2,1,2.4,22)):
        g.cyl(x,y,1,r+.7,2,cond,n=18);g.cyl(x,y,2,r,h,steel_,n=22);g.dome(x,y,h+2,r,steel_,.8,22,5)
        for f in(.28,.55,.82):g.cyl(x,y,2+h*f,r+.9,.4,slated,n=22);g.cyl(x,y,2.6+h*f,r+.15,1,team if f>.8 else edge,n=22)
        # Overhead vapour line with a return down the outer face.
        top=h+2+r*.8
        for a,b in (((0,top-.25),(0,top+1.2)),((0,top+1.2),(r+1.37,top+1.2)),
                    ((r+1.37,top+1.2),(r+1.37,2))):
            beam(g,(x+a[0],y,a[1]),(x+b[0],y,b[1]),.38,pipe,10)
        with local(g,x,y,2,rz=31):
            ladder(g,0,-r-.63,0,h*.88)
        for f in (.28,.55,.82):
            for j in range(8):
                with local(g,x,y,2+h*f,rz=j*45):
                    g.box(r+.72,0,.22,.18,.18,1.19,edge)
                    beam(g,(r+.72,0,1.41),((r+.72)*.707,(r+.72)*.707,1.41),.1,edge)
    for z,y0,y1 in((8,-8,12),(13,-4,12)):
        for a in(0,1.4):beam(g,(5.4+a,y0,z),(5.4+a,y1,z),.5,[steel_,copper][z>9],10);beam(g,(-9,6+a,z),(16,6+a,z),.5,[steel_,copper][z>9],10)
    for y in(-7,-1,5):g.box(6,y,1.2,.8,.8,13,slate_)
    g.box(15,-9.5,1.2,13,11,8,conl);panes(g,15,-9.5,1.4,13,11,7,3.2,6.6,2,3.2,7);flat(g,15,-9.5,9.2,13,11,team);vent(g,13,-8,11.2,1.1);vent(g,17.4,-11,11.2,1.1)
    g.box(1,-12,1.2,8,6,8,slate_);g.box(1,-12,9.2,8.6,6.6,.6,edge);stack(g,3,-12,9.8,.9,11,None,steel_)    # fired heater
    for i in range(3):g.box(-2.2+i*2.6,-15.15,2.4,1.4,.3,1.2,hot)
    ball(g,15.5,3.4,6.8,4.4,wht,None,20,12,1,.0);[beam(g,(15.5+3.4*cos(a),3.4+3.4*sin(a),1),(15.5+3.4*cos(a),3.4+3.4*sin(a),6.4),.4,steel_) for a in np.arange(0,6.28,1.047)];g.cyl(15.5,3.4,6.3,4.5,.8,team,n=24)
    lattice(g,19.5,12,1,2.4,34,.45,steel_,8,.2);g.cyl(19.5,12,1,.55,36,steel_,.45,10);ball(g,19.5,12,38,1.7,hot,None,10,6,1.4)
    for x in (-7,-2,12):
        for y in (5.4,8):
            g.box(x,y,1,.46,.46,12.2,slate_)
        for z in (7.3,12.3):
            g.box(x,6.7,z,.59,3.47,.36,edge)
    for i in range(4):
        g.box(1,-15.17,4.1+i*1.16,7.76,.44,.24,frame)
    gantry(g,1,-15.8,8.9,8.35)
    ladder(g,-3.31,-15.64,1.2,8)
    for k in (14,18):
        g.cyl(3,-12,k,1,.37,gun,n=16)

NEW=dict(farm=farm2,camp=camp2,mine=mine2,well=well2,rig=rig2,refinery=refinery2)
if what=='build':
    ONLY=ARGV[5].split(",") if len(ARGV)>5 else list(NEW);OLD=len(ARGV)>6
    catcher();g=Mesh();cw=112;SIZE=dict(barracks=.93,plant=.92,factory=.92,silo=.93,market=.94,univ=.95,refinery=.95,space=.97)
    for i,k in enumerate(BUILD):
        if k not in ONLY:continue
        for t,c in enumerate(('1189ff','ff4829')):
            px,py=(i%12)*cw+cw/2,(i//12*2+t)*cw+74
            def go(dx,dy,yw=0,s=1,z=0):at(g,px+dx,py+dy,yw,s*SIZE.get(k,1),z)
            go(0,0,-32);random.seed(i);(MODEL[k] if OLD else NEW.get(k,MODEL[k]))(g,solid(c,.5),go)
    g.make('b',.13);camera(6*cw,2*cw,12*cw,4*cw,K,'build.png',True)
