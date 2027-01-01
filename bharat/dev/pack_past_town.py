"""Pack the six original generated architectural concepts into the existing 132×180 town cell contract."""
from pathlib import Path
from PIL import Image,ImageFilter
import numpy as np
root=Path('bharat')
src=Image.open(root/'dev/past-town-source.webp').convert('RGBA')
assert src.size==(1536,1024), src.size
out=Image.new('RGBA',(132*6,180))
# Each visible sprite stays comparable with the existing town art. All feet
# share y=155, and source cell dimensions stay identical to the modern atlas.
targets=[(75,64),(85,82),(85,88),(87,66),(72,77),(80,98)]
for i,(tw,th) in enumerate(targets):
  col,row=i%3,i//3
  tile=src.crop((col*512,row*512,(col+1)*512,(row+1)*512))
  a=np.array(tile)
  alpha=a[:,:,3]
  hard=np.where(alpha>=155,255,0).astype('uint8')
  ys,xs=np.where(hard)
  if not len(xs): raise ValueError(i)
  # Keep near-edge soft shadows, reject free-floating translucent glow.
  near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2)),dtype=float)/255
  a[:,:,3]=np.minimum(alpha, np.rint(alpha*near)).astype('uint8')
  a[a[:,:,3]<12]=0
  b=(max(0,int(xs.min())-10),max(0,int(ys.min())-10),min(512,int(xs.max())+11),min(512,int(ys.max())+11))
  tile=Image.fromarray(a).crop(b)
  tile.thumbnail((tw,th),Image.Resampling.LANCZOS)
  left=i*132+(132-tile.width)//2
  top=158-tile.height
  out.alpha_composite(tile,(left,top))
out.save(root/'pastTown.webp',format='WEBP',quality=94,method=6)
print('Packed',out.size,(root/'pastTown.webp').stat().st_size)
