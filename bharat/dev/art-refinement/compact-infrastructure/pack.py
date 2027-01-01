from pathlib import Path
from PIL import Image,ImageFilter
import numpy as np,json
for k,file in [('coal','period-coal'),('power','field-generator')]:
 a=np.array(Image.open(k+'-raw.png').convert('RGBA'));assert a.shape==(246,282,4)
 hard=np.where(a[:,:,3]>=155,255,0).astype('u1');yy,xx=np.where(hard)
 assert len(xx) and 0<xx.min()<xx.max()<281 and 0<yy.min()<yy.max()<245
 near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(2)),float)/255
 a[:,:,3]=np.minimum(a[:,:,3],np.rint(a[:,:,3]*near)).astype('u1');a[a[:,:,3]<12]=0
 Image.fromarray(a).save(file+'.webp',quality=94,method=6,alpha_quality=95)
 crop=[int(xx.min())-3,int(yy.min())-3,int(xx.max()-xx.min())+7,int(yy.max()-yy.min())+7]
 Path(file+'.json').write_text(json.dumps({'width':282,'height':246,'px':3,'anchorX':141,'anchorY':123,'iconCrop':crop,'note':'Original decorative art. Same resource/energy lot and ground anchor.'},indent=2))
 print(k,Path(file+'.webp').stat().st_size,crop)
