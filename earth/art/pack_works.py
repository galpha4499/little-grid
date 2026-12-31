# Clean the shadow grain and write the game's WebP sheets.  python pack_works.py DIR [works works2 belts town walls carts]
import sys
from pathlib import Path
import numpy as np
from PIL import Image
here=Path(__file__).resolve().parent;src=Path(sys.argv[1])
exec((here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("src=Path")[0]+"def clean("+(here.parents[1]/'little-front-v7'/'art'/'pack_slate.py').read_text().split("def clean(")[1].split("def red(")[0])
for name in sys.argv[2:] or('works','works2','belts','town','walls','carts'):
    im=Image.open(src/(name+'.png')).convert('RGBA') if name[:5]=='robot' else Image.fromarray(clean(Image.open(src/(name+'.png')),2.2 if name[:5]=='works' else 1.2));p=here.parent/(name+'.webp');im.save(p,quality=90,alpha_quality=95,method=6);print(name,im.size,p.stat().st_size)
