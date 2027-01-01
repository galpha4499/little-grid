from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,json
P=Path('/tmp/round-one-assets');ref=P/'handover/trial-0ad/sheets'; V=Path('/workspace/scratch/470693875136/bharat-work/bharat/base/land.webp')
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=lambda x,b=False:ImageFont.truetype(bold if b else font,x)
def lift(im):
 q=np.array(im.convert('RGBA')).astype(float);a=q[...,3];sh=(q[...,:3].max(-1)<14)&(a<252);q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where(sh,a*.66,a);q[q[...,3]<14]=0;return Image.fromarray(np.clip(q,0,255).astype('u1'))
D={'sarcher':(44,40,28,4,3),'surya':(40,40,28,4,3),'parimal':(40,40,28,4,3),'dahir':(128,112,82,2.5,2)}
N={'sarcher':'Sindhi archer','surya':'Surya Devi','parimal':'Parimal Devi','dahir':'Raja Dahir','spear':'Approved spear','eleph':'Approved elephant'}
S={u:Image.open(P/f'full/{u}_trial.png').convert('RGBA') for u in D}
M={u:json.loads((ref/f'{u}.json').read_text()) for u in ('spear','eleph')};A={u:Image.open(ref/f'{u}.webp').convert('RGBA') for u in M}
land=Image.open(V).convert('RGB'); bg=land.crop((800,496,1280,920));bg=bg.filter(ImageFilter.GaussianBlur(.5))
def ground(w,h):
    return bg.resize((w,h),Image.LANCZOS).convert('RGBA')
def draw(im,u,x,y,k,row=0,col=1,motion=False):
 if u in D:
    CW,CH,FY,px,mpx=D[u];px=mpx if motion else px
    rr=round(row*CH*px); c=0 if motion else col; ww=round(CW*px);hh=round(CH*px);src=(Image.open(P/f'full/{u}_motion.png') if motion else S[u]);f=lift(src.crop((c*ww,rr,(c+1)*ww,rr+hh))); fx,fy=ww/2,FY*px
 else:
    mm=M[u];px=mm['px'];idx=(mm['rows']['idle'][0]+row)*16+col;X,Y,w,h,fx,fy=mm['cells'][idx];f=A[u].crop((X,Y,X+w,Y+h))
 f=f.resize((round(f.width*k/px),round(f.height*k/px)),Image.LANCZOS); im.alpha_composite(f,(round(x-fx*k/px),round(y-fy*k/px)))
def label(d,x,y,t,size=12,color='#efdfb7',b=False):d.text((x,y),t,font=F(size,b),fill=color)
# Actual sprite composites at mobile dimensions, normalized max-zoom pixel scale.
W=Image.new('RGBA',(390,844),'#171b1b');d=ImageDraw.Draw(W);label(d,15,12,'SINDH 711 / ROUND ONE',17,b=True);label(d,15,35,'Four new units • same frozen unit scale',12)
p=ground(370,260);k=2.6*.65
for u,x,y in [('spear',55,116),('sarcher',115,116),('eleph',260,116),('surya',55,228),('parimal',115,228),('dahir',260,228)]: draw(p,u,x,y,k,col=4 if u in M else 1)
W.alpha_composite(p,(10,66));d=ImageDraw.Draw(W)
for t,x,y in [('Spear',25,186),('Archer',101,186),('Elephant',235,186),('Surya',32,296),('Parimal',91,296),('Dahir',248,296)]:label(d,x,y,t,10,'#ffffff',True)
label(d,15,337,'Close inspection • actual rendered sprites',12,b=True)
# close panels have same multiplier for archer and sisters; elephant limited to fit.
p=ground(370,204)
for u,x in [('sarcher',60),('surya',185),('parimal',310)]:draw(p,u,x,160,7.0,row=0,col=2)
W.alpha_composite(p,(10,360));d=ImageDraw.Draw(W)
for u,x in [('sarcher',19),('surya',157),('parimal',275)]: label(d,x,541,N[u],11,'#ffffff',True)
p=ground(370,217);draw(p,'dahir',180,188,3.3,row=0,col=1);W.alpha_composite(p,(10,578));d=ImageDraw.Draw(W);label(d,15,777,'Raja Dahir • pale elephant • royal parasol',11,'#ffffff',True);label(d,10,815,'Asset composite, not a live game screenshot. 0 A.D. art / CC BY-SA 3.0.',9)
W.convert('RGB').save(P/'out/round-one-lineup-390x844.png')
# clip: animate each source walk; then archer attack & fall and king panic & fall, sisters idle after walking.
ims=[]
for i in range(36):
    p=ground(700,430);d=ImageDraw.Draw(p);label(d,15,14,'SINDH 711  /  ACTUAL MOTION PREVIEW',20,b=True,color='#fff4dc')
    stage=i//12;t=i%12;names=['Walk cycles','Archer attacks / Dahir panic','Archer and Dahir fall / sisters stand'];label(d,15,42,names[stage],16,b=True,color='#fff4dc')
    rows={'sarcher':2+t%8 if stage==0 else 10+t%6 if stage==1 else 16+min(3,t//3),'surya':2+t%8 if stage==0 else 0,'parimal':2+t%8 if stage==0 else 1,'dahir':1+t%6 if stage==0 else 11+t%4 if stage==1 else 15+min(2,t//4)}
    for u,x,y,k in [('sarcher',120,180,4.7),('surya',98,375,4.7),('parimal',296,375,4.7),('dahir',470,355,4.7)]:draw(p,u,x,y,k,rows[u],motion=True);label(d,x-55,y+17,N[u],14,b=True,color='#ffffff')
    ims.append(p.convert('RGB'))
ims[0].save(P/'out/round-one-motion.gif',save_all=True,append_images=ims[1:],duration=125,loop=0,optimize=True)
print('created',P/'out/round-one-lineup-390x844.png',P/'out/round-one-motion.gif')
