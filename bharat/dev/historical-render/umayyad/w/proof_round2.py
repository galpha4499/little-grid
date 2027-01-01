from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json
P=Path('/tmp/umayyad-round2');S=P/'sheets/round2'
ids=['uspear','uarcher','uhorse','ucamel','usiege']
names={'uspear':'Umayyad spearman','uarcher':'Umayyad archer','uhorse':'Horseman / al-Qasim','ucamel':'Camel rider','usiege':'Stone-thrower visual'}
meta={u:json.loads((S/u/(u+'.json')).read_text()) for u in ids}
atlas={u:Image.open(S/u/(u+'.webp')).convert('RGBA') for u in ids}
land=Image.open('/workspace/scratch/470693875136/bharat-work/bharat/base/land.webp').convert('RGB').crop((800,496,1280,920))
def ground(w,h): return land.resize((w,h),Image.LANCZOS).convert('RGBA')
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def label(d,x,y,t,size=12,b=False,c='#fff0cf'):d.text((x,y),t,font=ImageFont.truetype(bold if b else regular,size),fill=c,stroke_width=1,stroke_fill='#171b1b')
def draw(dst,u,x,y,k,act='idle',i=0,bearing=3):
 m=meta[u];row,n=m['rows'][act];cell=m['cells'][(row+i%n)*16+bearing];a,b,w,h,fx,fy=cell;src=atlas[u].crop((a,b,a+w,b+h));z=k/m['px'];src=src.resize((max(1,round(w*z)),max(1,round(h*z))),Image.LANCZOS);dst.alpha_composite(src,(round(x-fx*z),round(y-fy*z)))
W=Image.new('RGBA',(390,844),'#171b1b');d=ImageDraw.Draw(W)
label(d,10,10,'SINDH 711 · ROUND TWO',17,True);label(d,10,35,'Actual packed sprites, frozen game scale',12)
p=ground(370,245);k=2.6*.65
for u,x,y in [('uspear',58,92),('uarcher',134,92),('uhorse',230,92),('ucamel',315,92),('usiege',178,194)]:draw(p,u,x,y,k)
W.alpha_composite(p,(10,62));d=ImageDraw.Draw(W)
for t,x,y in [('Spear',31,160),('Archer',112,160),('Horseman / Qasim',194,160),('Camel',309,160),('Stock stone-thrower',126,273)]:label(d,x,y,t,10,True)
label(d,10,317,'Closer inspection · same packed source art',12,True)
for y,h,L,k in [(340,160,[('uspear',70),('uarcher',185),('uhorse',305)],4.5),(510,150,[('ucamel',92),('usiege',274)],3.3)]:
 p=ground(370,h)
 for u,x in L:draw(p,u,x,h-23,k)
 W.alpha_composite(p,(10,y));d=ImageDraw.Draw(W)
 for u,x in L:label(d,x-41,y+h-17,names[u],9,True)
label(d,10,678,'Onager is a visual stand-in, not an exact traction model.',10);label(d,10,696,'The commander reuses the horseman atlas.',10)
label(d,10,815,'Asset composite, not a browser screenshot. CC BY-SA 3.0.',9)
W.convert('RGB').save(P/'out/round-two-lineup-390x844.png')
frames=[]
for i in range(24):
 p=ground(640,420);d=ImageDraw.Draw(p);label(d,13,12,'SINDH 711  /  PACKED MOTION PREVIEW',17,True)
 stage=i//8;act=['walk','attack','fall'][stage];label(d,13,38,{'walk':'Movement cycles','attack':'Attack animations','fall':'Falling animations / empty siege piece'}[act],13,True)
 for u,x,y,k in [('uspear',90,177,4.5),('uarcher',225,177,4.5),('uhorse',410,188,4),('ucamel',158,372,4),('usiege',452,365,3.4)]:
  draw(p,u,x,y,k,act,i%8 if act!='fall' else min(meta[u]['rows'][act][1]-1,(i%8)//2));label(d,x-50,y+10,names[u],12,True)
 frames.append(p.convert('RGB'))
frames[0].save(P/'out/round-two-motion.gif',save_all=True,append_images=frames[1:],duration=150,loop=0,optimize=True)
