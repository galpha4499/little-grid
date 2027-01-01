# Clean the shadow grain and write the game's WebP sheets.  python pack_works.py DIR [works works2 deep belts town walls carts]
import sys
from pathlib import Path
import numpy as np
from PIL import Image
here=Path(__file__).resolve().parent;src=Path(sys.argv[1])
exec((here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("src=Path")[0]+"def clean("+(here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("def clean(")[1].split("def red(")[0])
def soften(im,cw,ch):
    """Fade a shadow that reaches the edge of its cell, so it neither ends in a straight cut nor spills into the next."""
    a=np.asarray(im).astype(float).copy();h,w=a.shape[:2];y,x=np.mgrid[:h,:w]
    ramp=np.clip(np.minimum(np.minimum(x%cw,ch-1-y%ch),y%ch-1)/16,0,1);ramp=ramp*ramp*(3-2*ramp)
    shade=(a[...,:3].max(2)<70)&(a[...,3]<200)
    a[...,3]=np.where(shade,a[...,3]*ramp,a[...,3]);return Image.fromarray(a.astype('uint8'))
def immerse(sheet):
    """Apply water only to the hull layer, leaving both daymarks in clear air."""
    layers=Image.open(src/'deep.png').convert('RGBA')
    if layers.size!=(672,672) or sheet.size!=(1008,672):
        raise ValueError('Render the deep layers at scale 3')
    y,x=np.mgrid[:336,:336]
    # Let local sea colour show through. The lower rails are more diffuse.
    depth=np.clip((y-193)/76,0,1)
    wave=y+.7*np.sin(x*.11+y*.17)+1.3*np.sin(x*.05-y*.09)
    glint=np.maximum(0,np.cos(wave*.73))**6
    for row in (0,336):
        hull=layers.crop((0,row,336,row+336))
        buoy=layers.crop((336,row,672,row+336))
        a=np.asarray(hull,dtype=float)
        a[:,:,:3]=a[:,:,:3]*[.43,.64,.65]+[4,45,63]
        a[:,:,:3]+=glint[:,:,None]*[13,24,24]
        a[:,:,3]*=.74-.29*depth
        wet=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBa')
        near=wet.filter(ImageFilter.GaussianBlur(.9))
        far=wet.filter(ImageFilter.GaussianBlur(2.5))
        wet=Image.composite(far,near,Image.fromarray((255*depth).astype('uint8')))
        shade=Image.new('RGBA',wet.size,(3,49,67))
        shade.putalpha(hull.getchannel('A').filter(ImageFilter.GaussianBlur(12)).point(lambda v:v*.39))
        shade.alpha_composite(wet.convert('RGBA'))
        # Cool reflected skylight on the exposed marker.
        marker=np.array(buoy)
        marker[...,:3]=marker[...,:3]*.65+[32,36,38]
        buoy=Image.fromarray(marker)
        shade.alpha_composite(buoy)
        sheet.paste(shade,(336,row))

# Target "hatches" uses the existing belt sheet as the source for all other
# cells. Save losslessly to avoid a second lossy pass over the original art.
for name in sys.argv[2:] or('works','works2','belts','town','walls','carts'):
    if name in ('deep','works2'):
        p=here.parent/'works2.webp'
        # A deep-only pass preserves the decoded pixels of both adjacent columns.
        im=Image.open(p).convert('RGBA') if name=='deep' else Image.fromarray(clean(Image.open(src/'works2.png'),2.2))
        immerse(im)
        im.save(p,lossless=True,method=6)
        print(name,im.size,p.stat().st_size)
        continue
    if name=='hatches':
        p=here.parent/'belts.webp'
        im=Image.open(p).convert('RGBA')
        rendered=Image.fromarray(clean(Image.open(src/'belts.png'),1.2))
        if im.size!=rendered.size or im.size!=(2688,336):
            raise ValueError('Unexpected belt sheet dimensions')
        bounds=(8*112,224,12*112,336)
        im.paste(rendered.crop(bounds),bounds)
        im.save(p,lossless=True,exact=True,method=6)
        print(name,im.size,p.stat().st_size)
        continue
    im=Image.open(src/(name+'.png')).convert('RGBA') if name[:5]=='robot' else Image.fromarray(clean(Image.open(src/(name+'.png')),2.2 if name[:5]=='works' else 1.2));im=soften(im,96,112) if name=='walls' else im;p=here.parent/(name+'.webp');im.save(p,quality=90,alpha_quality=95,method=6);print(name,im.size,p.stat().st_size)
