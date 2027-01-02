"""Pack the original transparent temple render in the existing town atlas contract."""
from PIL import Image,ImageFilter
import numpy as np,os
from pathlib import Path
P=Path(os.environ.get('TEMPLE_OUTPUT_DIR',Path(__file__).resolve().parent));a=np.array(Image.open(P/'temple-raw.png').convert('RGBA'));hard=np.where(a[:,:,3]>=155,255,0).astype('u1');yy,xx=np.where(hard);assert len(xx);near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2)),float)/255;a[:,:,3]=np.minimum(a[:,:,3],np.rint(a[:,:,3]*near)).astype('u1');a[a[:,:,3]<12]=0;im=Image.fromarray(a).crop((max(0,xx.min()-10),max(0,yy.min()-10),min(a.shape[1],xx.max()+11),min(a.shape[0],yy.max()+11)));im.thumbnail((122,150),Image.Resampling.LANCZOS);sheet=Image.new('RGBA',(132,180));sheet.alpha_composite(im,((132-im.width)//2,158-im.height));sheet.save(P/'deviTemple.webp',format='WEBP',quality=94,method=6);print(sheet.size,sheet.getbbox(),(P/'deviTemple.webp').stat().st_size)
