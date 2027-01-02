"""Pack the residence in the existing house cell/ground anchor contract."""
from PIL import Image,ImageFilter
import numpy as np
from pathlib import Path
import sys
p=Path(sys.argv[1]);out=Path(sys.argv[2]);a=np.array(Image.open(p).convert('RGBA'))
hard=np.where(a[:,:,3]>=155,255,0).astype('u1');ys,xs=np.where(hard);assert len(xs)
near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2)),float)/255
a[:,:,3]=np.minimum(a[:,:,3],np.rint(a[:,:,3]*near)).astype('u1')
# Baked floor shadow is softened to match the existing period house cast shadows.
lum=a[:,:,:3]@np.array([.2126,.7152,.0722]);shade=(lum<52)&(a[:,:,3]<250)
a[:,:,3][shade]=np.rint(a[:,:,3][shade]*.62).astype('u1');a[a[:,:,3]<12]=0
im=Image.fromarray(a).crop((max(0,xs.min()-10),max(0,ys.min()-10),min(a.shape[1],xs.max()+11),min(a.shape[0],ys.max()+11)))
# Opaque residence body remains inside the prior house width; extra cell width accommodates its directional shadow.
im.thumbnail((100,108),Image.Resampling.LANCZOS);sheet=Image.new('RGBA',(132,180))
# Centre the physical house, not its leftward shadow; ground contact is y158.
q=np.asarray(im);lum=q[:,:,:3]@np.array([.2126,.7152,.0722]);body=(q[:,:,3]>220)&(lum>40);by,bx=np.where(body);assert len(bx)
left=int(round(66-(bx.min()+bx.max()+1)/2));top=158-im.getbbox()[3]
assert left>=0 and left+im.width<=132 and top>=0
sheet.alpha_composite(im,(left,top));sheet.save(out,format='WEBP',quality=94,method=6)
assert sheet.size==(132,180);print(sheet.size,sheet.getbbox(),out.stat().st_size)
