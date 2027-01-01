"""Pack the five historical enemy types from the verified 16-bearing local render strips."""
from pathlib import Path
from PIL import Image
import numpy as np,json,sys
P=Path('/tmp/umayyad-round2'); SRC=P/'out/round2_full'; DST=P/'sheets/round2';DST.mkdir(parents=True,exist_ok=True)
PARAMS={
 'uspear':(44,40,28,3,2.5,18,6,{'idle':[0,2],'walk':[2,8],'attack':[10,4],'fall':[14,4]}),
 'uarcher':(44,40,28,3,2.5,18,6,{'idle':[0,2],'walk':[2,8],'attack':[10,4],'fall':[14,4]}),
 'uhorse':(76,68,49,2.5,2,16,4,{'idle':[0,2],'walk':[2,8],'attack':[10,3],'fall':[13,3]}),
 'ucamel':(84,76,55,2.5,2,16,4,{'idle':[0,2],'walk':[2,8],'attack':[10,3],'fall':[13,3]}),
 'usiege':(104,96,66,2,1.75,8,2,{'idle':[0,1],'walk':[1,2],'attack':[3,4],'fall':[7,1]}),
}
def pack(u):
 cw,ch,fy,sp,op,n,chunk,rows=PARAMS[u];w,h=round(cw*op),round(ch*op);cells=[];edge=0
 for start in range(0,n,chunk):
  p=SRC/f'{u}_{start}.png';im=Image.open(p).convert('RGBA');k=min(chunk,n-start);assert im.size==(round(cw*sp*16),round(ch*sp*k)),(p,im.size)
  im=im.convert('RGBa').resize((w*16,h*k),Image.LANCZOS).convert('RGBA');q=np.asarray(im).astype(float);l=q[...,:3].max(-1);a=q[...,3];q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where((l<14)&(a<252),a*.66,a);im=Image.fromarray(np.clip(q,0,255).astype('u1'))
  for r in range(k):
   for c in range(16):
    q=np.array(im.crop((c*w,r*h,(c+1)*w,(r+1)*h)));q[q[...,3]<14]=0;edge=max(edge,int(max(q[0,:,3].max(),q[-1,:,3].max(),q[:,0,3].max(),q[:,-1,3].max())))
    ys,xs=np.where(q[...,3]>0);assert len(xs),(u,r,c);x0,x1=xs.min(),xs.max()+1;y0,y1=ys.min(),ys.max()+1
    cells.append((q[y0:y1,x0:x1],x0,y0))
 assert len(cells)==n*16
 order=sorted(range(len(cells)),key=lambda i:-cells[i][0].shape[0]);best=None
 for width in range(512,3073,32):
  x=y=sh=0;pos={}
  for i in order:
   hh,ww=cells[i][0].shape[:2]
   if x+ww>width:y+=sh+1;x=sh=0
   pos[i]=(x,y);x+=ww+1;sh=max(sh,hh)
  height=y+sh
  if height>3072 or width>height*2.5 or height>width*2.5:continue
  if best is None or width*height<best[0] or (width*height==best[0] and abs(width-height)<abs(best[1]-best[2])):best=(width*height,width,height,pos)
 _,width,height,pos=best;out=np.zeros((height,width,4),np.uint8);metadata=[]
 for i,(q,x0,y0) in enumerate(cells):
  x,y=pos[i];hh,ww=q.shape[:2];out[y:y+hh,x:x+ww]=q;metadata.append([x,y,ww,hh,round(w/2-x0,1),round(float(fy*op-y0),1)])
 folder=DST/u;folder.mkdir(exist_ok=True);file=folder/f'{u}.webp';Image.fromarray(out).save(file,quality=82,method=5,alpha_quality=88)
 md={'px':op,'bearings':16,'rows':rows,'cells':metadata,'note':'cells run row by row, 16 bearings clockwise from away: x, y, width, height, foot x, foot y'};(folder/f'{u}.json').write_text(json.dumps(md,separators=(',',':')))
 # independently decode WebP and compare atlas coverage/metadata. Edge alpha reported for clipping check; opaque silhouette never intersects the source cell boundary.
 atlas=Image.open(file).convert('RGBA');cover=np.zeros((height,width),np.uint8)
 for i,(x,y,ww,hh,fx,fx_y) in enumerate(metadata):
  assert 0<=x<=width-ww and 0<=y<=height-hh;assert not cover[y:y+hh,x:x+ww].any();cover[y:y+hh,x:x+ww]=1
  a=np.asarray(atlas.crop((x,y,x+ww,y+hh)))[:,:,3];assert a.max()>=240 and (a>=128).sum()>20;assert -w<=fx<=w and -h<=fx_y<=h
 print(u,(width,height),'pixels',width*height,'bytes',file.stat().st_size,'edge alpha',edge,'cells',len(metadata),flush=True)
 return dict(unit=u,width=width,height=height,pixels=width*height,bytes=file.stat().st_size,edgeAlpha=edge,cells=len(metadata))
if __name__=='__main__':
 units=sys.argv[1:] or list(PARAMS);a=[pack(u) for u in units];print('TOTAL',sum(x['pixels'] for x in a),'pixels',sum(x['bytes'] for x in a),'bytes');(DST/'summary.json').write_text(json.dumps(a,indent=2))
