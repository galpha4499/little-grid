# Clean the shadow grain and write the game's WebP sheets.  python pack_works.py DIR [works works2 belts town walls carts]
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
# Target "hatches" uses the existing belt sheet as the source for all other
# cells. Save losslessly to avoid a second lossy pass over the original art.
for name in sys.argv[2:] or('works','works2','belts','town','walls','carts'):
    if name=='resources':
        # Retain all pixels outside the six pairs, including RGB under alpha.
        p=here.parent/'base'/'build.webp'
        im=Image.open(p).convert('RGBA')
        rendered=Image.open(src/'build.png').convert('RGBA')
        if rendered.size!=im.size or im.size!=(4032,1344):
            raise ValueError('Expected a 12 by 4 building sheet at scale 3')
        for i in (0,1,2,3,4,18):
            for team in (0,1):
                x=i%12*336
                y=(i//12*2+team)*336
                tile=Image.fromarray(clean(rendered.crop((x,y,x+336,y+336))))
                if np.count_nonzero(np.asarray(tile)[...,3]>240)<1000:
                    raise ValueError(f'Missing building {i}, team {team}')
                im.paste(soften(tile,336,336),(x,y))
        im.save(p,lossless=True,exact=True,method=6)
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
