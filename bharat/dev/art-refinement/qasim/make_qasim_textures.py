"""Qasim derived texture variants, based on the existing attributed mounted textures."""
from pathlib import Path
from PIL import Image
import numpy as np

def generate(bake: Path):
    for source,target,m in [('horse_bay','qasim_horse',(1.34,1.13,1.02)),
                            ('turban_red','qasim_turban',(1.34,1.10,1.10))]:
        a=np.asarray(Image.open(bake/f'n_{source}.png').convert('RGB'),dtype=float)
        Image.fromarray(np.clip(a*np.array(m),0,255).astype('uint8')).save(bake/f'n_{target}.png')
    a=np.asarray(Image.open(bake/'n_uhorse.png').convert('RGB'),dtype=float)
    r,g,bl=a.transpose(2,0,1);m=(r>g*1.45)&(r>bl*1.4);a[m]*=(1.13,1.05,1.)
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(bake/'n_uqasim.png')

if __name__=='__main__':
    import sys
    generate(Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/qasim-study/bake'))
