"""The dead, on the citizen rig.  blender -b -P render_dead.py -- OUT close|sheet [kinds]"""
import sys,random
from pathlib import Path
if '--' in sys.argv:sys.argv=[__file__]+sys.argv[sys.argv.index('--')+1:]
art=Path(__file__).resolve().parents[2]/'little-front-v7'/'art';dest=sys.argv[1];mode_=sys.argv[2];kinds=sys.argv[3].split(',') if len(sys.argv)>3 else ['worker','woman','clerk','runner','brute','soldier']
src=(art/'render_corps.py').read_text().split("if mode=='artisan':\n catcher()")[0].replace("Path(__file__).parent","ART")
ART=art;__file__=str(art/'render_corps.py');sys.argv=[__file__,'--',dest,'artisan'];exec(src)
C.samples=36 if mode_=='close' else 9;C.use_denoising=False
bone=solid('a89e85');blood=solid('47201a');gore=solid('4e231c');socket_=solid('1d211a');nail=solid('3b3a2c')
eye=solid('494640')
SK=dict(a=('99958e','696568'),b=('a29b97','756b6a'),c=('928f89','646262'))
# hip pitch roll head(pitch,loll) reach right/left, build, limp
T=dict(
 worker =dict(sk='a',top='7a6f5c',leg='4b4a45',hair='3a332a',pitch=17,wide=1.0,limp=.5,reach=((1.5,6.1,5.5),(-2.4,4.4,2.6)),head=(16,-17),rip=1),
 woman  =dict(sk='b',top='6b5a52',leg='6b5a52',hair='2c2620',pitch=13,wide=.86,limp=.6,reach=((2.3,5.2,3.4),(-1.3,6.0,5.7)),head=(8,20),skirt=1,long=1),
 clerk  =dict(sk='c',top='4c463d',leg='3d3a35',hair='5a4a38',pitch=21,wide=1.03,limp=.4,reach=((2.2,4.9,2.4),(-1.9,5.7,4.8)),head=(24,12),shirt='bdb7a2',tie='54352c'),
 runner =dict(sk='a',top='45453f',leg='5a4e3c',hair='241f1b',pitch=39,wide=.88,limp=0,reach=((2.7,5.6,6.2),(-2.9,-2.6,2.2)),head=(27,8),hood=1,run=1),
 brute  =dict(sk='c',top='4f5248',leg='4a4338',hair='2b2621',pitch=27,wide=1.75,limp=.25,reach=((4.7,4.4,-2.2),(-5.2,3.2,-3.1)),head=(6,-6),big=1),
 soldier=dict(sk='b',top='5b6150',leg='4d5346',hair='2f2a24',pitch=18,wide=1.06,limp=.5,reach=((1.7,5.9,5.0),(-3.0,1.4,.4)),head=(20,-14),helm=1))
def rag(q,w,d,z,n,m,l=1.5):
 'A torn hem: strips of uneven length round an oval.'
 for i in range(n):
  a=2*pi*(i+.5)/n;x=w*cos(a);y=d*sin(a);h=l*q.uniform(.35,1.25)
  with local(x,y,z,rz=math.degrees(a)+90):profile((0,0,-h),pi*w/n*1.05,.2,h+.25,m,[(0,.25,.7),(.4,.8,1),(1,1,1)],.7,6)
def hand(h,v,m,s,k):
 v=V(v).normalized()
 side=v.cross(V((0,0,1))).normalized()*s
 down=-side.cross(v)*s
 palm=h+v*.56*k
 rod(h,palm,.42*k,m,1.15)
 for i,length in enumerate((.64,.83,.91,.78)):
  base=palm+side*((i-1.5)*.222*k)
  knuckle=base+v*.34*k
  mid=knuckle+(v*.55+down*.16)*length*k
  rod(base,knuckle,.17*k,m,.9)
  rod(knuckle,mid,.133*k,m,.88)
  rod(mid,mid+(v*.28+down*.32)*length*k,.12*k,m,.8)
 thumb=h+(v*.57+side*.53)*k
 rod(h+v*.2*k,thumb,.21*k,m,.84)
 rod(thumb,thumb+(v*.43+down*.11)*k,.17*k,m,.72)
def dead(k,row):
 t=T[k];q=random.Random(7+len(k)*3);skin,skin2=(mat(c,.92,vary=.28,scale=2.5) for c in SK[t['sk']][::-1]);top=fabric(t['top']);leg=fabric(t['leg']);hair=solid(t['hair']);big=t.get('big');run=t.get('run');W=t['wide']
 walk=row>=4;phase=(row-4)*pi/8;stride=cos(phase) if walk else 0;lift=-sin(phase) if walk else 0;breath=sin(row*pi/2) if not walk else 0
 A=5.0 if run else 3.1 if big else 2.9
 hip=(7.35 if run else 7.6 if big else 7.75)+.45*lift*lift+.12*breath
 for s in(-1,1):
  dragging=s==-1 and t['limp'];amp=A*(1-t['limp'] if dragging else 1)
  step=(stride if lift*s>0 else math.asin(stride)*2/pi)*s*amp-(1.1 if dragging else 0) if walk else s*.9
  up=max(0,lift*s)*(2.7 if run else 1.5)*(.12 if dragging else 1)
  foot=V((s*(1.95 if big else 1.2),step,1+up));hs=V((s*(1.7 if big else 1.0),0,hip));axis=hs-foot;R=1.45 if big else 1
  knee=foot+axis*.5+axis.cross(V((1,0,0))).normalized()*math.sqrt(max(.12,3.98**2-(axis.length/2)**2))
  if t.get('skirt'):rod(hs,knee,.8,skin,.8);rod(knee,foot,.62,skin,.7);pill(foot.lerp(knee,.5)+V((0,.3,-.5)),.45,.45,1.0,blood)
  else:
   rod(hs,knee,1.05*R,leg,.88,1.06,True);torn=s==-1;cut=foot.lerp(knee,.62 if torn else .16);rod(knee,cut,.9*R,leg,1.05,1,True);rod(knee,foot,.6*R,skin,.78)
   for i in range(5):
    a=i*2*pi/5+.4;p=cut+V((cos(a),sin(a),0))*.72*R;rod(p+V((0,0,.3)),p-V((0,0,q.uniform(.4,1.3))),.32*R,leg,.25)
  if s==1 or run:pack(foot+V((0,.31,-1)),1.55*R,2.75*R,.42,rubber);pill(foot+V((0,.41,-.73)),.8*R,1.4*R,1.28,solid('3d2c22'),.68)
  else:pill(foot+V((0,.45,-.95)),.68*R,1.45*R,.95,skin2,.8);[rod(foot+V((i*.27*R,1.5*R,-.7)),foot+V((i*.31*R,2.05*R,-.8)),.17*R,skin) for i in(-1.4,-.5,.5,1.4)]
 sway=stride*(5 if run else 8)
 with local(.14*stride,0,hip,rx=-t['pitch']-abs(lift)*3,ry=t['head'][1]*.18,rz=sway):
  if t.get('skirt'):
   profile((0,0,-3.2),2.5,2.3,4,top,[(0,1,1),(.5,.86,.86),(1,.62,.6)],.9,14);rag(q,2.35,2.15,-3.1,11,top,1.7)
  H=7.4 if big else 6.4
  profile((0,0,-.5),2.15*W,1.38*(W if not big else 1.5),H,top if not big else skin2,[(0,.78,.8),(.12,.86,.88),(.37,.76,.8),(.74,1.02,1.02),(.9,.98,.98),(1,.52,.62)],.78,14)
  if not t.get('skirt'):rag(q,1.8*W,1.2*(W if not big else 1.45),-.2,10,top,1.5)
  # What the torn cloth shows
  if t.get('rip'):
   with local(-.45,1.12,1.5):
    pack((0,0,0),2.3,.62,3.3,skin2)
    pack((.1,.12,.4),1.7,.55,2.2,gore);pack((.2,.2,-.25),1.5,.5,.8,blood)
  if t.get('shirt'):
   pack((0,1.12,.7),1.6,.55,4.3,solid(t['shirt']));rod((0,1.75,4.6),(.42,1.85,1.6),.32,solid(t['tie']),.9,.4);pack((-.5,1.3,1.3),.95,.45,1.5,blood)
   for s in(-1,1):rod((s*.75,1.42,5.1),(s*1.05,1.38,1.0),.42,top,1,.5)
  if t.get('skirt'):pack((.7,.98,2.2),1.5,.5,1.5,skin2);pack((.75,1.12,1.9),.95,.42,.9,blood)
  if t.get('hood'):profile((0,-.95,4.4),1.75,1.25,1.9,top,[(0,.7,.7),(.5,1,1),(1,.5,.5)],.9);pack((.2,1.15,1.0),1.7,.45,1.7,blood)
  if t.get('helm'):
   vest=solid('4a4f42');pack((0,.05,1.2),4.7*W,3.1,3.7,vest)
   for i in(-1,0,1):pack((i*1.35,1.62,1.35),1.1,.7,1.5,solid('666a56'))
   pack((1.25,1.5,3.2),1.4,.45,1.3,blood)
  if big:
   # Burst overalls, a swollen back and boils
   pack((0,.35,-.5),6.6,4.3,3.1,top);rag(q,3.1,2.0,2.7,9,top,-1.1) if 0 else None
   rod((1.7,2.0,2.4),(2.1,.9,6.9),.42,top,1,.45);rod((2.1,.9,6.9),(1.5,-2.0,3),.42,top,1,.45)
   pill((-.4,-1.0,3.3),2.9,1.8,3.8,top,.9)
   pack((-1.3,2.05,2.6),2.6,.5,2.2,gore)
  # Head: thrust forward and lolling
  hz=6.4 if big else 5.75;hy=1.75 if big else .75;K=1.02 if not big else 1.0
  tube(0,.35 if not big else .9,hz-1.0,1.0 if not big else 1.6,1.2,skin,.85 if not big else 1.2)
  with local(0,hy,hz,rx=t['head'][0]+(sin(phase*2)*3 if walk else 0),ry=t['head'][1],k=K):
   profile((0,0,-.12),1.36,1.53,3.24,skin2,[(0,.48,.63),(.23,.72,.91),(.44,.92,.96),(.7,1,1),(.9,.86,.8),(1,.46,.49)],.91,18)
   for side in (-1,1):
    pill((side*.56,1.28,1.24),.36,.2,.42,skin)
    pill((side*.56,1.45,1.36),.23,.09,.14,eye)
    rod((side*.17,1.44,1.63),(side*.94,1.14,1.55),.15,skin2)
    pill((side*1.26,-.06,1),.18,.34,.72,skin)
    pill((side*.74,1.13,.77),.37,.21,.42,skin2)
   rod((0,1.38,1.56),(0,1.75,.92),.15,skin2,1.22)
   pill((0,1.31,.36),.48,.15,.29,socket_)
   pill((0,1.14,-.07),.56,.32,.44,skin2)
   if t.get('helm'):
    hm=solid('5b6150');with_=local(0,-.1,1.75,ry=9);
    with with_:g.dome(0,0,0,1.95,hm,.86,18,6);tube(0,0,-.12,2.12,.3,hm);pack((.8,1.2,.6),.8,.5,.7,socket_)
   elif t.get('long'):
    g.dome(0,-.12,1.75,1.62,hair,.9,16,6)
    for i in range(9):
     a=pi*(.98+i*1.04/8);p=V((1.4*cos(a),1.3*sin(a)-.1,2.2));rod(p,p+V((.35*cos(a),.1*sin(a)-.15,-q.uniform(3.2,5.2))),.52,hair,.3)
    rod((-.75,1.3,2.5),(-.95,1.62,-.5),.3,hair,.3)
   elif t.get('hood'):
    g.dome(0,-.15,1.5,1.72,top,.98,16,6);tube(0,-.1,1.2,1.72,.5,top)
   else:
    # Patchy scalp
    g.dome(0,-.3,1.62,1.46,hair,.82,16,6)
    for i in range(13):
     a=q.uniform(.75,2.25)*pi if i>3 else q.uniform(.1,.9)*pi;p=V((1.2*cos(a),1.15*sin(a)-.3,2.0));rod(p,p+V((.75*cos(a),.7*sin(a),q.uniform(-1.3,-.3))),.3,hair,.2)
    [pack((.35+i*.22,1.02-.2*i,2.15+i*.16),.3,.42,.5,blood) for i in range(3)]
  for s in(-1,1):
   sw=stride*s*(-1)
   h=V(t['reach'][0 if s==1 else 1])
   if run:h=V((s*2.6,1.4+4.4*sw,3.6+1.9*sw))
   else:h=h+V((0,.75*sw,.55*sin(phase+s) if walk else .15*breath*s))
   sh=V((s*(3.45 if big else 2.15*W),.1 if not big else .5,5.7 if big else 4.85));R=1.85 if big else 1
   el=sh.lerp(h,.5)+V((s*(.9 if not big else 1.4),-.55,-1.05 if not big else .2))
   bare=(s==-1 and k in('worker','clerk','soldier')) or big or k=='woman'
   pill(sh-V((0,0,1.0*R)),1.0*R,1.1*R,1.9*R,top if not bare or k in('clerk','soldier') else skin2)
   rod(sh,el,.88*R,skin2 if bare else top,.8,1.05,not bare)
   if not bare:
    for i in range(4):
     a=i*pi/2;p=el+V((cos(a)*.5,sin(a)*.5,0));rod(p,p+(h-el).normalized()*q.uniform(.5,1.3)+V((0,0,-.3)),.3,top,.25)
   rod(el,h,.66*R,skin2,.78);d=(h-el);hand(h,d+V((0,.25,-.45)),skin2,s,1.32 if big else 1)
   if s==1:
    [rod(el.lerp(h,f)+V((.3*R*(-1)**i,.42*R,.32*R)),el.lerp(h,f+.17)+V((.12*R,.46*R,.26*R)),.26*R,blood,.4) for i,f in enumerate((.3,.5,.68))]

if mode_=='close':
 # Each kind at three bearings, large
 catcher();cw=44
 for i,k in enumerate(kinds):
  g=Mesh();dead(k,6);link(k,[(i*cw+cw/2,j*cw+31,-a,1.25 if k=='brute' else 1.16) for j,a in enumerate((-155,-200))])
 camera(len(kinds)*cw/2,cw,len(kinds)*cw,2*cw,15,'dead_close.png',True)
else:
 for n,k in enumerate(kinds):
  for ob in list(S.collection.objects):
   if ob.name.startswith(k) or n and ob.name.startswith(kinds[n-1]):bpy.data.objects.remove(ob)
  if not n:catcher()
  cw,ch=36,32
  for r,row in enumerate(list(range(4))+list(range(4,20,2))):
   g=Mesh();dead(k,row);link(k,[((i+.5)*cw,r*ch+(24),-i*22.5,1.16) for i in range(16)])
  camera(8*cw,6*ch,16*cw,12*ch,2,f'dead_{k}.png',True);print('done',k,flush=True)
