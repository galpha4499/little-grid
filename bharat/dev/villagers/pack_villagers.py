"""Trim and pack unarmed villagers; 16 clockwise bearings from away, 2 idle + 8 walk rows. Pixels and foot anchors stay at 2.5 px/world unit."""
from pathlib import Path
from PIL import Image
import numpy as np,json,sys,os
P=Path(os.environ.get('VILLAGER_WORK','/tmp/round-one-assets'));SRC=P/'out/villagers_full';DST=P/'sheets/villagers';DST.mkdir(parents=True,exist_ok=True)
SP=4;OP=2.5;CW=44;CH=40;FY=28;W=round(CW*OP);H=round(CH*OP);NROWS={'idle':(0,2),'walk':(2,8)}
def pack(unit):
 cells=[];max_edge_alpha=0
 for start in (0,5):
  f=SRC/f'{unit}_{start}.png';im=Image.open(f).convert('RGBA');assert im.size==(CW*SP*16,CH*SP*5),(f,im.size)
  im=im.convert('RGBa').resize((W*16,H*5),Image.LANCZOS).convert('RGBA');q=np.asarray(im).astype(float);l=q[...,:3].max(-1);a=q[...,3];q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where((l<14)&(a<252),a*.66,a);im=Image.fromarray(np.clip(q,0,255).astype('u1'))
  for r in range(5):
   for c in range(16):
    q=np.array(im.crop((c*W,r*H,(c+1)*W,(r+1)*H)));q[q[...,3]<14]=0
    max_edge_alpha=max(max_edge_alpha,int(max(q[0,:,3].max(),q[-1,:,3].max(),q[:,0,3].max(),q[:,-1,3].max())))
    ys,xs=np.where(q[...,3]>0);assert len(xs),(unit,r,c);x0,x1=xs.min(),xs.max()+1;y0,y1=ys.min(),ys.max()+1
    cells.append((q[y0:y1,x0:x1],x0,y0))
 assert len(cells)==160
 order=sorted(range(len(cells)),key=lambda i:-cells[i][0].shape[0]);best=None
 for width in range(512,1025,32):
  x=y=sh=0;pos={}
  for i in order:
   hh,ww=cells[i][0].shape[:2]
   if x+ww>width:y+=sh+1;x=sh=0
   pos[i]=(x,y);x+=ww+1;sh=max(sh,hh)
  height=y+sh
  if best is None or width*height<best[0]:best=(width*height,width,height,pos)
 _,width,height,pos=best;out=np.zeros((height,width,4),np.uint8);metadata=[]
 for i,(q,x0,y0) in enumerate(cells):
  x,y=pos[i];hh,ww=q.shape[:2];out[y:y+hh,x:x+ww]=q;metadata.append([x,y,ww,hh,round(W/2-x0,1),round(FY*OP-y0,1)])
 file=DST/f'{unit}.webp';Image.fromarray(out).save(file,quality=86,method=6,alpha_quality=90)
 md={'px':OP,'bearings':16,'rows':NROWS,'cells':metadata,'note':'cells run row by row, 16 bearings clockwise from away: x, y, width, height, foot x, foot y'};(DST/f'{unit}.json').write_text(json.dumps(md,separators=(',',':')))
 # source body is identical in height to approved spearman; metadata anchors preserved from the same 44x40 source cell.
 for i,(x,y,w,h,fx,fy) in enumerate(metadata):assert 0<=x and 0<=y and x+w<=width and y+h<=height and -W<=fx<=W and -H<=fy<=H
 print(unit, (width,height), 'pixel area', width*height, 'file bytes',file.stat().st_size,'max edge alpha',max_edge_alpha,'cells',len(metadata),flush=True)
 return width*height,file.stat().st_size
if __name__=='__main__':
 a=[pack(u) for u in ('village1','village2')];print('TOTAL',sum(x[0] for x in a),'pixels',sum(x[1] for x in a),'bytes')
