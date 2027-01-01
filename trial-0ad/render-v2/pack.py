'Trim every frame to what is painted and pack it on shelves. pack.py UNIT SRCPX OUTPX'
import sys,glob,json,re;import numpy as np;from PIL import Image
Image.MAX_IMAGE_PIXELS=None
unit,sp,op=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);CW,CH,FY={'spear':(44,40,28),'eleph':(128,96,66)}[unit]
NAMES={'spear':dict(idle=(0,2),walk=(2,8),attack=(10,6),fall=(16,4)),'eleph':dict(idle=(0,1),walk=(1,6),attack=(7,4),panic=(11,4),fall=(15,3))}[unit]
w,h=round(CW*op),round(CH*op);cells=[]
edge=0
for f in sorted(glob.glob('/tmp/full/%s_*.png'%unit[0]),key=lambda f:int(re.findall(r'_(\d+)',f)[0])):
    im=Image.open(f).convert('RGBA');n=round(im.size[1]/(CH*sp));r0=int(re.findall(r'_(\d+)',f)[0])
    im=im.convert('RGBa').resize((w*16,h*n),Image.LANCZOS).convert('RGBA')
    # lift to the brightness of the game's own sheets, and lighten the cast shadow to match theirs
    q=np.array(im).astype(float);l=q[...,:3].max(-1);a=q[...,3];shd=(l<14)&(a<252);q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where(shd,a*.66,a);im=Image.fromarray(np.clip(q,0,255).astype('u1'))
    for r in range(n):
        for c in range(16):
            q=np.array(im.crop((c*w,r*h,c*w+w,r*h+h)));q[q[...,3]<14]=0
            a=q[...,3]>0;edge=max(edge,q[0,:,3].max(),q[-1,:,3].max(),q[:,0,3].max(),q[:,-1,3].max())
            ys,xs=np.where(a);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;cells.append((r0+r,c,q[y0:y1,x0:x1],x0,y0))
area=sum(q.shape[0]*q.shape[1] for _,_,q,_,_ in cells);W=max(1024,int((area*1.06)**.5)//64*64+64)
order=sorted(range(len(cells)),key=lambda i:-cells[i][2].shape[0]);x=y=sh=0;pos={}
for i in order:
    H_,W_=cells[i][2].shape[:2]
    if x+W_>W:y+=sh+1;x=sh=0
    pos[i]=(x,y);x+=W_+1;sh=max(sh,H_)
H=y+sh;S=np.zeros((H,W,4),np.uint8);T=[]
for i,(r,c,q,x0,y0) in enumerate(cells):
    X,Y=pos[i];S[Y:Y+q.shape[0],X:X+q.shape[1]]=q;T.append([X,Y,q.shape[1],q.shape[0],round(float(w/2-x0),1),round(float(FY*op-y0),1)])
Image.fromarray(S).save('/tmp/sheets/%s.webp'%unit,quality=86,method=6,alpha_quality=90)
json.dump(dict(px=op,bearings=16,rows=NAMES,cells=T,note='cells run row by row, 16 bearings clockwise from away: x, y, width, height, foot x, foot y'),open('/tmp/sheets/%s.json'%unit,'w'),separators=(',',':'))
import os;print(unit,(W,H),'%.1f Mpx %.0f MB decoded, %.0f KB file'%(W*H/1e6,W*H*4/2**20,os.path.getsize('/tmp/sheets/%s.webp'%unit)/1024),'edge alpha',edge,'rows',len(cells)//16)
