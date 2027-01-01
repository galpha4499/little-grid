import xml.etree.ElementTree as ET,numpy as np,re
NS='{http://www.collada.org/2005/11/COLLADASchema}'
ART='/tmp/zad/src/binaries/data/mods/public/art/'
def strip(r):
    for e in r.iter():
        if '}' in e.tag:e.tag=e.tag.split('}')[1]
    return r
def nums(t):return np.array((t or '').split(),float)
def local(n):
    M=np.eye(4)
    for c in n:
        v=None
        if c.tag=='matrix':v=nums(c.text).reshape(4,4)
        elif c.tag=='translate':v=np.eye(4);v[:3,3]=nums(c.text)
        elif c.tag=='scale':v=np.diag([*nums(c.text),1])
        elif c.tag=='rotate':
            x,y,z,a=nums(c.text);a=np.radians(a);l=np.hypot(np.hypot(x,y),z) or 1;k=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])/l
            v=np.eye(4);v[:3,:3]+=np.sin(a)*k+(1-np.cos(a))*k@k
        if v is not None:M=M@v
    return M
CACHE={}
MOD={}
class Dae:
    def __init__(s,f):
        s.r=strip(ET.parse((ART if __import__('os').path.exists(ART+f) else '/tmp/mill/art/')+f).getroot());u=s.r.find('.//up_axis');s.yup=u is not None and u.text.strip()=='Y_UP'
        s.id={e.get('id'):e for e in s.r.iter() if e.get('id')}
        s.nodes=[];
        def walk(n,p):
            i=len(s.nodes);s.nodes.append((n,p,local(n)))
            for c in n.findall('node'):walk(c,i)
        for n in s.r.find('.//library_visual_scenes/visual_scene').findall('node'):walk(n,-1)
        s.anim={}
        for c in s.r.iter('channel'):
            nid,_,ch=c.get('target').partition('/')
            if ch.split('.')[0] not in('transform','matrix'):continue
            sp=s.id[c.get('source')[1:]];q={i.get('semantic'):i.get('source')[1:] for i in sp.findall('input')}
            o=nums(s.id[q['OUTPUT']].find('float_array').text)
            if o.size%16:continue
            s.anim[nid]=(nums(s.id[q['INPUT']].find('float_array').text),o.reshape(-1,4,4))
        s.dur=max([a[0][-1] for a in s.anim.values()],default=0);s.t0=min([a[0][0] for a in s.anim.values()],default=0)
    def src(s,i):
        e=s.id[i.lstrip('#')]
        if e.tag=='vertices':e=s.id[e.find("input[@semantic='POSITION']").get('source')[1:]]
        st=int(e.find('.//accessor').get('stride') or 1);return nums(e.find('float_array').text).reshape(-1,st)
    def pose(s,f=None):
        'World matrix of every node by name; f is 0..1 through the clip.'
        W=[];out={}
        for n,p,L in s.nodes:
            a=s.anim.get(n.get('id'))
            if f is not None and a:
                T,O=a;t=s.t0+f*(s.dur-s.t0);j=int(np.clip(np.searchsorted(T,t)-1,0,max(0,len(T)-2)))
                if len(T)>1:
                    k=np.clip((t-T[j])/max(1e-9,T[j+1]-T[j]),0,1);L=O[j]*(1-k)+O[j+1]*k
                else:L=O[0]
            R=MOD.get(n.get('name') or n.get('id'))
            if R is not None and f is not None:L=L@R
            M=L if p<0 else W[p]@L;W.append(M);out[n.get('name') or n.get('id')]=M;out.setdefault(n.get('sid'),M)
        return out
    def mesh(s):
        'vertices, faces, per corner uv, skin, node matrix'
        res=[]
        for n,(e,p,L) in enumerate(s.nodes):
            W=s._w(n);ig=e.find('instance_geometry');ic=e.find('instance_controller')
            if ig is not None:g=s.id[ig.get('url')[1:]];sk=None
            elif ic is not None:
                c=s.id[ic.get('url')[1:]].find('skin');g=s.id[c.get('source')[1:]]
                B=c.find('bind_shape_matrix');B=nums(B.text).reshape(4,4) if B is not None else np.eye(4)
                jn={i.get('semantic'):i.get('source') for i in c.find('joints').findall('input')}
                ne=s.id[jn['JOINT'][1:]];names=(ne.find('Name_array') if ne.find('Name_array') is not None else ne.find('IDREF_array')).text.split()
                inv=s.src(jn['INV_BIND_MATRIX']).reshape(-1,4,4);vw=c.find('vertex_weights');wi={i.get('semantic'):(int(i.get('offset')),i.get('source')) for i in vw.findall('input')}
                w=s.src(wi['WEIGHT'][1])[:,0];cnt=nums(vw.find('vcount').text).astype(int);v=nums(vw.find('v').text).astype(int).reshape(-1,2)
                A=np.zeros((len(cnt),len(names)));A[np.repeat(np.arange(len(cnt)),cnt),v[:,wi['JOINT'][0]]]+=w[v[:,wi['WEIGHT'][0]]];A/=np.maximum(A.sum(1,keepdims=True),1e-9)
                sk=(names,inv@B,A)
            else:continue
            P=None;F=[];U=[]
            for t in ('triangles','polylist','polygons'):
                for q in g.iter(t):
                    inp={};
                    for i in q.findall('input'):inp.setdefault(i.get('semantic'),(int(i.get('offset')),i.get('source')))
                    st=1+max(int(i.get('offset')) for i in q.findall('input'));P=s.src(inp['VERTEX'][1])
                    uv=s.src(inp['TEXCOORD'][1]) if 'TEXCOORD' in inp else None
                    polys=[]
                    if t=='polygons':polys=[nums(x.text).astype(int).reshape(-1,st) for x in q.findall('p')]
                    else:
                        a=nums(q.find('p').text).astype(int).reshape(-1,st);vc=[3]*(len(a)//3) if t=='triangles' else nums(q.find('vcount').text).astype(int);k=0
                        for c_ in vc:polys.append(a[k:k+c_]);k+=c_
                    for a in polys:
                        f=a[:,inp['VERTEX'][0]]
                        if len(set(f))<3:continue
                        F.append(f.tolist());U+=(uv[a[:,inp['TEXCOORD'][0]]][:,:2] if uv is not None else np.zeros((len(a),2))).tolist()
            res.append((P,F,np.array(U),sk,W))
        return res
    def _w(s,i):
        n,p,L=s.nodes[i];return L if p<0 else s._w(p)@L
def load(f):
    if f not in CACHE:CACHE[f]=Dae(f)
    return CACHE[f]
Y=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])
def parts(f,anim=None,t=0,root=np.eye(4)):
    'Deformed meshes in world space and a lookup for the attach points.'
    d=load(f);out=[];post=None
    for P,F,U,sk,W in d.mesh():
        H=np.c_[P,np.ones(len(P))]
        if sk:
            pose=load(anim).pose(t) if anim else d.pose();names,IB,A=sk
            M=np.stack([(pose.get(n) if n in pose else np.eye(4))@i for n,i in zip(names,IB)])
            V=np.einsum('vj,jab,vb->va',A,M,H);post=pose
        else:V=H@W.T
        if d.yup:V=V@Y.T
        out.append(((V@root.T)[:,:3],F,U))
    return out,post
