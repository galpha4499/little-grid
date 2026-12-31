"""python pacific.py ne_50m_admin_0_countries.geojson
Natural Earth 1:50m, public domain (github.com/nvkelso/natural-earth-vector/geojson).
Requires Pillow, NumPy and SciPy. Longitudes wrap at Greenwich.
"""
from pathlib import Path
import json,sys,itertools
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
root=Path(__file__).resolve().parent.parent
w,h=2200,1100
def point(lon,lat):
    u=lon%360
    return round((u-72-2*min(86,max(0,u-146))/3)*w/(228-172/3)),round((58-lat)*22)
shore=Image.new('L',(w,h))
pen=ImageDraw.Draw(shore)
for f in json.load(open(sys.argv[1]))['features']:
    geo=f['geometry']
    for rings in ([geo['coordinates']] if geo['type']=='Polygon' else geo['coordinates']):
        outer=[point(*p) for p in rings[0]]
        xx,yy=zip(*outer)
        if min(xx)>w or max(xx)<0 or min(yy)>h or max(yy)<0 or max(xx)-min(xx)>w*.85:continue
        pen.polygon(outer,255)
        for ring in rings[1:]:pen.polygon([point(*p) for p in ring],0)
land=np.asarray(shore).reshape(h//10,10,w//10,10).mean((1,3))>127
# A navigable two-cell Panama Canal connects the Atlantic starts to the Pacific.
canal=point(-79.7,9)[0]//10
land[-6:,canal-1:canal+1]=False
land[-2:,canal-5:canal]=False  # Keep the southern approach inside the 8 N crop.
Y,X=np.mgrid[5:h:10,5:w:10]
def ellipse(x,y,a,b):
    return ((X-x)/a)**2+((Y-y)/b)**2<=1
# Keep small island anchors visible at ten units per navigation cell.
markers=[]
for name,lon,lat in [('Japan',139.7,35.7),('Korea',127,37.5),('Taiwan',121.5,25),('Philippines',121,14.6),('Vietnam',105.8,21),('India',77.2,28.6),('Mexico',-99.1,19.4),('Canada',-75.7,45.4),('Hawaii',-157.8,21.3)]:
    x,y=point(lon,lat)
    land[y//10,x//10]=True
    markers.append([name,x,y])
# Snap each city centre inland just far enough for its existing footprint.
caps=[]
for lon,lat in [(-77,38.9),(116.4,39.9)]:
    x,y=point(lon,lat)
    legal=nd.minimum_filter(land,size=(9,13))
    i=np.argmin(np.where(legal,(X-x)**2+(Y-y)**2,1e9))
    caps.append([int(X.flat[i]),int(Y.flat[i])])
# Oil basins: Permian, Oklahoma, Bakken, Alberta, Daqing, Ordos, Junggar, Assam.
def sites(coords,mask):
    result=[]
    for lon,lat in coords:
        x,y=point(lon,lat)
        i=np.argmin(np.where(mask&(Y>40)&(Y<h-38),(X-x)**2+(Y-y)**2,1e9))
        result.append([int(X.flat[i]),int(Y.flat[i])])
    return result
oil=sites([(-102,32),(-97,35),(-103,48),(-113,53),(125,46.5),(108,37),(85,45),(95,27)],land)
# Gulf of Mexico, Santa Barbara Channel, Bohai, Pearl River Mouth and Vietnam shelf.
rigs=sites([(-94,27.5),(-88,28),(-120,34.2),(120,38.5),(115,20),(108,10)],~land)
rng=np.random.default_rng(31)
grid=np.where(land,0,1)
woods=[];hills=[]
def patch(x,y,a,b,k):
    mask=ellipse(x,y,a,b)&(grid==0)
    if mask.sum()<8:return
    grid[mask]=k
    (woods if k==2 else hills).append([x,y,a,b])
for x,y in caps:
    patch(x-139,y-16,40,30,2)
    patch(x+4,y-137,39,25,3)
for i in range(240):
    x,y=map(int,[rng.integers(20,w-20),rng.integers(20,h-20)])
    if not land[y//10,x//10]:continue
    if any((x-a)**2+(y-b)**2<95**2 for a,b,*_ in woods+hills+oil+rigs):continue
    patch(x,y,int(rng.integers(24,54)),int(rng.integers(19,36)),3 if i%3==0 else 2)
assert all(grid[y//10,x//10]==0 for x,y in oil+caps)
# No stranded shipping on isolated inland lakes or single-cell bays.
basins,n=nd.label(grid==1)
ocean=basins[h//20,w//20]
assert ocean and all(basins[y//10,x//10]==ocean for x,y in rigs)
grid[(basins>0)&(basins!=ocean)]=0
land=grid!=1
pack=''.join('abcd'[v]+(str(n) if n>1 else '') for v,g in itertools.groupby(grid.flat) for n in [len(list(g))])
expansion=[[point(*p) for p in group] for group in [
 [(-97,37),(-119,37),(-105,45),(-86,33),(-114,46),(-99,49)],
 [(103,31),(90,43),(124,48),(112,24),(82,37),(106,49)]]]
data=dict(MAP=pack,WOODS=woods,HILLS=hills,OILS=oil,RIGS=rigs,RARE=[],CAPS=caps,EXPANSION=expansion,NEUTRALS=markers)
page=root/'index.html'
lines=page.read_text().splitlines()
lines[next(i for i,l in enumerate(lines) if l.startswith('const MAP='))]='const '+','.join(k+'='+json.dumps(v,separators=(',',':')) for k,v in data.items())
page.write_text('\n'.join(lines)+'\n')
print(caps,oil,rigs)

# Shaded relief. Keep sub-cell shoreline detail where it agrees with navigation.
def noise(span):
    a=rng.normal(size=(int(h/span)+1,int(w/span)+1)).astype('f')
    return nd.zoom(a,(h/a.shape[0],w/a.shape[1]),order=1)
def expand(mask):return np.repeat(np.repeat(mask,10,0),10,1)
sea=~expand(land)
fine=nd.gaussian_filter(np.asarray(shore).astype('f')/255,1.2)
coast=.62*nd.gaussian_filter((~sea).astype('f'),3)+.38*fine>.48
depth=nd.distance_transform_edt(~coast)
shoreline=nd.distance_transform_edt(coast)
mottle=noise(84)*10+noise(23)*9+noise(7)*6+noise(2)*4+noise(1)*2
def rgb(col):return np.array(col,dtype='f')
def mix(a,b,k):return a+(b-a)*np.clip(k,0,1)[...,None]
water=mix(rgb([54,139,157]),rgb([27,76,119]),1-np.exp(-depth/50))
water=mix(water,rgb([15,53,92]),depth/250)+mottle[...,None]*.39
water=mix(water,rgb([195,229,213]),.62*np.exp(-depth/2))
y,x=np.mgrid[:h,:w]
dry=np.exp(-((x-330)/260)**2-((y-279)/170)**2)+np.exp(-((x-1530)/137)**2-((y-564)/175)**2)
grass=mix(rgb([116,153,84]),rgb([183,158,98]),dry)
grass=mix(grass,rgb([85,115,85]),(190-y)/280)
grass+=mottle[...,None]
grass=mix(rgb([213,194,143]),grass,shoreline/7)
# Subtle terrain tint and relief outside the blocking mine cells. Ranges are
# schematic, so the contours are scenery and never extra path obstacles.
ranges=Image.new('L',(w,h))
draw=ImageDraw.Draw(ranges)
for width,chain in [
 (92,[(-126,57),(-117,51),(-114,46),(-109,43),(-106,39),(-106,33),(-104,28)]),
 (36,[(-123,50),(-121,43),(-119,37),(-116,33)]),
 (34,[(-86,34),(-81,37),(-78,40),(-74,44),(-69,47)]),
 (108,[(72,35),(79,32),(86,29),(94,29),(99,31),(103,26)]),
 (58,[(75,41),(87,44),(96,43)]),
 (34,[(130,32),(135,35),(139,36),(141,40)])]:
    draw.line([point(*p) for p in chain],255,width=width)
ridge=nd.gaussian_filter(np.asarray(ranges).astype('f')/255,21)
crags=abs(noise(20)+noise(9)*.52+noise(4)*.23+noise(2)*.08)
gy,gx=np.gradient(crags)
grass+=ridge[...,None]*(rgb([17,3,3])+(-crags*7+gx*91-gy*56)[...,None])
# Short, broken highlights on the shelf and wind streaks offshore.
glint=nd.gaussian_filter(noise(1),(0.55,3.2))
water+=((np.maximum(0,glint-.26)*53)+(np.exp(-((depth-4+noise(7))**2)/2)*np.maximum(0,noise(4)+.5)*24))[...,None]

# Ridged relief, lit on the right, in the same patches used by mines.
peaks=expand(grid==3)
height=nd.gaussian_filter(peaks.astype('f'),6)*(10+noise(13)*5+noise(6)*2+noise(2)*.72)
dy,dx=np.gradient(height)
rock=rgb([132,122,99])+(mottle*1.4-34*dx+15*dy+height*1.7)[...,None]
grass=mix(grass,rock,nd.gaussian_filter(peaks.astype('f'),2.5))
pixels=mix(grass,water,~coast)
# Crown and contact shadow stamps on the wooded cells.
# A few small thickets fringe the forests.
for a,b,r,t in woods:
    trees=sorted((rng.integers(b-t-7,b+t+7),rng.integers(a-r-8,a+r+8)) for _ in range(r*t//5))
    for j,i in trees:
        if not(16<i<w-16 and 16<j<h-16 and coast[j,i] and shoreline[j,i]>5):continue
        u,v=np.mgrid[-13:9,-15:9]
        p=pixels[j-13:j+9,i-15:i+9]
        k=rng.uniform(.62,1.24)
        if grid[j//10,i//10]!=2:
            if rng.random()>.13:continue
            k*=.57
        shadow=np.exp(-((v+4)**2/50+u*u/12)/k)
        p*=1-.49*shadow[...,None]
        for ox,oy,radius in [(-1,0,4),(2,-1,3),(0,-4,3)]:
            nx=(v-ox*k)/(radius*k);ny=(u-oy*k+2)/(radius*k)
            d=nx**2+ny**2
            light=nx*.45-ny*.23+np.sqrt(np.maximum(0,1-d))*.6
            tone=rng.uniform(.82,1.12)
            p[:]=mix(p,rgb([26,60,39])+rgb([72,96,37])*tone*light[...,None],(1-d)*4)
Image.fromarray(pixels.clip(0,255).astype('uint8')).save(root/'base/land.webp',quality=94,method=5)
