# Clothes for the remaining units, painted by position on the body. Run after tex3.py.
src=open('/tmp/round-one-assets/w/tex3.py').read();exec(src.split("# ---- elephant")[0])
MA='/tmp/round-one-assets/millart/textures/skins/'
SK=np.array((118,78,54.));N=512
def body(mesh):
    P,F,U=parts('meshes/skeletal/new/%s.dae'%mesh)[0][0];pm=posmap(P,F,U,N);x,y,z=[np.nan_to_num(pm[...,i],nan=v) for i,v in((0,0),(1,0),(2,2.0))]
    ax=abs(x);arm=(ax>.52+np.clip(3.1-z,0,9)*.22)&(z<3.35)&(z>1.9);an=np.arctan2(y,x)
    return dict(x=x,y=y,z=z,ax=ax,arm=arm,an=an,head=z>3.72)
def folds(b,n=9,a=.18):return 1+a*np.sin(b['an']*n+b['z']*2.2)+a*.55*np.sin(b['an']*(2*n+3)-b['z']*3+1)
def shade(b):return (.86+.28*noise(N,9)*1)*(.94+.12*noise(N,40))
def lay(o,m,col,f=1.):
    f=f if np.ndim(f) else np.full((N,N),float(f));return np.where(m[...,None],np.array(col,float)*f[...,None],o)
def mail(b):return .78+.34*((np.sin(b['z']*58)+np.sin(b['an']*46+np.floor(b['z']*58/np.pi)*1.57))>.1)
def dusty(o,b,top=1.0,k=.4):
    d=np.clip((top-b['z'])/top,0,1)[...,None]*k;return o*(1-d)+np.array((116,94,68.))*d
def base(b,skin=SK):return np.broadcast_to(skin,(N,N,3))*shade(b)[...,None]
# howdah guards: quilted coat with sleeves, maroon edging, dark trousers
def guard():
    b=body('m_armor_tunic_long_sleeves');s=shade(b);z,ax=b['z'],b['ax'];o=base(b);hand=b['arm']&(z<2.3)
    coat=(z>1.25)&~hand;q=.84+.2*(np.sin(b['an']*16)>-.6)*(np.sin(z*16)>-.7);o=lay(o,coat,(104,94,82),s*q*folds(b,6,.08));o=lay(o,z<=1.25,(74,60,48),s)
    o=lay(o,(z>1.25)&(z<1.4),(98,36,30),s);o=lay(o,(ax<.09)&(b['y']<0)&(z>1.3)&(z<3.6),(98,36,30),s);o=lay(o,(z>2.2)&(z<2.42)&~b['arm'],(92,40,30),s*folds(b,11,.1));o=lay(o,b['arm']&(z>=2.3)&(z<2.42),(98,36,30),s);sv(o,'guard2.png')
def mahout():
    b=body('m_armor_tunic_short_sleeves');s=shade(b);z=b['z'];o=base(b);hand=b['arm']&(z<2.35);f=folds(b)
    o=lay(o,(z>1.5)&~hand,(184,172,146),s*f);o=lay(o,(z<=1.5)&(z>.35),(170,156,130),s*f);o=lay(o,(z>2.2)&(z<2.42)&~b['arm'],(104,40,32),s*folds(b,11,.12));sv(o,'mahout2.png')
def archer():
    for n in('spear',):
        a=np.asarray(Image.open(O+n+'.png')).astype(float);yy,xx=np.mgrid[:N,:N];m=(yy>=296)&(yy<345);l=L(a)/max(.05,np.median(L(a)[m]));a=np.where(m[...,None],np.array((166,104,38))*np.clip(l,.4,1.6),a);sv(a,'sarch.png')
def king():
    b=body('m_robe');s=shade(b);z,y,ax=b['z'],b['y'],b['ax'];o=base(b);hand=b['arm']&(z<2.3);f=folds(b,8,.16)
    o=lay(o,~hand,(150,96,44),s*f);br=((np.sin(b['an']*12)*np.sin(z*14))>.72);o=lay(o,~hand&br,(178,138,70),s*f)
    o=lay(o,(z<.35),(196,148,66),s);o=lay(o,(ax<.16)&(y<0)&(z<3.6)&~b['arm'],(112,38,30),s*f);o=lay(o,(ax>=.16)&(ax<.2)&(y<0)&(z<3.6)&~b['arm'],(176,138,72),s)
    o=lay(o,(z>2.2)&(z<2.45)&~b['arm'],(112,38,30),s*folds(b,11,.1));o=lay(o,b['arm']&(z>=2.3)&(z<2.5),(176,138,72),s);col=(z>3.3)&~b['arm'];o=lay(o,col&(z>3.42),(208,164,80),s*(.8+.5*(np.sin(b['an']*22)>0)));sv(o,'king.png')
def sari(n,c,edge):
    b=body('f_dress');s=shade(b);z,x,y=b['z'],b['x'],b['y'];o=base(b,np.array((140,96,68.)));hand=b['arm']&(z<2.72);f=folds(b,12,.09);s=1+(s-1)*.55;c=np.array(c)
    o=lay(o,~hand&(z>.08),c,s*f);o=lay(o,b['arm']&(z>=2.72),c*.72,s);o=lay(o,b['arm']&(z>=2.72)&(z<2.8),edge,s)
    o=lay(o,(z>.08)&(z<.3),edge,s*(.75+.4*(np.sin(b['an']*40)>0)));d=z-(2.25+(x+.35)*1.6)   # the cloth crosses the chest to the left shoulder
    sash=(z>2.2)&~b['arm']&(y<.15);o=lay(o,sash&(d<0)&(d>-.13),edge,s);o=lay(o,sash&(d>=0)&(z<3.45),c*.72,s*folds(b,7,.06))
    o=lay(o,(z>3.45)&~b['arm']&(y<.1),(140,96,68),s);o=lay(o,(z>3.41)&(z<3.47)&~b['arm']&(y<.05),(206,164,84),s*(.7+.6*(np.sin(b['an']*26)>0)))
    pl=(abs(x-.05)<.16)&(y<0)&(z<2.2);o=lay(o,pl,c*1.08,s*(.82+.3*(np.sin(x*75)>0)));o=lay(o,b['arm']&(z>2.36)&(z<2.46),(206,164,84),s);sv(o,n+'.png')
def veil(n,c,edge):
    P,F,U=parts('meshes/props/helmet/byza_coif_full.dae')[0][0];pm=posmap(P,F,U,256);z=np.nan_to_num(pm[...,2],nan=3.6);x=abs(np.nan_to_num(pm[...,0],nan=.2));y=np.nan_to_num(pm[...,1],nan=0)
    a=np.arctan2(y,x);f=(1+.15*np.sin(a*9+z*4))*(.88+.24*noise(256,8));o=np.array(c)*f[...,None];o=np.where((z<3.24)[...,None],np.array(edge)*f[...,None],o);o=np.where(((y<-.16)&(z>3.75))[...,None],np.array(edge)*f[...,None],o);sv(o,n+'.png')
# --- Umayyad
def boots(o,b,s,tr):
    z=b['z'];o=lay(o,(z<1.45)&~b['arm'],tr,s*folds(b,5,.08));return lay(o,(z<.62),(58,42,32),s)
def umail(n,sash,trim,leg,mk=(.95,.93,.90)):
    b=body('m_armor_tunic_long_sleeves');s=shade(b);z=b['z'];o=base(b);hand=b['arm']&(z<2.3);o=boots(o,b,s,leg)
    sk=(z>1.15)&(z<1.5)&~b['arm'];o=lay(o,sk,(96,66,50),s*folds(b));o=lay(o,(z>=1.42)&~hand,np.array((112,112,110))*np.array(mk),s*mail(b))
    o=lay(o,(z>1.36)&(z<1.46)&~b['arm'],trim,s);o=lay(o,(z>2.2)&(z<2.42)&~b['arm'],sash,s*folds(b,11,.1));o=lay(o,b['arm']&(z>=2.3)&(z<2.5),trim,s);sv(dusty(o,b),n+'.png')
def uarch():
    b=body('m_armor_tunic_long_sleeves');s=shade(b);z=b['z'];o=base(b);hand=b['arm']&(z<2.3);f=folds(b,7,.15);o=boots(o,b,s,(70,62,54));o=lay(o,(z>=1.15)&~hand,(136,122,102),s*f)
    o=lay(o,(z>=1.15)&(z<1.27),(112,40,32),s);o=lay(o,(b['ax']<.05)&(b['y']<0)&(z>2.4),(96,80,62),s);o=lay(o,(z>2.18)&(z<2.38)&~b['arm'],(96,34,28),s*folds(b,11,.1));o=lay(o,b['arm']&(z>=2.3)&(z<2.62),(70,50,36),s);sv(dusty(o,b),'uarch.png')
def horse(n,f,mul,sat=1.):
    im=Image.open(T+'skeletal/'+f).convert('RGB');c=np.asarray(im).astype(float);g=L(c)*255;c=g+(c-g)*sat;sv(c*np.array(mul),n+'.png')
guard();mahout();archer();king();sari('surya',(140,104,46),(176,138,72));sari('parimal',(96,35,40),(168,128,66));veil('surya_veil',(140,104,46),(176,138,72));veil('parimal_veil',(96,35,40),(168,128,66))
umail('uspear',(112,36,30),(104,36,30),(70,58,48));umail('uhorse',(112,36,30),(112,36,30),(88,48,40));umail('ucamel',(112,36,30),(96,80,60),(100,86,68),(.8,.78,.76));umail('uqasim',(150,112,52),(170,128,60),(64,48,40),(1.1,1.08,1.05));uarch()
horse('horse_grey','horse_gray.png',(.95,.92,.88));horse('horse_bay','horse_brown.png',(.72,.66,.62));horse('camel','animal_camel_a.png',(1.55,1.5,1.4),.8)
# pale royal elephant, and a richer cloth
a=np.asarray(Image.open(O+'hide.png')).astype(float);yy,xx=np.mgrid[:1024,:1024];iv=(xx>825)&(xx<935)&(yy>640)&(yy<965);red=(a[...,0]-a[...,2]>24)&(pmz:=True)
pm=np.load('/tmp/round-one-assets/out/pm.npy');cz=np.nan_to_num(pm[...,2],nan=9);cy=np.nan_to_num(pm[...,1],nan=9);red&=(cz>5.5)&(cy<-3.5)
g=L(a)*255;p=np.clip(g*1.15+74,0,255)*np.array((1.0,.945,.87));p=np.where((iv|red)[...,None],a,p);p=np.clip(p,0,212);sv(p,'hide_pale.png')
d=np.asarray(Image.open(O+'drape.png')).astype(float);sv(d*np.array((1.12,1.02,.95)),'drape_royal.png')
c=np.asarray(Image.open(T+'props/head/maur_fem_b.png').convert('RGB')).astype(float);sv(c*np.array((.9,.84,.8)),'face_f.png')
c=np.asarray(Image.open(T+'props/head/pers_face_b.png').convert('RGB')).astype(float);sv(c*np.array((.84,.78,.74)),'face_p.png')
for n,q in(('gold',(196,150,68)),('steel',(128,124,118)),('redcloth',(112,36,30)),('leather',(74,52,38))):
    o=np.broadcast_to(np.array(q,float),(256,256,3))*(.82+.36*noise(256,10))[...,None];sv(o,n+'.png')

cc,_=ld('props/helmet/maur_inf_turban_a.png',256);r_=max(.2,float(np.median(L(cc))));sv(np.array((186,132,58.))*np.clip(L(cc)/r_,.3,1.45),'turban_gold.png')
yy,xx=np.mgrid[:256,:256];sv(np.array((110,108,104.))*(.7+.4*((np.sin(xx*.9+(yy//4%2)*1.57)+np.sin(yy*1.57))>.2))[...,None],'mail.png')
