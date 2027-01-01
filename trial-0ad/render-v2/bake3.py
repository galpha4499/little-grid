'bake3.py UNIT OUT.png PX ROWS COLS [SAMPLES]: one strip, a row a frame, 16 bearings clockwise from away'
import sys;sys.path.insert(0,'/tmp/bake');sys.path.insert(0,'/tmp/w')
unit,out=sys.argv[1:3];PX=float(sys.argv[3]);only=sys.argv[4];cols=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else list(range(16));SMP=int(sys.argv[6]) if len(sys.argv)>6 else 28
NAME=out.rsplit('/',1)[1]
import bpy,math,bmesh,numpy as np
import dae;from dae import *;from pm import comps
src=open('/tmp/w/lf.py').read();a0=sys.argv;sys.argv=['x','armour',out.rsplit('/',1)[0],'24']
exec(src.split('def windows(')[0]);exec('def camera('+src.split('def camera(')[1].split('# ===')[0]);sys.argv=a0
C.max_bounces=2;C.diffuse_bounces=1;C.glossy_bounces=1;C.adaptive_min_samples=8;C.samples=SMP;C.use_denoising=True;L.angle=.145;L.energy=4.2;bg.inputs[1].default_value=.8;S.render.threads_mode='FIXED';S.render.threads=4
K=4.3;M_={}
def tex(n,rough=.85,bump=.35):
    if n in M_:return M_[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.22
    i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load('/tmp/bake/n_%s.png'%n);t.links.new(i.outputs['Color'],b.inputs['Base Color'])
    bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.3;bw=t.nodes.new('ShaderNodeRGBToBW');t.links.new(i.outputs['Color'],bw.inputs[0]);t.links.new(bw.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    M_[n]=m;return m
def mesh(pieces):
    me=bpy.data.meshes.new('u');v=[];f=[];uv=[];mi=[];mats=[]
    for (P,F,U),m in pieces:
        if m not in mats:mats.append(m)
        q=np.round(P,3);uq,ids=np.unique(q,axis=0,return_inverse=True);ids=ids.ravel();seen=set();keep=[];kuv=[];c0=0
        for g in F:
            key=tuple(sorted(ids[g]))
            if key not in seen and len(set(key))>2:seen.add(key);keep.append(g);kuv.append(U[c0:c0+len(g)])
            c0+=len(g)
        k=len(v);v+=uq.tolist();f+=[[k+j for j in ids[g]] for g in keep];uv+=np.concatenate(kuv).tolist();mi+=[mats.index(m)]*len(keep)
    me.from_pydata(v,[],f);ul=me.uv_layers.new(name='UVMap');ul.data.foreach_set('uv',np.array(uv,np.float32).ravel())
    for m in mats:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',[True]*len(f));me.update();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('u',me);S.collection.objects.link(o);return o
P_='meshes/props/';A='animation/biped/';Q='animation/quadraped/elephant_asian_';SPN=A+'infantry/spearman/';EL_='meshes/skeletal/elephant_asian_armored_01.dae'
HEAD=(P_+'new/head_beard_small.dae','prop-head','face')
hat=lambda f,m:(P_+'helmet/%s.dae'%f,'prop-head',m)
SPEAR=(P_+'spear_bamboo.dae','prop-weapon_R','weapons')
# our own simple shapes
class Shape:
    def __init__(s,M):s.M=M;s.P=[];s.F=[]
    def box(s,x0,y0,z0,x1,y1,z1):
        k=len(s.P);s.P+=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];s.F+=[[k+j for j in f] for f in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
    def lathe(s,rings,n=20,ax='y',c=(0,0,0)):
        k=len(s.P)
        for r,h in rings:
            for j in range(n):
                a=j*2*np.pi/n;u,w=r*np.cos(a),r*np.sin(a);p={'y':(u,h,w),'z':(u,w,h)}[ax];s.P.append(tuple(np.add(p,c)))
        for i in range(len(rings)-1):
            for j in range(n):s.F.append([k+i*n+j,k+i*n+(j+1)%n,k+(i+1)*n+(j+1)%n,k+(i+1)*n+j])
    def out(s,m):
        P=np.c_[np.array(s.P,float),np.ones(len(s.P))]@s.M.T;return ((P[:,:3],s.F,np.zeros((sum(map(len,s.F)),2))),m)
def pennon(M):
    s=Shape(M);s.lathe([(.02,2.06),(.078,2.03),(.07,1.84),(.02,1.82)],10,'z');return s.out(mat('2f5f9e',vary=.15))
SIDE=1
def shield(M):
    o=Shape(M);r=.66;y=lambda q:SIDE*(.17*(1-q*q))
    o.lathe([(r*q,y(q)) for q in(.01,.3,.6,.85,1)]+[(r,-.03*SIDE),(.01,-.03*SIDE)],24);e=Shape(M);e.lathe([(r*.96,y(.96)+.03*SIDE),(r*1.04,.03*SIDE),(r*1.04,-.04*SIDE),(r*.96,-.05*SIDE)],24)
    b=Shape(M);b.lathe([(.01,.27*SIDE),(.1,.24*SIDE),(.15,.16*SIDE)],12)
    for a in range(4):b.lathe([(.01,y(.55)+.06*SIDE),(.055,y(.55)-.01*SIDE)],8,c=(.36*np.cos(a*np.pi/2+.78),0,.36*np.sin(a*np.pi/2+.78)))
    return [o.out(mat('2e241d',vary=.25,scale=.9)),e.out(mat('4b382a',vary=.2)),b.out(mat('7d6a4a',.5,.5,vary=.1))]
def man(root,body,cloth,anim,t,props,sh=False,pn=True):
    o,p=parts(body,anim,t,root);out=[]
    for P,F,U in o:
        if 'pants' not in body:out.append(((P,F,U),tex(cloth)));continue
        R=parts(body)[0][0][0];st=np.cumsum([0]+[len(f) for f in F]);lg=np.array([R[f][:,2].mean()<1.97 and abs(R[f][:,0]).max()<.7 for f in F])
        for k,n in((lg,'legs'),(~lg,cloth)):
            ix=np.where(k)[0];out.append(((P,[F[i] for i in ix],np.concatenate([U[st[i]:st[i+1]] for i in ix])),tex(n)))
    for f,bone,m in props:
        o,_=parts(f,None,0,root@p[bone]);out+=[(q,tex(m,.5 if m in('iron','weapons') else .85)) for q in o]
        if 'weapon' in bone and pn:out.append(pennon(root@p[bone]))
    if sh:out+=shield(root@p['prop-shield'])
    return out
def shape_legs():
    d=load('meshes/skeletal/new/m_pants_loose_02.dae');m=d.mesh
    res=m()
    for P,F,U,sk,W in res:
        for s in(-1,1):
            k=(P[:,0]*s>0)&(abs(P[:,0])<.72)&(P[:,2]<1.95);z=P[:,2];ax=np.array([s*.34,.06]);ax2=np.where((z<.9)[:,None],np.array([s*.36,.1]),ax)
            f=np.interp(z,[0,.22,.3,.6,.86,.97,1.25,1.7,1.95],[1,1,.82,.74,.74,1.0,1.16,1.1,1]);P[k,:2]=(ax2+(P[:,:2]-ax2)*f[:,None])[k]
    d.mesh=lambda:res
shape_legs()
def spear(mode,t):
    an={'idle':SPN+'idle_relax_shield_01.dae','walk':SPN+'walk_relax_shield.dae','hit':SPN+'attack_melee_smallshield.dae','fall':A+'infantry/death_a.dae'}[mode]
    return man(np.eye(4),'meshes/skeletal/new/m_pants_loose_02.dae','spear',an,t,[HEAD,hat('maur_inf_big_turban_a','turban_saffron'),SPEAR],True)
R0=load(EL_).pose();REST=R0['prop-rider2'];RP,RF,RU=parts(EL_)[0][0];G=comps(load(EL_).mesh()[0][0],RF);BODY=np.bincount(G).argmax();DROP=(183,678,150,838,162,814);ST=np.cumsum([0]+[len(f) for f in RF])
IB=np.unique(np.concatenate([RF[i] for i in np.where(G==BODY)[0]]));BV=RP[IB]
# densify the flank so that the cloth can hang from its widest point
TR=RP[np.array([f[:3] for i,f in enumerate(RF) if G[i]==BODY])];w_=np.random.default_rng(1).dirichlet((1,1,1),12);FL=np.einsum('kw,nwc->nkc',w_,TR).reshape(-1,3)
def drape(M,sway=0):
    D0,D1,ZB=-1.5,1.3,2.95;ny=15;out=[]
    for s in(-1,1):
        P=[];UV=[]
        for iy in range(ny):
            y=D0+(D1-D0)*iy/(ny-1);q=FL[(abs(FL[:,1]-y)<.3)&(FL[:,0]>0)];zz=np.linspace(7.75,ZB,16);xs=[];mx=.3
            for z in zz:
                k=q[abs(q[:,2]-z)<.25];mx=max(mx,(k[:,0].max() if len(k) else 0)+.07);xs.append(mx)
            xs=np.array(xs);xs[1:-1]=(xs[:-2]+xs[1:-1]*2+xs[2:])/4
            for j,z in enumerate(zz):
                v=j/15;P.append((s*(xs[j]+.05*np.sin(iy*1.35)*v*v+sway*s*v*v),y+.05*v*np.sin(iy*.9),z));UV.append((iy/(ny-1),1-v))
        F=[];U=[]
        for a in range(ny-1):
            for b in range(15):
                f=[a*16+b,(a+1)*16+b,(a+1)*16+b+1,a*16+b+1];F.append(f);U+=[UV[i] for i in f]
        P=np.c_[np.array(P),np.ones(len(P))]@M.T;out.append(((P[:,:3],F,np.array(U)),tex('drape',.92,.5)))
    return out
def howdah(M):
    W,D0,D1,Z,H=1.25,-1.75,1.55,7.55,1.5;w=Shape(M);d=Shape(M);c=Shape(M)
    c.box(-1.4,D0-.1,Z-.3,1.4,D1+.1,Z-.02);w.box(-W,D0,Z,W,D1,Z+.14)
    for x in(-W,W):
        for y in np.linspace(D0,D1,5):d.box(x-.1,y-.1,Z-.1,x+.1,y+.1,Z+H+.12)
        w.box(x-.05,D0,Z+.1,x+.05,D1,Z+.42)
        for y in np.linspace(D0,D1,13):w.box(x-.05,y-.07,Z+.4,x+.05,y+.07,Z+H)
        d.box(x-.1,D0-.1,Z+H-.12,x+.1,D1+.1,Z+H+.06);d.box(x-.08,D0,Z+.42,x+.08,D1,Z+.54)
    for y in(D0,D1):
        w.box(-W,y-.05,Z+.1,W,y+.05,Z+.42)
        for x in np.linspace(-W,W,9):w.box(x-.07,y-.05,Z+.4,x+.07,y+.05,Z+H)
        d.box(-W-.1,y-.1,Z+H-.12,W+.1,y+.1,Z+H+.06);d.box(-W,y-.08,Z+.42,W,y+.08,Z+.54)
    return [w.out(mat('54402e',vary=.3,scale=.5)),d.out(mat('3d2c1f',vary=.25,scale=.5)),c.out(mat('521f1b',vary=.2,scale=.6))]
def at3(x,y,z,a=0):
    M=np.eye(4);M[:3,3]=(x,y,z);M[:2,:2]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]];return M
def turn(ax,a):
    M=np.eye(4);i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax];c,s=np.cos(a),np.sin(a);M[i,i]=M[j,j]=c;M[i,j]=-s;M[j,i]=s;return M
def eleph(mode,t):
    an=Q+{'idle':'idle_01.dae','walk':'walk.dae','hit':'attack_melee_01.dae','panic':'run.dae','fall':'death.dae'}[mode]
    dae.MOD={}
    if mode=='panic':
        w=.12*np.sin(t*2*np.pi)
        for i in range(1,12):dae.MOD['Elephantidae_Trunk_%d'%i]=turn('x',TS*(1.0 if i==1 else .42 if i<5 else .12)+w*.3)
        for s,n in((1,'R'),(-1,'L')):dae.MOD['Elephantidae_Ear_1_'+n]=turn('z',ES*s*(.75+w))
    o,p=parts(EL_,an,t);dae.MOD={};(P,F,U)=o[0];out=[]
    for g,mt in(((BODY,),'hide'),(tuple(x for x in np.unique(G) if x!=BODY and x not in DROP),'gear')):
        ix=[i for i in range(len(F)) if G[i] in g];out.append(((P,[F[i] for i in ix],np.concatenate([U[ST[i]:ST[i+1]] for i in ix])),tex(mt,.9,.5)))
    M=p['prop-rider2']@np.linalg.inv(REST);out+=howdah(M)+drape(M,.07*np.sin(t*2*np.pi) if mode in('walk','panic') else 0)
    out+=man(p['prop-rider'],'meshes/skeletal/new/m_tunic_short.dae','mahout',A+'rider/elephantry/driver/'+('walk_relax.dae' if mode=='walk' else 'idle_relax.dae'),t%1,[HEAD,hat('maur_inf_turban_a','turban_white')])
    g=SPN+('attack_melee_01.dae' if mode=='hit' else 'idle_relax_shield_01.dae')
    for i,(x,y,a,h,m) in enumerate(((-.45,-.85,.25,'maur_helmet_metal_a','iron'),(.45,.65,-.3,'maur_inf_big_turban_a','turban_saffron'))):
        out+=man(M@at3(x,y,7.6,a),'meshes/skeletal/new/m_tunic_short.dae','guard',g,(t+i*.4)%1 if mode!='fall' else 0,[HEAD,hat(h,m),SPEAR])
    return out
TS,ES=1,1
f8=lambda m,n:[(m,i/n) for i in range(n)]
ROWS={'spear':f8('idle',2)+f8('walk',8)+f8('hit',6)+[('fall',v) for v in(.2,.45,.7,.97)],'eleph':[('idle',0)]+f8('walk',6)+f8('hit',4)+f8('panic',4)+[('fall',v) for v in(.3,.6,.97)]}[unit]
CW,CH,FY={'spear':(44,40,28),'eleph':(128,96,66)}[unit]
DZ={('eleph','walk'):.14,('eleph','hit'):.15,('eleph','panic'):.2,('eleph','fall'):.14}
if __name__=='__main__':
    rows=range(len(ROWS)) if only=='all' else [int(v) for v in only.split(',')]
    catcher()
    for r,row in enumerate(rows):
        o=mesh({'spear':spear,'eleph':eleph}[unit](*ROWS[row]))
        for c,col in enumerate(cols):
            q=o if c==0 else o.copy()
            if c:S.collection.objects.link(q)
            if c==0:
                co=np.array([v.co[:2] for v in o.data.vertices]);ce=(co.min(0)+co.max(0))/2;of=-ce+{'spear':np.array([0,0.]),'eleph':np.array([0,-1.9])}[unit] if ROWS[row][0]=='fall' else np.zeros(2)
                of*=min(1,ROWS[row][1]/.5)
            cx,cy=(c+.5)*CW,r*CH+FY
            q.matrix_world=Matrix.Translation((cx,-cy*SY,0))@Matrix.Rotation(math.pi-col*math.pi/8,4,'Z')@Matrix.Diagonal((K,K,K,1))@Matrix.Translation((of[0],of[1]+{'spear':0,'eleph':1.6}[unit],DZ.get((unit,ROWS[row][0]),0)))
    camera(len(cols)*CW/2,len(rows)*CH/2,len(cols)*CW,len(rows)*CH,PX,NAME,True)
