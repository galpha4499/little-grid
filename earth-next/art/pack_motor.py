"""Pack the vehicle render using the slate shadow filter and team mask."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
here = Path(__file__).resolve().parent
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

# Each 128px cell has extra side room in Cycles so long shadows never
# contaminate the adjacent bearing. Feather the shadow at the final crop.
raw = np.asarray(Image.open(here/'motor.png'))
assert raw.shape == (1536, 3072, 4)
crop = raw.reshape(1536,16,192,4)[:,:,32:160].reshape(1536,2048,4)
a = clean(Image.fromarray(crop), 1.4)
x = np.arange(2048) % 128
fade = np.minimum(1, np.minimum(x, 127-x)/8)
assert a[:,fade<1,3].max() < 200
a[...,3] = a[...,3]*fade
sheet = Image.fromarray(np.concatenate([a, red(a)]))
# Re-encoding the approved tracked rows with a lossy codec changes pixels,
# including colours under alpha. Restore them last, then encode exactly.
target = here.parent/'base/motor.webp'
approved = Image.open(target).convert('RGBA')
assert approved.size == sheet.size
for start in (2,14):
    rect = (0,128*start,2048,128*(start+3))
    sheet.paste(approved.crop(rect),rect)
sheet.save(target,lossless=True,exact=True,method=5)

# The deck aircraft has no ground plane or cast shadow. Do not run clean()
# on its thin rotor edges, which can be mistaken for the shadow catcher.
rig = np.asarray(Image.open(here/'rigcopter.png'))
assert rig.shape == (64,1024,4)
cells = rig.reshape(64,16,64,4)
assert max(cells[[0,-1],:,:,3].max(),cells[:,:,[0,-1],3].max()) == 0
Image.fromarray(np.concatenate([rig,red(rig)])).save(
    here.parent/'rigcopter.webp',lossless=True,method=5)
