from pathlib import Path
import json,numpy as np
from PIL import Image,ImageFont,ImageDraw
P=Path('/tmp/round-one-assets');ROOT=P/'sheets/round1';old=P/'handover/trial-0ad/sheets';vill=P/'sheets/villagers';units=['sarcher','surya','parimal','dahir'];names={'sarcher':'Sindhi archer','surya':'Surya Devi','parimal':'Parimal Devi','dahir':'Raja Dahir'}
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
M={};A={};totpix=0;totbytes=0
for u in units:
 f=ROOT/u/f'{u}.webp';a=Image.open(f).convert('RGBA');m=json.loads((ROOT/u/f'{u}.json').read_text());w,h=a.size;assert m['bearings']==16 and m['px']==(2 if u=='dahir' else 2.5) and len(m['cells'])==16*sum(n for _,n in m['rows'].values());coverage=np.zeros((h,w),np.uint8)
 for x,y,cw,ch,fx,fy in m['cells']:
  assert 0<=x<=w-cw and 0<=y<=h-ch;assert not coverage[y:y+ch,x:x+cw].any();coverage[y:y+ch,x:x+cw]=1;p=a.crop((x,y,x+cw,y+ch));assert p.getchannel('A').getextrema()[1]>=240
 M[u]=m;A[u]=a;totpix+=w*h;totbytes+=f.stat().st_size
for f in [old/'spear.webp',old/'eleph.webp',vill/'village1.webp',vill/'village2.webp']:
 a=Image.open(f);totpix+=a.width*a.height;totbytes+=f.stat().st_size
print('TOTAL round one + spear, elephant, villagers',totpix,'pixels',totbytes,'bytes; remaining cap',32_000_000-totpix);assert totpix<32_000_000
# Actual fully packed sprite contact sheet showing six different stored bearings in every requested motion family.
R=[(u,mode) for u in units for mode in M[u]['rows']];W=Image.new('RGB',(1260,sum(170 if u=='dahir' else 85 for u,_ in R)+105),'#29331e');d=ImageDraw.Draw(W);d.text((20,10),'Sindh 711 / final packed source frames · selected bearings',font=F(18),fill='#efe0b9');y=35
for u,mode in R:
 m=M[u];row0,count=m['rows'][mode];d.text((10,y+5),f'{names[u]} / {mode}',font=F(14),fill='#efe0b9');cell=170 if u=='dahir' else 85;k=1.25 if u=='dahir' else 1.1
 for j,c in enumerate((0,3,5,8,11,14)):
  r=row0+(j%count);x0,y0,w,h,fx,fy=m['cells'][r*16+c];p=A[u].crop((x0,y0,x0+w,y0+h));p=p.resize((round(w*k),round(h*k)),Image.LANCZOS);x=200+j*175;y0=y+cell-9;W.paste(p,(round(x-fx*k),round(y0-fy*k)),p)
 y+=cell
W.save(P/'out/round1_full/packed-frames-check.png')
