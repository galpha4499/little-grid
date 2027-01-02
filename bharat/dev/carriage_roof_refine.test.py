"""Run against exact v51 original sprite, unchanged metadata and staged derivative."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from carriage_roof_refine import SOURCE_SHA256,META_SHA256,refine_rgba,panel_mask
source,metadata,derived=map(Path,sys.argv[1:4])
assert hashlib.sha256(source.read_bytes()).hexdigest()==SOURCE_SHA256
assert hashlib.sha256(metadata.read_bytes()).hexdigest()==META_SHA256
src=Image.open(source).convert('RGBA');a=np.asarray(src)
out=np.asarray(Image.open(derived).convert('RGBA'));meta=json.loads(metadata.read_text())
expected,total,counts=refine_rgba(src,meta)
assert src.size==(1344,1139) and out.shape==a.shape
assert len(meta['cells'])==80 and meta['rows']=={'idle':[0,1],'walk':[1,4]} and meta['bearings']==16 and meta['px']==2.
assert np.array_equal(a[...,3],out[...,3]),'Alpha/silhouette changed'
visible=a[...,3]>0
assert np.array_equal(out[visible],expected[visible]),'Lossless output not equal to deterministic authorized material transform'
changed=np.any(a[...,:3]!=out[...,:3],axis=-1)&visible
eligible=np.zeros_like(changed)
for j,(x,y,w,h,fx,fy) in enumerate(meta['cells']):
    x,y,w,h=map(int,(x,y,w,h))
    m=panel_mask(w,h,j%16,fx,fy)>0
    eligible[y:y+h,x:x+w]|=m
    n=changed[y:y+h,x:x+w].sum()
    assert n>1000 and n<1500,(j,n)
assert not np.any(changed&~eligible),'Visible pixel outside original roof panel changed'
assert total==np.count_nonzero(changed)==100143
assert max(counts)-min(counts)<30,'Frame-to-frame material flicker'
assert derived.stat().st_size<1_300_000
print('Carriage material: 80 exact original frame anchors, all alpha/shape unchanged, 100143 visible roof pixels only, every other visible pixel exact, low cross-frame variation, size cap PASS')
