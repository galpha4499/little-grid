"""Verify against pristine baseline (Pillow + NumPy) and exact deterministic regeneration."""
from pathlib import Path
import argparse, hashlib, json,tempfile,subprocess,sys
import numpy as np
from PIL import Image
from archer_materials import repaint
ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('candidate',type=Path);a=ap.parse_args()
assert a.source.resolve()!=a.candidate.resolve()
for n in ('sarcher','uarcher'):
 p=a.source/'past'/f'{n}.webp';q=a.candidate/'past'/f'{n}.webp';j=a.source/'past'/f'{n}.json'
 assert j.read_bytes()==(a.candidate/'past'/f'{n}.json').read_bytes()
 meta=json.loads(j.read_text());old=np.asarray(Image.open(p).convert('RGBA'));out=np.asarray(Image.open(q).convert('RGBA'))
 assert old.shape==out.shape
 assert np.array_equal(old[:,:,3],out[:,:,3]),'Alpha silhouettes changed'
 mask=old[:,:,3]>0
 expected=np.asarray(repaint(Image.fromarray(old),meta,n))
 assert np.array_equal(out[mask],expected[mask]),'Encoded lossless pixels differ from approved treatment'
 low=(old[:,:,3]>0)&(old[:,:,3]<=22); assert np.array_equal(old[low],out[low]),'Faint original shadows changed'
 delta=np.abs(old[:,:,:3].astype(np.int16)-out[:,:,:3].astype(np.int16)).max(axis=2)
 assert delta[mask].max()<=40
 changed=[]
 for x,y,w,h,*_ in meta['cells']:changed.append(int((delta[y:y+h,x:x+w]>0).sum()))
 assert sum(x>0 for x in changed)>len(changed)*.95
 with tempfile.TemporaryDirectory() as d:
  file=Path(d)/q.name;Image.fromarray(expected,'RGBA').save(file,'WEBP',lossless=True,method=6,exact=True)
  assert file.read_bytes()==q.read_bytes(),'Encoder repeat not deterministic'
 print(json.dumps(dict(atlas=n,rgba=list(old.shape),alpha=hashlib.sha256(old[:,:,3].tobytes()).hexdigest(),changed_visible=int(((delta>0)&mask).sum()),maxRGB=int(delta[mask].max()),lowAlphaChanged=0,poseCells=len(changed),changedCells=sum(x>0 for x in changed),bytes=q.stat().st_size,sha256=hashlib.sha256(q.read_bytes()).hexdigest())))
