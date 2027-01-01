"Checks that the Earth sheets keep their layout and stay close to the reference buildings.  python check_art.py"
from pathlib import Path
import colorsys,sys
import numpy as np
from PIL import Image
here=Path(__file__).resolve().parents[1];ref=here.parent/'little-front-v7'/'art'/'build.webp';bad=[]
def look(im):
    a=np.asarray(im.convert('RGBA')).astype(float).reshape(-1,4);a=a[a[:,3]>250][:,:3]/255
    mx=a.max(1);mn=a.min(1);sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0);return mx.mean(),sat.mean(),(sat*mx>.62).mean()
def cells(im,w,h):return [im.crop((x,y,x+w,y+h)) for y in range(0,im.height,h) for x in range(0,im.width,w)]
R=[look(c) for c in cells(Image.open(ref).convert('RGBA'),336,336) if np.asarray(c)[...,3].mean()>8];lo=np.min(R,0);hi=np.max(R,0)
works=Image.open(here/'works.webp').convert('RGBA');belts=Image.open(here/'belts.webp').convert('RGBA');town=Image.open(here/'town.webp').convert('RGBA')
for im,size,n in((works,(2016,672),'works'),(Image.open(here/'works2.webp'),(1008,672),'works2'),(belts,(2688,336),'belts'),(town,(1980,180),'town'),(Image.open(here/'walls.webp'),(2304,784),'walls'),(Image.open(here/'carts.webp'),(1536,960),'carts'),*((Image.open(here/f'robot{i}.webp'),(3840,2016),f'robot{i}') for i in(0,1)),(Image.open(here/'base/artisan.webp'),(4608,5760),'artisan'),*((Image.open(here/f'people{i}.webp'),(4608,3200),f'people{i}') for i in range(1,6))):
    if im.size!=size:bad.append(f'{n} is {im.size}, not {size}')
for i,(c,name) in enumerate(zip(cells(works,336,336)+cells(Image.open(here/'works2.webp').convert('RGBA'),336,336),['power','coal','pylon','chip','server','store']*2+['atom','deep','data']*2)):
    v=look(c);a=np.asarray(c)[...,3]
    if a[:,0].max()>40 or a[:,-1].max()>40 or a[-1].max()>40:bad.append(f'{name} runs over its cell')
    for k,(x,l,h,pad) in enumerate(zip(v,lo,hi,(.08,.08,.04))):
        if not l-pad<=x<=h+pad:bad.append(f"{name} {'brightness saturation vivid'.split()[k]} {x:.2f} is outside {l:.2f} to {h:.2f}")
v=look(town)
if v[2]>hi[2]+.04:bad.append(f'town vivid {v[2]:.2f} is above {hi[2]:.2f}')
print('reference brightness, saturation, vivid:',lo.round(2),hi.round(2));print('\n'.join(bad) or 'All sheets match');sys.exit(bool(bad))
