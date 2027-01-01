# Repaints the 0 A.D. textures to Astra's line-up, painting by position on the body.
import sys;sys.path.insert(0,'/tmp/round-one-assets/bake');sys.path.insert(0,'/tmp/round-one-assets/w')
from dae import *;from pm import *;from PIL import ImageFilter
import numpy as np
rng=np.random.default_rng(7);O='/tmp/round-one-assets/bake/n_'
def ld(n,N):
    im=Image.open(T+n).convert('RGBA');a=np.asarray(im.resize((N,N),Image.LANCZOS)).astype(float);return a[...,:3],1-a[...,3]/255
def sv(c,n):Image.fromarray(np.clip(c,0,255).astype('u1')).save(O+n)
def im8(m):return Image.fromarray((np.clip(m,0,1)*255).astype('u1'))
def bl(m,r):return np.asarray(im8(m).filter(ImageFilter.GaussianBlur(r)))/255.
def grow(m,k):return np.asarray(im8(m).filter(ImageFilter.MaxFilter(k)))>127
def blc(c,r):return np.asarray(Image.fromarray(np.clip(c,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype(float)
L=lambda c:(c@[.3,.59,.11])[...,None]/255
MAROON=np.array((86,37,33.));GOLD=np.array((136,106,62.))
def noise(N,s):
    a=rng.random((N//s+2,N//s+2));return np.asarray(Image.fromarray((a*255).astype('u1')).resize((N,N),Image.BICUBIC))/255.
# ---- elephant
N=1024;c,m=ld('skeletal/maur/elephant_archer.png',N);yy,xx=np.mgrid[:N,:N]
V=parts('meshes/skeletal/elephant_asian_armored_01.dae')[0][0];P,F,U=V;g=comps(load('meshes/skeletal/elephant_asian_armored_01.dae').mesh()[0][0],F);body=g==np.bincount(g).argmax()
pm=posmap(P,F,U,N,body);np.save('/tmp/round-one-assets/out/pm.npy',pm)
bad=np.zeros((N,N),bool)
for x0,y0,x1,y1 in((130,495,228,640),(600,455,750,725),(805,110,965,360),(55,862,260,942),(590,862,800,942)):
    r=np.zeros((N,N),bool);r[y0:y1,x0:x1]=1
    bad|=r if y0>860 else (r&grow((m>.12)|(L(c)[...,0]-bl(L(c)[...,0],14)>.09),13))
bad|=(yy<480)&(xx>160)&(xx<665)&(yy<494)      # old painted cloth, under the new drape
bad|=(L(c)[...,0]>.72)&(yy<330)&(xx<720);bad=grow(bad,7)
bad|=(xx>385)&(xx<450)&(yy<705)                   # old girth strap
# fill from the hide around, then lay real wrinkles over it
low=c.copy();w=(~bad).astype(float)
for r in(6,14,30,60,120):
    num=blc(c*w[...,None],r);den=np.asarray(im8(w).filter(ImageFilter.GaussianBlur(r)))/255.;k=bad&(den>.12)
    if r==6:done=~bad;
    sel=k&~done;low[sel]=(num/np.maximum(den,.01)[...,None])[sel];done|=sel
low[~done]=np.median(c[~bad&(xx<800)&(yy>300)],0)
src=c[560:690,250:385];hp=src-blc(src,8);ty=np.tile(np.concatenate([np.concatenate([hp,hp[:,::-1]],1),np.concatenate([hp[::-1],hp[::-1,::-1]],1)],0),(5,5,1))[:N,:N]
fe=bl(bad.astype(float),3)[...,None];hide=c*(1-fe)+(blc(low,4)+ty*.6)*fe
gy=L(hide)*255;hide=(gy+(hide-gy)*.35)*np.array([.70,.66,.63]);hide*=(1+.16*(noise(N,90)-.5)+.1*(noise(N,24)-.5))[...,None]
# dust on the feet, pink-grey freckles on trunk and ears
z=np.nan_to_num(pm[...,2],nan=9);y=np.nan_to_num(pm[...,1],nan=9);x=np.abs(np.nan_to_num(pm[...,0],nan=9))
du=np.clip((2.2-z)/2.2,0,1)[...,None]*.38;hide=hide*(1-du)+np.array((118,98,74.))*L(hide)/.42*du
# ivory
iv=(xx>825)&(xx<935)&(yy>640)&(yy<965);hide=np.where(iv[...,None],np.array((206,194,168.))*(1-.25*np.clip((yy-640)/320,0,1)[...,None])*(1+.06*(noise(N,16)-.5)[...,None]),hide)
# forehead cloth: a shield shape with a gold rim and a small boss
zt,zb=7.9,5.75
def cap(s):
    t=np.clip((z-zb+s*.9)/(zt-zb),0,1);return (x<(1.02+s)*t**.62)&(z>zb-s)&(y<-3.55)&(z<9)
CAP=dict(z=(np.nanmin(pm[...,2]),np.nanmax(pm[...,2])));print(CAP)
o=hide.copy();a=cap(.0);b=cap(-.10);d=cap(-.17);f=cap(-.24)
sh=(.75+.5*noise(N,10))[...,None]
o=np.where(a[...,None],GOLD*sh,o);o=np.where(b[...,None],MAROON*sh,o);o=np.where(d[...,None],GOLD*.95*sh,o);o=np.where(f[...,None],MAROON*1.05*sh,o)
boss=(x**2+(z-6.95)**2)<.17**2;o=np.where((boss&(y<-3.55))[...,None],GOLD*1.35,o)
sv(o,'hide.png')
# gear: collar, bell
ge=np.broadcast_to(MAROON*.8,(N,N,3))*(.8+.4*noise(N,12))[...,None];ge=np.where(((xx<400+6)|(xx>438-6))[...,None],GOLD*.9,ge);br=(xx<200)&(yy<200);ge=np.where(br[...,None],c*np.array([.8,.72,.6]),ge);sv(ge,'gear.png')
# ---- the saddle cloth, u along the back, v down the side
H,Wd=640,512;v,u=np.mgrid[:H,:Wd];t=np.broadcast_to(MAROON,(H,Wd,3)).copy()
def band(d0,d1,top=False):
    e=np.minimum(np.minimum(u,Wd-1-u),(H-56)-v);return (e>=d0)&(e<d1)
di=(((u+v)%56<5)|((u-v)%56<5));fl=(((u+v+28)%56-28)**2+((u-v+28)%56-28)**2)<60
inn=band(74,999);t[di&inn]=GOLD*.5+MAROON*.25;t[fl&inn]=GOLD*.8
ed=band(6,58);sq=((u//22+v//22)%2==0);t[ed]=MAROON*.72;t[ed&sq&band(20,44)]=GOLD*.62
for q in((0,7),(50,58),(68,73)):t[band(*q)]=GOLD
t[band(10,15)]=np.array((44,74,118.))
fr=v>=H-56;t[fr]=GOLD*.9;t[fr&(u%9<3)]=GOLD*.38;t[v>=H-56+44]*=.8
def n2(s):return np.asarray(Image.fromarray((rng.random((H//s+2,Wd//s+2))*255).astype('u1')).resize((Wd,H),Image.BICUBIC))/255.
fold=1+.13*np.sin(u/Wd*2*np.pi*3.5+1.5*n2(160))*np.clip(v/H*1.4-.2,0,1);t*=(fold*(.82+.3*n2(7))*(1-.18*n2(70)))[...,None];du=np.clip((v-H*.62)/H,0,1)[...,None]*.9;t=t*(1-du)+np.array((112,88,62.))*du;sv(t,'drape.png')
# ---- men
N=512
def man(mesh,src,out,skin,chest,sash,leg,zs,cuff,blue=True,zleg=None):
    c,m=ld('skeletal/maur/'+src,N);P,F,U=parts('meshes/skeletal/new/%s.dae'%mesh)[0][0];pm=posmap(P,F,U,N);z=np.nan_to_num(pm[...,2],nan=9);yy,xx=np.mgrid[:N,:N]
    o=c*np.array(skin);tor=(yy>=126)&(yy<297);cl=yy>=356;cb=c
    s2,_=ld('skeletal/maur/skirt_01_01.png',N)
    if chest is not None:o=np.where(tor[...,None],np.array(chest)*np.clip(L(c)/.5,.3,1.5),o)
    f=np.clip(L(s2)/.72,.35,1.25) ;k=cl;o=np.where(k[...,None],np.array(leg)*f*(1+.15*(noise(N,8)-.5))[...,None],o)
    if zleg:
        sk=c[20:110,10:200].mean((0,1))*np.array(skin);lo=cl&(z<zleg);o=np.where(lo[...,None],sk*(.85+.3*noise(N,12))[...,None],o)
        cu=cl&(z>=zleg)&(z<zleg+.1);o=np.where(cu[...,None],np.array(leg)*.62,o)
    ss=(yy>=296)&(yy<358);o=np.where(ss[...,None],np.array(sash)*np.clip(L(ld('skeletal/maur/skirt_leather_01_01.png',N)[0])/.7,.35,1.3)*(.8+.4*noise(N,6))[...,None],o)
    if blue:b=(yy>=345)&(yy<358);o=np.where(b[...,None],np.array((44,78,130.)),o)
    sv(o,out)
man('m_pants_loose_02','skirt_leather_01_01.png','spear.png',(.74,.68,.64),None,(112,46,34),(182,168,142),(2.05,2.4),1,True,.92)
P,F,U=parts('meshes/skeletal/new/m_pants_loose_02.dae')[0][0];lg=np.array([P[f][:,2].mean()<1.97 and abs(P[f][:,0]).max()<.7 for f in F]);pm=posmap(P,F,U,N,lg)
x,y,z=[np.nan_to_num(pm[...,i],nan=1.5) for i in range(3)];an=np.arctan2(y-.05,abs(x)-.34)
fo=1+.20*np.sin(an*7+z*3)+.10*np.sin(an*13-z*9);ck=(.72+.28*np.clip((z-.95)/.35,0,1))
sk=np.array((112,72,50.))*(.88+.24*noise(N,10))[...,None];du=np.clip((.8-z)/.8,0,1)[...,None]*.3;sk=sk*(1-du)+np.array((116,94,68.))*du
cw=np.array((182,168,142.))*(fo*ck*(.9+.2*noise(N,7)))[...,None]
o=np.where((z<.93)[...,None],sk,cw);o=np.where(((z>=.93)&(z<1.02))[...,None],np.array((120,108,88.)),o);sv(o,'legs.png')
man('m_tunic_short','skirt_leather_01_01.png','guard.png',(.74,.68,.64),(96,84,70),(84,38,30),(104,78,58),(2.05,2.4),0,False)
man('m_tunic_short','tunic_leather_01_01.png','mahout.png',(.74,.68,.64),(176,158,128),(112,46,34),(188,176,152),(2.05,2.4),0,False)
def dye(c,rgb,r):return np.array(rgb)*np.clip(L(c)/r,.3,1.45)
c,_=ld('props/helmet/maur_inf_turban_a.png',256);r=max(.2,float(np.median(L(c))))
for n,q in(('saffron',(170,118,52)),('white',(186,174,152)),('red',(112,44,36))):sv(dye(c,q,r)*(.85+.3*noise(256,6))[...,None],'turban_%s.png'%n)
c,_=ld('props/helmet/maur_helmet_metal_a.png',256);sv(L(c)*255*np.array((.62,.58,.53)),'iron.png')
c,_=ld('props/maur_props_1.png',512);s=(c.max(-1)-c.min(-1))[...,None];sv(np.where(s>30,c*np.array([.44,.35,.29]),c*.8),'weapons.png')
c,_=ld('props/head/maur_face_b.png',256);sv(c*np.array((.74,.68,.64)),'face.png')
