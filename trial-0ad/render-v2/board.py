from PIL import Image,ImageDraw,ImageFont
import glob,json
import numpy as np
F=lambda s:ImageFont.truetype(next(f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if f.endswith('LiberationSans-Bold.ttf') or f.endswith('DejaVuSans-Bold.ttf')),s)
BG=(24,26,22)
W=Image.new('RGB',(1600,2060),BG);d=ImageDraw.Draw(W)
def lab(x,y,t):d.text((x,y),t,font=F(26),fill=(232,220,190))
a=Image.open('/tmp/out/sc_far.png').convert('RGB');b=Image.open('/tmp/out/sc_near.png').convert('RGB');w,h=a.size;cx,cy=w/2,h/2
s=1.6*3;q=a.crop([int(v) for v in(cx-82*s,cy-43.6*s,cx+82*s,cy+30*s)]);lab(20,14,'In the game, normal zoom');W.paste(q.resize((1560,int(1560*q.size[1]/q.size[0])),Image.LANCZOS),(20,54));y=54+int(1560*q.size[1]/q.size[0])+14
s=2.6*3;q=b.crop([int(v) for v in(cx-60*s,cy-34*s,cx+72*s,cy+32*s)]);lab(20,y,'In the game, closest zoom');W.paste(q.resize((1560,780),Image.LANCZOS),(20,y+40));y+=40+780+14
W2=Image.new('RGB',(1600,y+1000),BG);W2.paste(W.crop((0,0,1600,y)),(0,0));W=W2;d=ImageDraw.Draw(W)
ast=Image.open('/mnt/project-files/singularity-mughal/astra-units-sindh-711.jpg').convert('RGB');c1=ast.crop((60,975,212,1215));c2=ast.crop((575,925,815,1215))
def lift(im):
    q=np.array(im.convert('RGBA')).astype(float);l=q[...,:3].max(-1);al=q[...,3];sh=(l<14)&(al<252);q[...,:3]=255*(q[...,:3]/255)**.91*1.05;q[...,3]=np.where(sh,al*.66,al);return Image.fromarray(np.clip(q,0,255).astype('u1'))
g=ast.crop((300,1100,560,1215)).resize((780,500)) ;g=ast.crop((560,1660,800,1800)).resize((780,500),Image.LANCZOS)
lab(20,y,"Astra's line-up");lab(820,y,'The moving units, drawn large');y+=40
L=Image.new('RGB',(760,500),BG);e2=c2.resize((int(c2.size[0]*500/c2.size[1]),500),Image.LANCZOS);e1=c1.resize((760-e2.size[0]-6,int(c1.size[1]*(760-e2.size[0]-6)/c1.size[0])),Image.LANCZOS);L.paste(e1.crop((0,0,e1.size[0],500)),(0,0));L.paste(e2,(e1.size[0]+6,0));W.paste(L,(20,y))
R=ast.crop((560,1690,850,1842)).resize((760,500),Image.LANCZOS).convert('RGB')
from PIL import ImageFilter
R=R.filter(ImageFilter.GaussianBlur(14));sol=lambda im:im.getchannel('A').point(lambda v:255 if v>240 else 0).getbbox()
def stand(f,H,x1,y1,half=False):
    im=Image.open(f)
    if half:im=im.crop((im.size[0]//2,0)+im.size)
    b=sol(im);k=H/(b[3]-b[1]);im=lift(im.resize((int(im.size[0]*k),int(im.size[1]*k)),Image.LANCZOS));o=Image.new('RGBA',R.size);o.paste(im,(int(x1-b[2]*k),int(y1-b[3]*k)));R.paste(o,(0,0),o)
stand('/tmp/out/big_e.png',435,748,470);stand('/tmp/out/big_s.png',320,235,475,True);W.paste(R,(820,y));y+=514
lab(20,y,'Walk, attack, fall, and the elephant in panic');y+=40
def frame(u,row,i,c):
    A=json.load(open(f'/tmp/sheets/{u}.json'));S=Image.open(f'/tmp/sheets/{u}.webp').convert('RGBA');n0=A['rows'][row][0];X,Y,w,h,fx,fy=A['cells'][(n0+i)*16+c];return S.crop((X,Y,X+w,Y+h)),fx,fy
ST=ast.crop((560,1690,850,1842)).resize((1560,400)).filter(ImageFilter.GaussianBlur(18))
def put(u,row,i,c,x,yy,k):
    f,fx,fy=frame(u,row,i,c);f=f.resize((int(f.size[0]*k),int(f.size[1]*k)),Image.LANCZOS);ST.paste(f,(int(x-fx*k),int(yy-fy*k)),f)
for j,(r,i) in enumerate([('walk',0),('walk',2),('walk',4),('walk',6),('attack',0),('attack',1),('attack',2),('attack',3),('fall',0),('fall',1),('fall',3)]):put('spear',r,i,5,95+j*138,130,1.7)
for j,(r,i) in enumerate([('walk',1),('walk',4),('attack',2),('panic',0),('panic',1),('fall',0),('fall',2)]):put('eleph',r,i,5,140+j*213,335,1.15)
W.paste(ST,(20,y));y+=420
W.crop((0,0,1600,y)).save('/tmp/out/board.png')
# clip
fr=[Image.open(f).convert('RGB') for f in sorted(glob.glob('/tmp/out/cl_f*.png'))]
fr=[f.crop((80,60,800,440)) for f in fr];pal=fr[0].quantize(200);seq=[f.quantize(220,dither=Image.Dither.FLOYDSTEINBERG) for f in fr]
seq[0].save('/tmp/out/clip.gif',save_all=True,append_images=seq[1:],duration=[110]*47+[700],loop=0,optimize=True)
import os;print(os.path.getsize('/tmp/out/clip.gif')/1e6,fr[0].size)
g=Image.new('RGB',(1440,1140))
for n,i in enumerate((4,16,28,33,38,47)):g.paste(fr[i],((n%2)*720,(n//2)*380))
g.save('/tmp/out/clipchk.png')
