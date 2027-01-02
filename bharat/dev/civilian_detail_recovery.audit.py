"""Read-only baseline and candidate pixel audit; also proves deterministic regeneration."""
from pathlib import Path
import hashlib,json,argparse,tempfile
from PIL import Image
import numpy as np
from civilian_detail_recovery import sharpen,report
ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('candidate',type=Path);a=ap.parse_args()
for n in ('village1','village2'):
 pp=a.source/'past'/f'{n}.webp';qq=a.candidate/'past'/f'{n}.webp';j=a.source/'past'/f'{n}.json'
 assert j.read_bytes()==(a.candidate/'past'/f'{n}.json').read_bytes(),'Metadata changed'
 old=np.asarray(Image.open(pp).convert('RGBA'));actual=np.asarray(Image.open(qq).convert('RGBA'))
 assert old.shape==actual.shape
 expected=old.copy()
 cells=json.loads(j.read_text())['cells']
 for x,y,w,h,*_ in cells:expected[y:y+h,x:x+w]=sharpen(old[y:y+h,x:x+w])
 assert np.array_equal(old[:,:,3],actual[:,:,3]),'Alpha changed'
 low=old[:,:,3]<180;assert np.array_equal(old[low],actual[low]),'Shadow or translucent edge changed'
 d=actual[:,:,:3].astype(np.int16)-old[:,:,:3].astype(np.int16);visible=old[:,:,3]>0
 assert np.max((d.max(axis=2)-d.min(axis=2))[visible])<=1,'Unexpected chroma or clipped-channel shift'
 assert np.array_equal(expected[visible],actual[visible]),'Unexpected color outside intended treatment'
 assert len(cells)==160
 with tempfile.TemporaryDirectory() as t:
  z=Path(t)/qq.name;Image.fromarray(expected,'RGBA').save(z,'WEBP',lossless=True,method=6,exact=True)
  assert z.read_bytes()==qq.read_bytes(),'Regeneration differs'
 print(json.dumps(dict(name=n,dimensions=old.shape,alphaHash=hashlib.sha256(old[:,:,3].tobytes()).hexdigest(),metadataHash=hashlib.sha256(j.read_bytes()).hexdigest(),imageSHA=hashlib.sha256(qq.read_bytes()).hexdigest(),oldBytes=pp.stat().st_size,newBytes=qq.stat().st_size,**report(old,actual))))
