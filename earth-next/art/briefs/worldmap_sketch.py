import json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n,w='SemiBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',n)
K=0.5  # sketch scale
def X(lon):
    if lon<0:lon+=360
    if lon<72:return (lon-72)*13.5
    if lon<146:return (lon-72)*13.5
    if lon<232:return 999+(lon-146)*6.51
    return 1559+(lon-232)*13.5
def Y(lat):return (58-lat)*17
def P(lon,lat):return (X(lon)*K,Y(lat)*K)
Wd,Hd=int(X(-58)*K),int(850*K)
im=Image.new('RGB',(Wd,Hd),(62,128,178));d=ImageDraw.Draw(im)
C=json.load(open('./countries.geojson'))
col={'United States of America':(112,150,196),'China':(206,118,104)}
def polys(g):
    if g['type']=='Polygon':return [g['coordinates']]
    return g['coordinates']
for f in C['features']:
    name=f['properties']['ADMIN']
    fill=col.get(name,(150,168,112))
    for poly in polys(f['geometry']):
        ring=poly[0]
        if all(lon<60 and lon>-20 for lon,lat in ring):continue
        pts=[P(lon,lat) for lon,lat in ring]
        if max(p[0] for p in pts)-min(p[0] for p in pts)>Wd*.8:continue
        d.polygon(pts,fill=fill,outline=(70,80,60))
# shade the far-west cut and the edges
CITY=[('Washington',38.9,-77,'cap0'),('Beijing',39.9,116.4,'cap1'),('Tokyo',35.7,139.7,'n'),('Seoul',37.5,127,'n'),('Taipei',25,121.5,'n'),('Manila',14.6,121,'n'),('Hanoi',21,105.8,'n'),('Bangkok',13.75,100.5,'n'),('Delhi',28.6,77.2,'n'),('Ulaanbaatar',47.9,106.9,'n'),('Vladivostok',43.1,131.9,'n'),('Honolulu',21.3,-157.8,'n'),('Mexico City',19.4,-99.1,'n'),('Ottawa',45.4,-75.7,'n'),('Vancouver',49.3,-123.1,'n'),('Havana',23.1,-82.4,'n')]
for n,lat,lon,k in CITY:
    x,y=P(lon,lat)
    if k=='n':d.ellipse((x-5,y-5,x+5,y+5),fill=(236,226,190),outline=(60,50,30));d.text((x+7,y-9),n,font=F(14,'Medium'),fill=(20,24,20))
    else:
        c=(30,90,220) if k=='cap0' else (210,40,30);d.regular_polygon((x,y,10),5,fill=c,outline=(255,255,255));d.text((x+12,y-12),n,font=F(18),fill=(255,255,255),stroke_width=2,stroke_fill=c)
for n,lat,lon in (('oil',26,-91),('oil',27.5,-93.5),('oil',10,112),('oil',13,114.5),('oil',38,120),("oil",55,-152)):
    x,y=P(lon,lat);d.ellipse((x-6,y-4,x+6,y+4),fill=(20,20,20))
d.text((X(-170)*K,Y(30)*K),'PACIFIC OCEAN',font=F(22),fill=(200,225,240))
im.save('./proposed.png')
# now map
now=Image.open('./now.png')
B=Image.new('RGB',(Wd,70+Hd+70+now.height+40),(13,27,38));dd=ImageDraw.Draw(B)
dd.text((18,16),'Proposed: the Pacific, with real coastlines',font=F(28),fill=(255,210,122));B.paste(im,(0,70))
y=70+Hd+14;dd.text((18,y),'Now: two land masses and a strait',font=F(28),fill=(236,242,245))
B.paste(now,(18,y+56))
tx=now.width+50;ty=y+60
for line in ['You play the United States (blue), China is red.','Beige dots are neutral states: trade with them,','or take them over as you expand.','Black dots: offshore oil.','The Pacific is squeezed to a third of its width,','so fleets and aircraft meet in minutes, not hours.','North-south is stretched about 2x for the phone.']:
    dd.text((tx,ty),line,font=F(20,'Medium'),fill=(200,214,220));ty+=34
B.save('/mnt/project-files/singularity-earth-art/world-map-proposal.png')
