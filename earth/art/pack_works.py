# Clean the shadow grain and write the game's WebP sheets.  python pack_works.py DIR [works works2 belts town walls carts]
import sys
from pathlib import Path
import numpy as np
from PIL import Image
here=Path(__file__).resolve().parent;src=Path(sys.argv[1])
exec((here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("src=Path")[0]+"def clean("+(here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("def clean(")[1].split("def red(")[0])
# Target "hatches" uses the existing belt sheet as the source for all other
# cells. Save losslessly to avoid a second lossy pass over the original art.
for name in sys.argv[2:] or('works','works2','belts','town','walls','carts'):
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
    im=Image.open(src/(name+'.png')).convert('RGBA') if name[:5]=='robot' else Image.fromarray(clean(Image.open(src/(name+'.png')),2.2 if name[:5]=='works' else 1.2));p=here.parent/(name+'.webp');im.save(p,quality=90,alpha_quality=95,method=6);print(name,im.size,p.stat().st_size)
