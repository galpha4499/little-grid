import sys;sys.path.insert(0,'/tmp/round-one-assets/bake')
from dae import *;from PIL import Image,ImageDraw
T=ART+'textures/skins/'
def comps(P,F):
    q=np.unique(np.round(P,3),axis=0,return_inverse=True)[1].ravel();par=list(range(q.max()+1))
    def fi(a):
        while par[a]!=a:par[a]=par[par[a]];a=par[a]
        return a
    for f in F:
        for b in f[1:]:par[fi(q[f[0]])]=fi(q[b])
    return np.array([fi(q[f[0]]) for f in F])
def posmap(P,F,U,N,sel=None):
    'rest position painted over the texture'
    M=np.full((N,N,3),np.nan);k=0
    for i,f in enumerate(F):
        u=U[k:k+len(f)]*[N,-N]+[0,N];k+=len(f)
        if sel is not None and not sel[i]:continue
        for t in range(1,len(f)-1):
            a=u[[0,t,t+1]];p=P[[f[0],f[t],f[t+1]]]
            lo=np.maximum(np.floor(a.min(0)-1).astype(int),0);hi=np.minimum(np.ceil(a.max(0)+2).astype(int),N)
            if (hi<=lo).any():continue
            yy,xx=np.mgrid[lo[1]:hi[1],lo[0]:hi[0]];X=np.stack([xx+.5,yy+.5],-1)
            m=np.array([a[1]-a[0],a[2]-a[0]]).T
            if abs(np.linalg.det(m))<1e-6:continue
            w=(X-a[0])@np.linalg.inv(m).T;w=np.concatenate([1-w.sum(-1,keepdims=True),w],-1)
            s=w.min(-1)>-.04;M[lo[1]:hi[1],lo[0]:hi[0]][s]=(w@p)[s]
    return M
if __name__=='__main__':
    P,F,U,sk,W=load('meshes/skeletal/elephant_asian_armored_01.dae').mesh()[0]
    c=comps(P,F)
    k=0;st=np.cumsum([0]+[len(f) for f in F])
    for g,n in zip(*np.unique(c,return_counts=True)):
        v=np.concatenate([P[F[i]] for i in np.where(c==g)[0]]);u=np.concatenate([U[st[i]:st[i+1]] for i in np.where(c==g)[0]])
        print(g,n,np.round(v.min(0),2),np.round(v.max(0),2),'uv',np.round([u[:,0].min(),1-u[:,1].max(),u[:,0].max(),1-u[:,1].min()],2))
    S=Image.new('RGB',(1800,520));x=y=0
    for n in 'maur_face_a maur_face_b maur_face_c maur_face_d pers_face_a pers_face_b pers_face_i pers_face_j indian_face_a indian_face_b'.split():
        import os
        f=T+'props/head/'+n+('.png' if os.path.exists(T+'props/head/'+n+'.png') else '.dds')
        S.paste(Image.open(f).convert('RGB').resize((250,250)),(x%1750,y));x+=250;y=260*(x//1750)
    S.save('/tmp/round-one-assets/out/faces.png')
