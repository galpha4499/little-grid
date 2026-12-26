# Clean the shadow grain and write the game's WebP sheets.  python pack_slate.py DIR build cities motor
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
src=Path(sys.argv[1]);here=Path(__file__).parent
def clean(im,blur=2.2):
    a=np.asarray(im.convert('RGBA')).astype('f4');al=a[...,3];sh=(al<250)&(a[...,:3].max(-1)<26)
    f=lambda v:np.asarray(Image.fromarray(v.astype('u1')).filter(ImageFilter.GaussianBlur(blur))).astype('f4')
    s=f(np.where(sh,al,0))/np.maximum(f(sh*255)/255,.02);a[...,3]=np.where(sh,np.maximum(0,s-9)*1.05,al);a[...,:3]=np.where(sh[...,None],[20,26,30],a[...,:3])
    # Close pinholes where the ground would shine through a shadow.
    m=Image.fromarray(a[...,3].clip(0,255).astype('u1'));c=np.asarray(m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))).astype('f4');hole=(a[...,3]<c-24)&(a[...,3]<120)
    a[...,3]=np.where(hole,c,a[...,3]);a[...,:3]=np.where(hole[...,None],[20,26,30],a[...,:3]);return a.clip(0,255).astype('u1')
def red(a):
    a=a.astype('f4');r,g,b=a[...,0].copy(),a[...,1].copy(),a[...,2].copy();k=(a[...,3]>0)&(b-g>=20)&(g-r>=12)&(b-r>=48);w=np.where(k,np.minimum(1,np.minimum((b-r-48)/38,(b-g-20)/20)),0)
    a[...,0]=r+(b-r)*w;a[...,1]=g+(r+.23*(b-r)-g)*w;a[...,2]=b+(r+.10*(b-r)-b)*w;return a.clip(0,255).astype('u1')
for name in sys.argv[2:]:
    a=clean(Image.open(src/(name+'.png')),1.4 if name=='motor' else 2.2)
    if name=='motor':a=np.concatenate([a,red(a)],0)
    im=Image.fromarray(a);im.save(here/(name+'.webp'),quality=90,alpha_quality=95,method=6);print(name,im.size,(here/(name+'.webp')).stat().st_size)
