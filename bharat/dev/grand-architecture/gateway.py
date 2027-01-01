"""Original early-medieval Sindh-inspired civic gateway, using the existing game render camera."""
from pathlib import Path
import sys, math, random, os
P=Path(os.environ.get('GATEWAY_OUTPUT_DIR',Path(__file__).resolve().parent));P.mkdir(parents=True,exist_ok=True)
helper=Path(os.environ.get('SINGULARITY_CAMERA_HELPER',Path(__file__).resolve().parents[3]/'little-front-v7/art/render.py'))
src=helper.read_text()
sys.argv=['gateway','armour',str(P),'24']
exec(src.split('def windows(')[0])
exec('def camera('+src.split('def camera(')[1].split('# ===')[0])
C.max_bounces=2; C.diffuse_bounces=1; C.glossy_bounces=1; C.samples=24
C.adaptive_min_samples=8; C.use_denoising=False; L.angle=.145; L.energy=4.2; bg.inputs[1].default_value=.8
S.render.threads_mode='FIXED';S.render.threads=2
R=random.Random(711)
g=Mesh()
# Restrained pale weathered sandstone and shadowed masonry. Original geometry only.
pal=[mat(v,.86,vary=.17,scale=.72) for v in ['b6a17d','bfab87','c7b48f','d0be99','c5af87','bda780','cbb994']]
ledge=mat('d6c5a0',.83,vary=.17,scale=.6)
edge=mat('aa9470',.89,vary=.21,scale=.85)
mortar=mat('837058',.92,vary=.18)
floor_m=[mat(v,.92,vary=.20,scale=1.15) for v in ['a18c6a','b19b75','bca989','9a8464','c4b18e']]
carved=mat('d6c4a0',.86,vary=.13,scale=.95)
shade=mat('756449',.92,vary=.17)
wood=mat('63472f',.86,vary=.24,scale=1.7)
brass=mat('a77e42',.53,.58,.15,scale=.9)
trim=mat('446b83',.82,vary=.12)
def box(x,y,z,w,d,h,m,top=1):g.box(x,y,z,w,d,h,m,top)
def blockwall(x,y,z,w,d,h):
    # Solid core with a very thin staggered ashlar facing; natural stone colours, not bright stripes.
    box(x,y,z,w,d,h,pal[2])
    course=3.35
    for row in range(math.ceil(h/course)):
        hh=min(course-.10,h-row*course-.03)
        if hh<.1:continue
        zz=z+row*course+.05
        for axis,span,c in [('x',w,y),('y',d,x)]:
            left=-span/2;end=span/2;v=left
            while v<end-.14:
                length=min(end-v,R.uniform(3.8,6.4) if v!=left else R.uniform(2.5,4.8));p=v+length/2
                mm=R.choice(pal);dv=R.uniform(.10,.28)
                if axis=='x':
                    for sg in [-1,1]: box(x+p,y+sg*(d/2+dv*.44),zz,max(.1,length-.12),dv,hh,mm)
                else:
                    for sg in [-1,1]: box(x+sg*(w/2+dv*.44),y+p,zz,dv,max(.1,length-.12),hh,mm)
                v+=length
def cornice(x,y,z,w,d):
    box(x,y,z,w+.7,d+.7,.45,edge)
    box(x,y,z+.45,w+1.7,d+1.7,.70,ledge)
    box(x,y,z+1.15,w+2.5,d+2.5,.48,carved)
def pillar(x,y,z,h,k=1):
    # Trabeate civic colonnade: square foot, octagonal shaft, carved capital.
    for dz,w,hh,m in [(0,2.5,.65,edge),(.65,2.1,.55,ledge),(1.20,1.7,.65,carved)]:
        box(x,y,z+dz*k,w*k,w*k,hh*k,m)
    g.cyl(x,y,z+1.85*k,.75*k,max(.4,h-3.5*k),pal[3],.64*k,n=8)
    for zz,sz,hh,m in [(h-1.7*k,1.9,.65,carved),(h-1.05*k,2.35,.65,ledge),(h-.4*k,2.7,.4,edge)]:
        box(x,y,z+zz,sz*k,sz*k,hh*k,m)
def roof(x,y,z,w,d,h):
    # Broad overhanging stone eaves, tiered low pyramidal pavilion roof.
    box(x,y,z,w+2.8,d+2.8,.85,edge)
    box(x,y,z+.85,w+2,d+2,.85,ledge)
    for i in range(5):
        k=1-i*.16
        box(x,y,z+1.7+i*h/5,w*k,d*k,h/5, pal[4 if i%2 else 2], .87)
        if i<4:box(x,y,z+1.7+(i+1)*h/5-.24,w*k+.32,d*k+.32,.35,carved)
    box(x,y,z+1.7+h,w*.22,d*.22,.7,ledge)
    g.cyl(x,y,z+2.4+h,.7,1.45,brass,.35,10)
def pavilion(x,y,z,w,d,h,large=False):
    cornice(x,y,z,w,d)
    base=z+1.65;cols=4 if large else 2
    for iy in (-1,1):
        for i in range(cols):
            u=x+(i/(cols-1)-.5)*(w-4)
            pillar(u,y+iy*(d/2-1.5),base,h,1.15 if large else .84)
    # Inset rear wall is half-height; the front and side bays are genuinely open.
    blockwall(x,y+d/2-.8,base,w-3,1.4,h*.43)
    for side in (-1,1):box(x+side*(w/2-1.3),y,base,w*.06,d-3,.75,ledge)
    box(x,y,base+h,w,d,.8,edge);roof(x,y,base+h+.8,w,d,7.3 if large else 4.6)
def crenels(x,y,z,w,d):
    # Square solid stone parapets with evenly spaced recesses, no modern steel.
    for sg in (-1,1):
        box(x,y+sg*(d/2-.6),z,w,1.2,1.45,edge)
        box(x+sg*(w/2-.6),y,z,1.2,d,1.45,edge)
        for p in range(max(2,int(w/4.7))):
            xx=x-w/2+1.5+p*(w-3)/max(1,int(w/4.7)-1)
            box(xx,y+sg*(d/2-.6),z+1.4,2.15,1.35,2.15,carved)
        for p in range(1,max(2,int(d/4.7))-1):
            yy=y-d/2+1.5+p*(d-3)/max(1,int(d/4.7)-1)
            box(x+sg*(w/2-.6),yy,z+1.4,1.35,2.15,2.15,carved)
def rosette(x,y,z,rad,m=carved):
    # Small geometric carved stone medallion, no copied iconography.
    points=[]
    for i in range(16):
        a=i*math.tau/16;r=rad if i%2==0 else rad*.50
        points.append((x+math.cos(a)*r,y,z+math.sin(a)*r))
    g.add(points,[tuple(reversed(range(16)))],m)
    g.cyl(x,y-.04,z,rad*.22,.22,brass,n=10,axis='y')
# Base/causeway: 100×70 ground lot; all anchor coordinates unchanged.
box(0,0,0,100,69,.65,edge,.985);box(0,0,.65,97,66,.55,pal[1])
for ix in range(18):
 for iy in range(12):
    x=-44.8+ix*5.28;y=-29.5+iy*5.3
    box(x,y,1.20,5.18,5.15,.19,R.choice(floor_m))
# A broad paved processional entrance projects only slightly over the stepped plinth.
for i in range(3): box(0,-35-i*1.7,.30-i*.08,23+i*2,4.2,.8-i*.18,ledge)
# Low lateral enclosure defines a courtyard, preserving the open entrance.
for sg in (-1,1):
  blockwall(sg*46,10,1.4,4.7,45,12)
  cornice(sg*46,10,13.4,4.7,45)
  for i in range(8): box(sg*46,-11+i*5.9,15,5.1,2.8,1.7,carved)
# The two massive bastions, set at front edge of courtyard.
for sg in (-1,1):
 x=sg*34;y=-12;w=25;d=25
 box(x,y,1.4,w+3,d+3,2.5,edge,.92)
 box(x,y,3.9,w+1,d+1,1.1,ledge)
 blockwall(x,y,5,w,d,26)
 # Corner bands, cornice and decorative carved vertical panels.
 for dx in (-1,1):
    box(x+dx*(w/2-.6),y-d/2-.34,5,1.45,.65,25,ledge)
 for yy in (-1,1):
    box(x+sg*(w/2+.2),y+yy*(d/2-.8),5,.65,1.45,25,ledge)
 for z in (12.4,22.7):cornice(x,y,z,w,d)
 # Shadowed vertical niche panels on the front of each tower. Flat corbel heads, not later arches.
 for j in (-1,0,1):
    a=x+j*6.1;front=y-d/2-.2
    box(a,front,16,2.1,.3,5.2,shade)
    box(a,front-.13,16,3.0,.22,.55,ledge);box(a,front-.14,21.0,3.3,.3,.68,carved)
    box(a,front-.18,21.7,2.2,.22,.46,carved)
    rosette(a,front-.45,25.4,.85)
 cornice(x,y,31,w,d);crenels(x,y,32.65,w+1,d+1)
 pavilion(x,y+2,33.2,13.4,12.5,7.6)
# Real open central passage, bounded by tall jambs and layered stone corbels.
for sg in (-1,1):
 x=sg*18
 blockwall(x,-12,1.4,12,23,18.9)
 box(x,-24,1.4,13.2,1.8,2.0,ledge)
 # Relief pilasters framing the gateway.
 pillar(sg*12.5,-24.5,2.0,19.0,1.4)
 box(sg*24,-24.0,5,2.3,2,15.2,carved)
 # Successive lintel corbels create a stepped top without closing the passage.
 for i in range(4):
    inner=10.5-i*2.25;outer=24
    blockwall(sg*(inner+outer)/2,-12,20.0+i*1.65,outer-inner,23,1.65)
 for z in (8,14.4):
    box(x,-24.7,z,12.6,1.35,.64,carved)
blockwall(0,-12,26.6,48,23,4.1)
cornice(0,-12,30.7,49,24)
# A continuous decorative frieze with geometric carved panels.
for i in range(15):
 x=-21+i*3
 rosette(x,-24.7,29.0,.74)
box(0,-24.4,27.0,45,1.2,.56,brass)
# Grand central hall: a generous, genuinely open pillared pavilion above the passage.
pavilion(0,-10.5,32.4,29,20,13.0,True)
# Twin low side balconies, stone balustrades and carved squares.
for sg in (-1,1):
 x=sg*21
 box(x,-25,32.25,9,4.5,.75,edge)
 for j in range(4):pillar(x-3+j*2,-26.7,33,.0+2.3,.43)
 box(x,-26.7,35.3,8.8,1.1,.5,ledge)
# Rear low courtyard wall with small central gap, no sealed doorway.
for sg in (-1,1):blockwall(sg*27,30,1.4,34,4.3,8.8);cornice(sg*27,30,10.2,34,4.3)
# Restrained wind-touched team pennants and aged brass lamps on either side of the entrance.
for sg in (-1,1):
 u=sg*11.0;y=-26.4
 box(u,y,12.1,1.6,1.5,.34,brass);g.cyl(u,y,12.5,.59,1.3,brass,.42,10)
 g.cyl(sg*34,-9,51.7,.18,6.4,brass,.13,8)
 pts=[]
 for i in range(5):
    u=sg*34+i*1.3;v=-9+math.sin(i*1.1)*.42
    pts += [(u,v,55.2),(u,v,58.0-i*.28)]
 g.add(pts,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(4)],trim)
# Keep the old ground anchor and camera angle. A slight offset shows depth without rotating perspective.
at(g,66,104,0)
# Geometry above generated at origin, so apply the position when making the mesh.
o=g.make('Sindh early medieval monumental civic gate',.08)
o.matrix_world=Matrix.Translation((75,-112*SY,0))@Matrix.Rotation(math.radians(-22),4,'Z')
catcher()
camera(75,82,150,164,3,'sindhi-grand-gateway-angled.png',True)
