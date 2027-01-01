"""Original render-only pigments/trim for existing Sindhi house and market cells.
No new silhouettes: each output cell retains the exact source RGBA alpha.
Usage: python period_house_variants.py SOURCE_PASTTOWN_WEBP OUTPUT_WEBP.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,sys

src=Image.open(sys.argv[1]).convert('RGBA')
assert src.size==(792,180)
W,H=132,180
# A restrained indigo, madder and woven ochre/olive palette. Original texture
# luminance and highlights remain; only textile/masonry pigment is changed.
palettes=[
 ((76,105,117),(110,84,62),(164,119,70)),
 ((150,96,77),(145,97,63),(94,111,82)),
 ((139,121,74),(119,117,87),(79,106,115)),
]
def mask(poly,blur=.42):
 m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon(poly,fill=255)
 return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)),float)/255
def tint(a,poly,col,amount=.65,pattern=None):
 m=mask(poly)*amount
 m*=np.clip((a[:,:,3]-48)/180,0,1)
 rgb=a[:,:,:3];lum=rgb@np.array([.2126,.7152,.0722])
 # Target pigment follows original stone/fabric folds and fine texture.
 target=np.array(col)[None,None,:]*(.32+.68*np.clip(lum/128,.3,1.8))[:,:,None]
 if pattern is not None:target=target*pattern[:,:,None]
 rgb[:]=np.clip(rgb*(1-m[:,:,None])+target*m[:,:,None],0,255)
def linework(a,segments):
 # Narrow sandstone lintel/cloth hems, clipped by existing alpha silhouette.
 layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer)
 for points,color in segments:d.line(points,fill=color,width=1)
 lay=np.asarray(layer,float);m=lay[:,:,3]/255*np.clip((a[:,:,3]-90)/150,0,1)
 a[:,:,:3]=a[:,:,:3]*(1-m[:,:,None])+lay[:,:,:3]*m[:,:,None]

out=Image.new('RGBA',(W*6,H*len(palettes)))
yy,xx=np.mgrid[:H,:W]
for v,(cloth,roof,accent) in enumerate(palettes):
 for i in range(6):
  a=np.array(src.crop((i*W,0,(i+1)*W,H)),float)
  alpha=a[:,:,3].copy()
  if i==0:
   # Flat timber and mud roof, subtly differentiated by weathered clay/wood.
   tint(a,[(43,112),(70,100),(88,112),(60,123)],roof,.39)
   # Existing carved eaves read slightly richer, never extending the roof.
   linework(a,[([(42,113),(60,124),(89,113)],(208,177,132,70)),
      ([(63,127),(70,124)],(104,80,56,65)), ([(80,120),(88,117)],(196,155,104,55))])
  elif i==1:
   # Woven courtyard awning and the cloth draped over its existing low wall.
   stripes=np.where(((xx+yy*1.5+v*2)%8)<2.2,1.18,.93)
   tint(a,[(54,120),(69,112),(79,118),(63,126)],cloth,.77,stripes)
   tint(a,[(82,134),(91,130),(92,137),(84,141)],accent,.65)
   tint(a,[(58,101),(75,94),(94,104),(77,111)],roof,.25)
   linework(a,[([(54,121),(63,126),(79,119)],(209,187,143,95)), ([(83,134),(91,131)],(210,187,145,65))])
  elif i==2:
   # Multi-storey house: lower veranda canopy and warm carved fascia.
   stripe=np.where(((xx+yy*.9+v)%6)<1.7,1.18,.92)
   tint(a,[(35,120),(46,117),(60,124),(48,130),(34,125)],cloth,.66,stripe)
   tint(a,[(40,100),(65,108),(92,97),(91,100),(65,111),(40,103)],roof,.45)
   tint(a,[(76,108),(87,103),(87,117),(77,121)],accent,.26)
   linework(a,[([(36,125),(48,130),(60,124)],(212,190,147,83)),
      ([(64,110),(91,99)],(194,158,110,78)), ([(64,132),(89,120)],(196,166,119,55))])
  elif i==3:
   # The market's existing striped left canopy and its second olive awning.
   # Preserve the folds and stripes from the original, adding restrained dyes.
   tint(a,[(32,114),(47,109),(60,102),(69,111),(57,121),(47,126),(33,120)],cloth,.78)
   tint(a,[(71,111),(82,104),(98,111),(85,118),(73,116)],accent,.62)
   linework(a,[([(33,120),(47,126),(57,121),(69,111)],(225,198,149,100)), ([(73,116),(85,118),(98,111)],(212,190,144,89))])
  # Preserve alpha as a hard contract; no opaque pixels are added.
  a[:,:,3]=alpha
  tile=Image.fromarray(np.clip(np.rint(a),0,255).astype('uint8'),'RGBA')
  out.paste(tile,(i*W,v*H))
out.save(sys.argv[2],format='WEBP',lossless=True,method=6)
verify=Image.open(sys.argv[2]).convert('RGBA')
for v in range(len(palettes)):
 assert np.array_equal(np.asarray(verify.crop((0,v*H,W*6,(v+1)*H)))[:,:,3],np.asarray(src)[:,:,3])
print(verify.size,Path(sys.argv[2]).stat().st_size,'bytes; original alpha exactly preserved in all variants')
