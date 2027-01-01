'bake3.py UNIT OUT.png PX ROWS COLS [SAMPLES]: one strip, a row a frame, 16 bearings clockwise from away'
import sys,os
ROOT=os.environ.get('VILLAGER_WORK','/tmp/round-one-assets')
sys.path.insert(0,ROOT+'/bake');sys.path.insert(0,ROOT+'/w')
unit,out=sys.argv[1:3];PX=float(sys.argv[3]);only=sys.argv[4];cols=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else list(range(16));SMP=int(sys.argv[6]) if len(sys.argv)>6 else 28
NAME=out.rsplit('/',1)[1]
import bpy,math,bmesh,numpy as np
import dae;from dae import *;from pm import comps
src=open(ROOT+'/w/lf.py').read();a0=sys.argv;sys.argv=['x','armour',out.rsplit('/',1)[0],'24']
exec(src.split('def windows(')[0]);exec('def camera('+src.split('def camera(')[1].split('# ===')[0]);sys.argv=a0
C.max_bounces=2;C.diffuse_bounces=1;C.glossy_bounces=1;C.adaptive_min_samples=8;C.samples=SMP;C.use_denoising=False;L.angle=.145;L.energy=4.2;bg.inputs[1].default_value=.8;S.render.threads_mode='FIXED';S.render.threads=4
K=4.3;M_={}
def tex(n,rough=.85,bump=.35):
    if n in M_:return M_[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.22
    i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(ROOT+'/bake/n_%s.png'%n);t.links.new(i.outputs['Color'],b.inputs['Base Color'])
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
ROYAL=[0]
def drape(M,sway=0):
    D0,D1,ZB=-1.5,1.3,2.95;ny=15;out=[]
    for s in(-1,1):
        P=[];UV=[]
        for iy in range(ny):
            y=D0+(D1-D0)*iy/(ny-1);q=FL[(abs(FL[:,1]-y)<.3)&(FL[:,0]>0)];zz=np.linspace(7.75,ZB,16);xs=[];mx=.3
            for z in zz:
                k=q[abs(q[:,2]-z)<.25];mx=max(mx,(k[:,0].max() if len(k) else 0)+.07+.10*max(0,(z-6)/1.7));xs.append(mx)
            xs=np.array(xs);xs[1:-1]=(xs[:-2]+xs[1:-1]*2+xs[2:])/4
            for j,z in enumerate(zz):
                v=j/15;P.append((s*(xs[j]+.05*np.sin(iy*1.35)*v*v+sway*s*v*v),y+.05*v*np.sin(iy*.9),z));UV.append((iy/(ny-1),1-v))
        F=[];U=[]
        for a in range(ny-1):
            for b in range(15):
                f=[a*16+b,(a+1)*16+b,(a+1)*16+b+1,a*16+b+1];F.append(f);U+=[UV[i] for i in f]
        P=np.c_[np.array(P),np.ones(len(P))]@M.T;out.append(((P[:,:3],F,np.array(U)),tex('drape_royal' if unit=='dahir' else 'drape',.92,.5)))
    return out
def howdah(M):
    W,D0,D1,Z,H=1.25,-1.75,1.55,7.55,1.5;w=Shape(M);d=Shape(M);c=Shape(M)
    c.box(-1.45,D0-.1,Z-.42,1.45,D1+.1,Z-.02);w.box(-W,D0,Z,W,D1,Z+.14)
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
def eleph(mode,t,royal=False):
    an=Q+{'idle':'idle_01.dae','walk':'walk.dae','hit':'attack_melee_01.dae','panic':'run.dae','fall':'death.dae'}[mode]
    dae.MOD={}
    if mode=='panic':
        w=.12*np.sin(t*2*np.pi)
        for i in range(1,12):dae.MOD['Elephantidae_Trunk_%d'%i]=turn('x',TS*(1.0 if i==1 else .42 if i<5 else .12)+w*.3)
        for s,n in((1,'R'),(-1,'L')):dae.MOD['Elephantidae_Ear_1_'+n]=turn('z',ES*s*(.75+w))
    o,p=parts(EL_,an,t);dae.MOD={};(P,F,U)=o[0];out=[]
    for g,mt in(((BODY,),'hide'),(tuple(x for x in np.unique(G) if x!=BODY and x not in DROP),'gear')):
        mt='hide_pale' if royal and mt=='hide' else mt
        ix=[i for i in range(len(F)) if G[i] in g];out.append(((P,[F[i] for i in ix],np.concatenate([U[ST[i]:ST[i+1]] for i in ix])),tex(mt,.9,.5)))
    M=p['prop-rider2']@np.linalg.inv(REST);out+=(throne(M) if royal else howdah(M))+drape(M,.07*np.sin(t*2*np.pi) if mode in('walk','panic') else 0)
    if royal:return out+king(M,mode,t)
    out+=man(p['prop-rider'],'meshes/skeletal/new/m_armor_tunic_short_sleeves.dae','mahout2',A+'rider/elephantry/driver/'+('walk_relax.dae' if mode=='walk' else 'idle_relax.dae'),t%1,[HEAD,hat('maur_inf_turban_a','turban_white')])
    g=SPN+('attack_melee_01.dae' if mode=='hit' else 'idle_relax_shield_01.dae')
    for i,(x,y,a,h,m) in enumerate(((-.45,-.85,.25,'maur_helmet_metal_a','iron'),(.45,.65,-.3,'maur_inf_big_turban_a','turban_saffron'))):
        out+=man(M@at3(x,y,7.6,a),'meshes/skeletal/new/m_armor_tunic_long_sleeves.dae','guard2',g,(t+i*.4)%1 if mode!='fall' else 0,[HEAD,hat(h,m),SPEAR])
    return out
TS,ES=1,1

f8=lambda m,n:[(m,i/n) for i in range(n)]
SK='meshes/skeletal/new/'
def props(out,p,root,L):
    for f,bone,m in L:out+=[(q,tex(m,.5 if m in('iron','steel','gold','weapons') else .85)) for q in parts(f,None,0,root@p[bone])[0]]
def worn(out,f,anim,t,root,m):
    o,_=parts(f,anim,t,root);out+=[(q,tex(m)) for q in o]
def ring(M,r0,r1,z0,z1,m,n=20,sx=1,sy=1):
    s=Shape(M);s.lathe([(r0,z0),(r1,z1)],n,'z');s.P=[(x*sx,y*sy,z) for x,y,z in s.P];return s.out(m)
def tube(M,rings,m,n=10,c=(0,0,0),ax='z'):
    s=Shape(M);s.lathe(rings,n,ax,c);return s.out(m)
# ---- Sindh
def sarcher(mode,t):
    an={'idle':A+'infantry/archer/idle_relax_01.dae','walk':A+'infantry/archer/walk_relax.dae','hit':A+'infantry/archer/attack_ranged.dae','fall':A+'infantry/death_a.dae'}[mode]
    out=man(np.eye(4),SK+'m_pants_loose_02.dae','sarch',an,t,[HEAD,hat('maur_inf_big_turban_a','turban_saffron')]);p=parts(SK+'m_pants_loose_02.dae',an,t)[1]
    props(out,p,np.eye(4),[(P_+'bow_long_indian_a.dae','prop-weapon_bow','weapons')]);B=p['prop-back']@turn('y',.35)
    out.append(tube(B,[(.02,-.75),(.13,-.74),(.16,.45),(.15,.46),(.13,.3)],mat('5a3f2b',vary=.25),10,(0,.1,0)))
    for a in range(6):out.append(tube(B,[(.016,.3),(.016,.72),(.045,.74),(.04,.95)],mat('b9a583',vary=.1),5,(.07*np.cos(a),.1+.07*np.sin(a),0)))
    if mode=='hit' and t<.55:out.append(tube(p['prop-weapon_R'],[(.02,-1.1),(.02,.55)],mat('8a7048'),5))
    return out
def throne(M):
    W,D0,D1,Z,H=1.3,-1.6,1.6,7.55,.95;w=Shape(M);d=Shape(M);c=Shape(M);g=Shape(M)
    c.box(-1.45,D0-.1,Z-.42,1.45,D1+.1,Z-.02);w.box(-W,D0,Z,W,D1,Z+.14);c.box(-.85,.05,Z+.14,.85,1.25,Z+.72);c.box(-.85,1.1,Z+.7,.85,1.3,Z+1.5)
    for x in(-W,W):
        for y in(D0,D1):d.box(x-.11,y-.11,Z-.1,x+.11,y+.11,Z+H+.1);g.lathe([(.02,Z+H+.36),(.13,Z+H+.24),(.1,Z+H+.1)],8,'z',(x,y,0))
        w.box(x-.05,D0,Z+.1,x+.05,D1,Z+.34);d.box(x-.1,D0,Z+H-.14,x+.1,D1,Z+H+.04);g.box(x-.07,D0,Z+.36,x+.07,D1,Z+.44)
        for y in np.linspace(D0,D1,9)[1:-1]:w.box(x-.04,y-.06,Z+.4,x+.04,y+.06,Z+H)
    for y in(D0,D1):
        w.box(-W,y-.05,Z+.1,W,y+.05,Z+.34);d.box(-W,y-.1,Z+H-.14,W,y+.1,Z+H+.04);g.box(-W,y-.07,Z+.36,W,y+.07,Z+.44)
        for x in np.linspace(-W,W,8)[1:-1]:w.box(x-.06,y-.04,Z+.4,x+.06,y+.04,Z+H)
    return [w.out(mat('5b442f',vary=.3,scale=.5)),d.out(mat('45301f',vary=.25,scale=.5)),c.out(mat('541f1c',vary=.2,scale=.6)),g.out(mat('9a7238',.45,.5,vary=.1))]
def king(M,mode,t):
    an=A+'rider/elephantry/hero_maurya_'+('walk' if mode=='walk' else 'idle')+'.dae';R=M@at3(0,KY,KZ)
    out=man(R,SK+'m_robe.dae','king',an,0 if mode=='fall' else t,[(P_+'new/head_beard.dae','prop-head','face'),hat('maur_inf_big_turban_a','turban_gold')]);p=parts(SK+'m_robe.dae',an,0 if mode=='fall' else t)[1];H=R@p['prop-head']
    gold=mat('b98a3e',.35,.7,vary=.08);out.append(tube(H,[(.27,.27),(.285,.36),(.25,.37)],gold,16));out.append(tube(H,[(.02,.9),(.07,.78),(.05,.66)],gold,8));out.append(tube(H,[(.01,-.05),(.06,0),(.01,.05)],mat('8c1f24',.2,.1),8,(0,0,0)) if 0 else tube(H,[(.01,.5),(.06,.44),(.01,.38)],mat('8c1f24',.2,.1),8,(0,-.29,0)))
    # parasol on a pole behind him, our own shape
    sw=.05*np.sin(t*2*np.pi);Q=M@at3(0,1.42,7.6)@turn('x',sw);out.append(tube(Q,[(.05,0),(.05,5.35)],mat('5a3c26',vary=.1),8))
    for a in range(16):
        s=Shape(Q);a0,a1=a*np.pi/8,(a+1)*np.pi/8;pr=[(.03,5.62),(.55,5.5),(1.15,5.2),(1.62,4.8)]
        s.P=[(r*np.cos(x),r*np.sin(x),z) for r,z in pr for x in(a0,a1)];s.F=[[2*i,2*i+1,2*i+3,2*i+2] for i in range(3)];out.append(s.out(mat('6a2724' if a%2 else '7d3a2b',.9,vary=.15)))
        f=Shape(Q);f.P=[(r*np.cos(x),r*np.sin(x),z) for r,z in((1.62,4.82),(1.65,4.5)) for x in(a0,a1)];f.F=[[0,1,3,2]];out.append(f.out(mat('9c783c' if a%2 else '8a6532',.9,vary=.2)))
        out.append(tube(Q,[(.03,4.52),(.045,4.44),(.02,4.36)],mat('b08a45',.5,.5),5,(1.64*np.cos(a0),1.64*np.sin(a0),0)))
    out+=[tube(Q,[(1.0,5.33),(1.06,5.29)],gold,32),tube(Q,[(1.6,4.86),(1.66,4.79)],gold,32),tube(Q,[(.12,5.58),(.14,5.68),(.05,5.8),(.07,5.9),(.01,6.1)],gold,10)]
    return out
KY,KZ=-1.3,7.35
def dahir(mode,t):return eleph(mode,t,True)
VC=dict(surya=('8f6a2b','b08a48'),parimal=('5c1f26','a8803f'))
def veil(M,c,sw):
    'A long shawl over the back of the head and the shoulders, open at the front.'
    R=[(.57,.03,.03,70),(.545,.17,.19,62),(.42,.25,.30,58),(.25,.275,.33,60),(.05,.27,.33,62),(-.12,.33,.34,60),(-.3,.52,.36,52),(-.55,.66,.40,62),(-.95,.70,.44,88),(-1.45,.62,.46,104),(-1.95,.55,.50,112)]
    n=21;P=[];E=[]
    for k,(z,rx,ry,op) in enumerate(R):
        w=max(0,-z)
        for j in range(n):
            a=np.radians(-90+op+(360-2*op)*j/(n-1));fo=1+.05*w*np.sin(a*9+k*.3);P.append((rx*np.cos(a)*fo,ry*np.sin(a)*fo+.02+w*.09+sw*w,z))
    o=Shape(M);e=Shape(M);o.P=P;e.P=[(x*1.015,y*1.015,z) for x,y,z in P]
    for k in range(len(R)-1):
        for j in range(n-1):(e if j in(0,n-2) or k==len(R)-2 and 0 else o).F.append([k*n+j,k*n+j+1,(k+1)*n+j+1,(k+1)*n+j])
    # gold hem
    m=len(e.P);a0=(len(R)-1)*n
    for j in range(n):x,y,z=P[a0+j];e.P+=[(x*1.02,y*1.02,z+.12),(x*1.02,y*1.02,z-.01)]
    for j in range(n-1):e.F.append([m+2*j,m+2*j+2,m+2*j+3,m+2*j+1])
    T_=np.eye(4);T_[:3,3]=M[:3,3]
    for h in(o,e):
        q=np.c_[np.array(h.P),np.ones(len(h.P))];w=np.clip((-.05-q[:,2])/.35,0,1)[:,None];h.P=((q@M.T)*(1-w)+(q@T_.T)*w)[:,:3];h.M=np.eye(4)
    return [o.out(mat(c[0],.85,vary=.16,scale=.9)),e.out(mat(c[1],.6,.2,vary=.15))]
def lady(n):
    def f(mode,t):
        b=SK+'f_dress.dae';I=np.eye(4);an=A+'citizen/'+{'idle':'idle_relax_f_long.dae','walk':'walk_relax_f.dae'}[mode];o,p=parts(b,an,t);so,sp=parts(b,A+'citizen/idle_relax_f_long.dae',0)
        k=.52 if mode=='walk' else 1.   # a shorter, calmer step than the source walk
        o=[(V*k+W_*(1-k),F,U) for (V,F,U),(W_,_,_) in zip(o,so)];H=p['prop-head']*k+sp['prop-head']*(1-k)
        out=[(q,tex(n)) for q in o];out+=[(q,tex('face_f')) for q in parts(P_+'new/head_female_c.dae',None,0,H)[0]]
        out+=veil(H,VC[n],.05*np.sin(t*2*np.pi) if mode=='walk' else 0);out.append(tube(H,[(.01,.42),(.035,.38),(.01,.33)],mat('b98a3e',.35,.7),8,(0,-.3,0)));return out
    return f
# ---- Umayyad
CONE=[(.31,.17),(.315,.27),(.29,.45),(.2,.66),(.07,.86),(.025,.95),(.01,1.06)]
def cone(out,H):out.append(tube(H,CONE,mat('8b8880',.38,.75,vary=.12),18));out.append(tube(H,[(.325,.17),(.33,.235),(.30,.24)],mat('6d5a3a',.5,.6),18))
def mailhood(out,an,t,root):worn(out,P_+'helmet/byza_coif_full.dae',an,t,root,'mail')
def tie(M):return pennon(M)
def uspear(mode,t):
    an={'idle':SPN+'idle_relax_shield_01.dae','walk':SPN+'walk_relax_shield.dae','hit':SPN+'attack_melee_01.dae','fall':A+'infantry/death_a.dae'}[mode];I=np.eye(4)
    out=man(I,SK+'m_armor_tunic_long_sleeves.dae','uspear',an,t,[(P_+'new/head_beard_small.dae','prop-head','face_p'),SPEAR]);mailhood(out,an,t,I);p=parts(SK+'m_armor_tunic_long_sleeves.dae',an,t)[1];cone(out,p['prop-head']);out+=bigshield(p['prop-shield']);return out
def bigshield(M):
    r=.86;y=lambda q:SIDE*(.2*(1-q*q));o=Shape(M);o.lathe([(r*q,y(q)) for q in(.01,.3,.6,.85,1)]+[(r,-.03),(.01,-.03)],26);e=Shape(M);e.lathe([(r*.95,y(.95)+.03),(r*1.03,.03),(r*1.03,-.04),(r*.95,-.05)],26);k=Shape(M);k.lathe([(.01,.34),(.13,.3),(.2,.19)],12);k.lathe([(r*.52,y(.52)+.03),(r*.56,y(.56)+.03)],26)
    return [o.out(mat('4a382b',vary=.3,scale=.8)),e.out(mat('6b5a41',.6,.3,vary=.15)),k.out(mat('8a7448',.45,.6,vary=.1))]
def uarcher(mode,t):
    an={'idle':A+'infantry/archer/idle_relax_01.dae','walk':A+'infantry/archer/walk_relax.dae','hit':A+'infantry/archer/attack_ranged.dae','fall':A+'infantry/death_a.dae'}[mode];I=np.eye(4)
    out=man(I,SK+'m_armor_tunic_long_sleeves.dae','uarch',an,t,[(P_+'new/head_beard_small.dae','prop-head','face_p'),hat('maur_inf_big_turban_a','turban_red')]);p=parts(SK+'m_armor_tunic_long_sleeves.dae',an,t)[1]
    worn(out,P_+'helmet/byza_coif_open_face_short.dae',an,t,I,'redcloth');B=p['prop-back']@turn('y',-.35)
    b=Shape(p['prop-weapon_bow']);zz=np.linspace(-1,1,13);yy=[.30*(1-abs(z)**1.3)-.20*max(0,abs(z)-.72)/.28-.0 for z in zz]
    for i in range(12):
        for_=(zz[i]*1.0,yy[i],zz[i+1]*1.0,yy[i+1]);b.box(-.03,min(for_[1],for_[3])-.03,for_[0],.03,max(for_[1],for_[3])+.03,for_[2])
    out.append(b.out(mat('4c3322',vary=.1)))
    out.append(tube(B,[(.02,-.7),(.13,-.69),(.16,.4),(.15,.41),(.13,.25)],mat('5b3527',vary=.2),10,(0,.1,0)))
    for a in range(6):out.append(tube(B,[(.016,.25),(.016,.66),(.045,.68),(.04,.9)],mat('a89274'),5,(.07*np.cos(a),.1+.07*np.sin(a),0)))
    if mode=='hit' and t<.55:out.append(tube(p['prop-weapon_R'],[(.02,-1.1),(.02,.55)],mat('8a7048'),5))
    return out
def villager(cloth,headwrap):
    def f(mode,t):
        an=A+'citizen/'+{'idle':'idle_relax_m.dae','walk':'walk_relax_m.dae'}[mode]
        return man(np.eye(4),SK+'m_pants_loose_02.dae',cloth,an,t,[HEAD,hat('maur_inf_big_turban_a',headwrap)],False,False)
    return f
UNITS={
 'village1':(villager('spear','turban_white'),(44,40,28),0,f8('idle',2)+f8('walk',8)),
 'village2':(villager('sarch','turban_saffron'),(44,40,28),0,f8('idle',2)+f8('walk',8)),

 'spear':(spear,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',6)+[('fall',v) for v in(.2,.45,.7,.97)]),
 'eleph':(eleph,(128,96,66),1.6,[('idle',0)]+f8('walk',6)+f8('hit',4)+f8('panic',4)+[('fall',v) for v in(.3,.6,.97)]),
 'sarcher':(sarcher,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',6)+[('fall',v) for v in(.2,.45,.7,.97)]),
 'dahir':(dahir,(128,112,82),1.6,[('idle',0)]+f8('walk',6)+f8('hit',4)+f8('panic',4)+[('fall',v) for v in(.3,.6,.97)]),
 'surya':(lady('surya'),(40,40,28),0,f8('idle',2)+f8('walk',8)),'parimal':(lady('parimal'),(40,40,28),0,f8('idle',2)+f8('walk',8)),
 'uspear':(uspear,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',6)+[('fall',v) for v in(.2,.45,.7,.97)]),
 'uarcher':(uarcher,(44,40,28),0,f8('idle',2)+f8('walk',8)+f8('hit',6)+[('fall',v) for v in(.2,.45,.7,.97)]),
}
exec(open(ROOT+'/bake/riders.py').read()) if __import__('os').path.exists(ROOT+'/bake/riders.py') else 0
DZ={'walk':.14,'hit':.15,'panic':.2,'fall':.14}
if __name__=='__main__':
    fn,(CW,CH,FY),OY,ROWS=UNITS[unit];big=unit in('eleph','dahir');rows=range(len(ROWS)) if only=='all' else [int(v) for v in only.split(',')]
    catcher()
    for r,row in enumerate(rows):
        o=mesh(fn(*ROWS[row]));co=np.array([v.co[:2] for v in o.data.vertices]);of=np.zeros(2)
        if ROWS[row][0]=='fall':of=(-(co.min(0)+co.max(0))/2+np.array([0,-OY*1.19]))*min(1,ROWS[row][1]/.5)
        for c,col in enumerate(cols):
            q=o if c==0 else o.copy()
            if c:S.collection.objects.link(q)
            cx,cy=(c+.5)*CW,r*CH+FY
            q.matrix_world=Matrix.Translation((cx,-cy*SY,0))@Matrix.Rotation(math.pi-col*math.pi/8,4,'Z')@Matrix.Diagonal((K,K,K,1))@Matrix.Translation((of[0],of[1]+OY,DZ.get(ROWS[row][0],0) if big else 0))
    camera(len(cols)*CW/2,len(rows)*CH/2,len(cols)*CW,len(rows)*CH,PX,NAME,True)
