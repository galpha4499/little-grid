from pathlib import Path
from PIL import Image,ImageFilter
import numpy as np,json
P=Path('/tmp/umayyad-grand-camp')
for mode in ('camp','outpost','burned'):
 raw=P/(mode+'-raw.png')
 if not raw.exists():continue
 a=np.array(Image.open(raw).convert('RGBA'));hard=np.where(a[:,:,3]>=155,255,0).astype('u1');yy,xx=np.where(hard);assert len(xx)
 assert xx.min()>0 and yy.min()>0 and xx.max()<a.shape[1]-1 and yy.max()<a.shape[0]-1,(mode,xx.min(),yy.min(),xx.max(),yy.max())
 near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(57)).filter(ImageFilter.GaussianBlur(4)),float)/255
 a[:,:,3]=np.minimum(a[:,:,3],np.rint(a[:,:,3]*near)).astype('u1');a[a[:,:,3]<12]=0
 ya,xa=np.where(a[:,:,3]>0)
 x0,y0,x1,y1=max(0,xa.min()-2),max(0,ya.min()-2),min(a.shape[1],xa.max()+3),min(a.shape[0],ya.max()+3)
 sprite=Image.fromarray(a).crop((x0,y0,x1,y1));sprite.save(P/(mode+'.webp'),quality=94,method=6,alpha_quality=95)
 ax,ay=(171,210) if mode=='outpost' else (306,336)
 meta={'px':3,'width':sprite.width,'height':sprite.height,'anchorX':ax-int(x0),'anchorY':ay-int(y0),'groundRadius':{'x':43 if mode=='outpost' else 84,'y':24.7 if mode=='outpost' else 48.2},'camera':'35-degree native camera, sunlight from right, original game light','note':'decorative original Blender camp; no gameplay change'}
 (P/(mode+'.json')).write_text(json.dumps(meta,indent=2))
 print(mode,meta,'bytes',(P/(mode+'.webp')).stat().st_size)
