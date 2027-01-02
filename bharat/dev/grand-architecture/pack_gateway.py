"""Package an actual Blender landmark sample and compose at native Singularity scale."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np,json,os
P=Path(os.environ.get('GATEWAY_OUTPUT_DIR',Path(__file__).resolve().parent));game=Path(os.environ.get('BHARAT_ART_ROOT',Path(__file__).resolve().parents[2]))
raw=Image.open(P/'sindhi-grand-gateway-angled.png').convert('RGBA');assert raw.size==(450,492)
a=np.array(raw);hard=np.where(a[:,:,3]>=155,255,0).astype('u1');yy,xx=np.where(hard);assert len(xx)
near=np.asarray(Image.fromarray(hard).filter(ImageFilter.MaxFilter(23)).filter(ImageFilter.GaussianBlur(2)),float)/255
a[:,:,3]=np.minimum(a[:,:,3],np.rint(a[:,:,3]*near)).astype('u1');a[a[:,:,3]<12]=0
x0,y0,x1,y1=max(0,xx.min()-12),max(0,yy.min()-12),min(a.shape[1],xx.max()+13),min(a.shape[0],yy.max()+13)
assert xx.min()>0 and yy.min()>0 and xx.max()<a.shape[1]-1 and yy.max()<a.shape[0]-1
sprite=Image.fromarray(a).crop((x0,y0,x1,y1));sprite.save(P/'sindhi-grand-gateway.webp',quality=94,method=6,alpha_quality=95)
anchor=(225-int(x0),336-int(y0));meta={'px':3,'width':sprite.width,'height':sprite.height,'anchorX':anchor[0],'anchorY':anchor[1],'groundFootprint':{'width':100,'depth':69},'camera':'35-degree original game camera, site rotated -22 degrees','note':'single original transparent decorative civic landmark; no gameplay or unit scale changes'}
(P/'sindhi-grand-gateway.json').write_text(json.dumps(meta,indent=2))
land=Image.open(game/'base/land.webp').convert('RGB');atlas=Image.open(game/'pastTown.webp').convert('RGBA');temple=Image.open(game/'temple.webp').convert('RGBA')
W,H=1400,1600
def scene(z,close=False):
 w,h=370,370;cx,cy=440,430;vw,vh=w/z,h/z
 bx,by=cx-vw/2,cy-vh/2
 sx,sy=land.width/W,land.height/H
 im=land.crop(tuple(round(n) for n in (bx*sx,by*sy,(bx+vw)*sx,(by+vh)*sy))).resize((w,h),Image.LANCZOS).convert('RGBA')
 def place(q,x,y,ox,oy,sz):
  rr=q.resize((max(1,round(q.width*sz*z)),max(1,round(q.height*sz*z))),Image.LANCZOS)
  px,py=round((x-bx)*z-ox*sz*z),round((y-by)*z-oy*sz*z)
  im.alpha_composite(rr,(px,py))
 def tile(i,x,y,k=1):
  q=atlas.crop((i*132,0,i*132+132,180))
  place(q,x,y,66,114,k/3)
 # Existing game assets around the new civic entrance. Temple remains a separate landmark.
 props=[(0,375,382,1.0),(1,500,392,1.0),(3,365,424,.92),(1,516,437,.92),(0,367,468,1.04),(0,518,473,.90),(4,495,490,.88)]
 # Civic plaza paths: use subtle period earth tracks, not asphalt.
 p=Image.new('RGBA',(w,h));g=ImageDraw.Draw(p)
 def pt(x,y):return ((x-bx)*z,(y-by)*z)
 for _,x,y,_ in props:
  g.line([pt(440,446),pt(x,y)],fill=(171,145,102,65),width=max(1,round(2.7*z)))
 im=Image.alpha_composite(im,p)
 items=[(y,'tile',(i,x,y,k)) for i,x,y,k in props]+[(423,'gate',()),(384,'temple',())]
 for y,typ,args in sorted(items,key=lambda t:t[0]):
  if typ=='tile':tile(*args)
  elif typ=='temple':place(temple,466,376,66,114,.82/3)
  elif typ=='gate':place(sprite,440,423,anchor[0],anchor[1],1/3)
 return im.convert('RGB')
im=Image.new('RGB',(390,844),'#1a201b');d=ImageDraw.Draw(im)
f=lambda p,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',p)
def text(x,y,t,p=12,b=False):d.text((x,y),t,font=f(p,b),fill='#ead7b1')
text(10,10,'SINDH 711 · MONUMENTAL GATE',16,True);text(10,32,'Original civic landmark · same native scale',11)
im.paste(scene(1.35),(10,51));text(10,428,'Close inspection · same rendered model',13,True)
im.paste(scene(2.65,True),(10,449));text(10,825,'Blender sample · no changes to the frozen game',10)
im.save(P/'sindhi-grand-gateway-390x844.png')
print(meta,'webp bytes',(P/'sindhi-grand-gateway.webp').stat().st_size)
