"""Pack 80 frames, metadata compatible with the PASt atlas renderer; alpha trimmed around exact ground anchor."""
from pathlib import Path
import numpy as np,json
from PIL import Image
P=Path(__file__).resolve().parent;SP=2.25;OP=2.;CW=144;CH=108;FY=75;W=round(CW*OP);H=round(CH*OP);rows={'idle':[0,1],'walk':[1,4]}
frames=[];edge=(0,None)
for r in range(5):
 im=Image.open(P/'full'/f'wagon_{r}.png').convert('RGBA');assert im.size==(round(16*CW*SP),round(CH*SP))
 im=im.convert('RGBa').resize((W*16,H),Image.Resampling.LANCZOS).convert('RGBA');q=np.asarray(im).astype(float);l=q[...,:3].max(-1);a=q[...,3];q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where((l<14)&(a<252),a*.66,a);im=Image.fromarray(np.clip(q,0,255).astype('u1'))
 for c in range(16):
  q=np.array(im.crop((c*W,0,(c+1)*W,H)));q[q[...,3]<14]=0;ed=int(max(q[0,:,3].max(),q[-1,:,3].max(),q[:,0,3].max(),q[:,-1,3].max()));edge=max(edge,(ed,(r,c)) if ed else (0,None),key=lambda v:v[0]);ys,xs=np.where(q[...,3]>0);assert len(xs);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;frames.append((q[y0:y1,x0:x1],x0,y0))
assert len(frames)==80;order=sorted(range(len(frames)),key=lambda i:-frames[i][0].shape[0]);best=None
for width in range(512,2305,32):
 x=y=sh=0;pos={}
 for i in order:
  hh,ww=frames[i][0].shape[:2]
  if x+ww>width:y+=sh+1;x=sh=0
  pos[i]=(x,y);x+=ww+1;sh=max(sh,hh)
 height=y+sh
 if height>2304 or width>height*2.5 or height>width*2.5:continue
 if best is None or width*height<best[0]:best=(width*height,width,height,pos)
_,width,height,pos=best;atlas=np.zeros((height,width,4),np.uint8);cells=[]
for i,(q,x0,y0) in enumerate(frames):
 x,y=pos[i];hh,ww=q.shape[:2];atlas[y:y+hh,x:x+ww]=q;cells.append([x,y,ww,hh,round(float(W/2-x0),1),round(float(FY*OP-y0),1)])
Image.fromarray(atlas).save(P/'wagon.webp',quality=85,method=6,alpha_quality=90);(P/'wagon.json').write_text(json.dumps({'px':OP,'bearings':16,'rows':rows,'cells':cells,'note':'16 clockwise bearings from away; cells [sheetX,sheetY,w,h,footX,footY]'},separators=(',',':')))
# Verify each frame is nonempty and every rect is bounded and disjoint.
a=Image.open(P/'wagon.webp').convert('RGBA');mask=np.zeros((height,width),np.uint8)
for x,y,w,h,fx,fy in cells:
 assert 0<=x<=width-w and 0<=y<=height-h;assert not mask[y:y+h,x:x+w].any();mask[y:y+h,x:x+w]=1;assert a.crop((x,y,x+w,y+h)).getchannel('A').getextrema()[1]>=240
print('Wagon atlas',a.size,'decoded pixels',width*height,'WebP bytes',(P/'wagon.webp').stat().st_size,'cells',len(cells),'max edge alpha',edge)
