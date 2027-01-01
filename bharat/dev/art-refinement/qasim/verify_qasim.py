"""Verify Qasim dedicated atlas contract against the generic horseman."""
from pathlib import Path
from PIL import Image
import json,numpy as np
p=Path('/tmp/qasim-study')
old=Path('/workspace/scratch/470693875136/bharat-work/bharat/past/uhorse.json')
folder=p/'sheets/round2/uqasim'
o=json.loads(old.read_text());q=json.loads((folder/'uqasim.json').read_text())
for field in ['px','bearings','rows']: assert o[field]==q[field],field
assert len(q['cells'])==len(o['cells'])==256
atlas=np.array(Image.open(folder/'uqasim.webp').convert('RGBA'))
H,W=atlas.shape[:2];cover=np.zeros((H,W),dtype=bool)
for x,y,w,h,fx,fy in q['cells']:
    assert 0<=x<x+w<=W and 0<=y<y+h<=H
    assert not cover[y:y+h,x:x+w].any()
    cover[y:y+h,x:x+w]=1
    a=atlas[y:y+h,x:x+w,3]
    assert (a>=128).sum()>20 and a.max()>=240
# Check source cell edges separately: only translucent shadows may approach.
cw,ch=190,170;edge=[];coverages=[]
for start in (0,4,8,12):
    a=np.asarray(Image.open(p/f'out/round2_full/uqasim_{start}.png').convert('RGBA'))[:,:,3]
    assert a.shape==(ch*4,cw*16)
    for r in range(4):
        for c in range(16):
            z=a[r*ch:(r+1)*ch,c*cw:(c+1)*cw]
            edge.append(int(max(z[0].max(),z[-1].max(),z[:,0].max(),z[:,-1].max())))
            coverages.append(int((z>=190).sum()))
assert max(edge)<190,(max(edge),edge.index(max(edge)))
assert min(coverages)>20
# Each trimmed metadata source origin should remain inside its untrimmed source cell.
for x,y,w,h,fx,fy in q['cells']:
    x0=76-fx;y0=98-fy
    assert 0<=x0<=152-w and 0<=y0<=136-h
print(json.dumps(dict(atlas=[W,H],frames=len(q['cells']),row_contract=q['rows'],px=q['px'],
    max_source_edge_alpha=max(edge),min_opaque_source_pixels=min(coverages),
    bytes=(folder/'uqasim.webp').stat().st_size),indent=2))
