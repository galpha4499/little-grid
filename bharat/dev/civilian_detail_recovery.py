"""Offline pilot for existing low-resolution civilian sprites. No runtime code.
Usage: python3 civilian_detail_recovery.py <pristine-bharat> <candidate-bharat>
Both village atlases are licensed CC BY-SA 3.0; retain existing credits.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.ndimage import gaussian_filter,minimum_filter
from PIL import Image

def sharpen(c,gain=.75,sigma=.70,cap=15.):
 f=c.astype(np.float32);alpha=f[:,:,3]/255.
 rgb=f[:,:,:3];y=.2126*rgb[:,:,0]+.7152*rgb[:,:,1]+.0722*rgb[:,:,2]
 # Normalize local luminosity by alpha, so the invisible packing
 # destination and dark long shadows never inject fringe colour.
 blurred=gaussian_filter(y*alpha,sigma,mode='constant')/np.maximum(gaussian_filter(alpha,sigma,mode='constant'),.00001)
 # Protect transclucent outline and shadows. Require almost opaque local
 # 3x3 neighbourhood; avoid enhancing anti-aliased edges or fine grain.
 confidence=np.clip((alpha-.70)/.30,0,1)*np.clip((minimum_filter(alpha,size=3,mode='constant')-.40)/.5,0,1)
 high=y-blurred
 delta=np.clip(np.sign(high)*np.maximum(np.abs(high)-1.25,0)*gain,-cap,cap)*confidence
 # Equal RGB offsets preserve colour; shared channel headroom avoids hue
 # changes due to clipping. No generated imagery or feature reconstruction.
 delta=np.minimum(np.maximum(delta,-rgb.min(axis=2)),255-rgb.max(axis=2))
 f[:,:,:3]+=delta[:,:,None]
 return np.rint(f).astype(np.uint8)
def report(a,b):
 alpha=a[:,:,3];opaque=alpha>200;low=(alpha>0)&(alpha<180);d=np.abs(a[:,:,:3].astype(int)-b[:,:,:3].astype(int)).max(axis=2)
 return dict(alphaExact=np.array_equal(a[:,:,3],b[:,:,3]),changedOpaque=int(np.sum(opaque&(d>0))),maxRGB=int(d[alpha>0].max()),shadowMean=float(d[low].mean()),shadowChanged=int(np.sum(low&(d>0))))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('candidate',type=Path);a=ap.parse_args()
 assert a.source.resolve()!=a.candidate.resolve()
 for n in ('village1','village2'):
  p=a.source/'past'/f'{n}.webp';q=a.candidate/'past'/f'{n}.webp';meta=a.source/'past'/f'{n}.json'
  assert meta.read_bytes()==(a.candidate/'past'/f'{n}.json').read_bytes(),'Existing atlas geometry must be exact'
  old=np.asarray(Image.open(p).convert('RGBA'));b=old.copy()
  for x,y,w,h,*_ in json.loads(meta.read_text())['cells']:b[y:y+h,x:x+w]=sharpen(old[y:y+h,x:x+w])
  Image.fromarray(b,'RGBA').save(q,'WEBP',lossless=True,method=6,exact=True)
  enc=np.asarray(Image.open(q).convert('RGBA'));r=report(old,enc)
  assert r['alphaExact'] and r['maxRGB']<=15 and r['shadowChanged']==0 and r['changedOpaque']>1000,r
  print(n,json.dumps(dict(oldBytes=p.stat().st_size,newBytes=q.stat().st_size,**r)))
if __name__=='__main__':main()
