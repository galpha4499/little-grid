"""python earth-next/art/pack_dead.py OUT after rendering the six sheets."""
from pathlib import Path
import sys
from PIL import Image,ImageFilter
import numpy as np
for name in ('worker','woman','clerk','runner','brute','soldier'):
    sheet=Image.open(Path(sys.argv[1])/f'dead_{name}.png').convert('RGBA')
    assert sheet.size==(1152,768)
    a=np.array(sheet)
    alpha=a[:,:,3]
    shadow=(a[:,:,:3].max(2)<26)&(alpha<250)
    soft=np.asarray(Image.fromarray(np.where(shadow,alpha,0)).filter(ImageFilter.GaussianBlur(1.25)))
    a[shadow,:3]=[20,26,30]
    y,x=np.indices(alpha.shape)
    fade=np.clip(np.minimum.reduce([x%72,71-x%72,y%64,63-y%64])/5,0,1)
    alpha[shadow]=(soft*fade)[shadow]
    cells=alpha.reshape(12,64,16,72)
    print(name,cells.max((1,3)).min(),cells[:,[0,-1]].max(),cells[:,:,:,[0,-1]].max())
    assert cells.max((1,3)).min()==255
    Image.fromarray(a).save(Path(__file__).resolve().parents[1]/f'dead_{name}.webp',quality=92,method=5)
