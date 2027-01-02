"""Run with original and candidate Bharat asset directories; no source mutation."""
from pathlib import Path
from PIL import Image
import numpy as np
import hashlib,sys
from modern_engineer_materials import SOURCE,refine
old,new=map(Path,sys.argv[1:3]);aSum=bSum=0
for name,digest in SOURCE.items():
    pa,pb=old/name,new/name; aSum+=pa.stat().st_size;bSum+=pb.stat().st_size
    assert hashlib.sha256(pa.read_bytes()).hexdigest()==digest
    img=Image.open(pa).convert('RGBA'); art=refine(img); A,B,C=map(np.asarray,(img,art,Image.open(pb).convert('RGBA')));w=img.width//2
    assert A.shape==B.shape==C.shape and np.array_equal(A[:,:,3],B[:,:,3]) and np.array_equal(A[:,:,3],C[:,:,3])
    assert np.array_equal(A[:,w:],B[:,w:]),'Authored non-player pixels changed'
    authored=np.any(A[:,:w,:3]!=B[:,:w,:3],axis=2)
    assert authored.sum()>20000 and not np.any(authored&(A[:,:w,3]<180)), name
    right=np.abs(A[:,w:,:3].astype(int)-C[:,w:,:3].astype(int))[A[:,w:,3]>150]
    assert right.mean()<3.8 and np.quantile(right,.99)<14, name
    quality=np.abs(B[:,:w,:3].astype(int)-C[:,:w,:3].astype(int))[A[:,:w,3]>150]
    assert quality.mean()<4.2, name
    print(name,'authored RGB pixels',int(authored.sum()),'opponent codec delta mean/p99',round(right.mean(),2),int(np.quantile(right,.99)),'after codec error',round(quality.mean(),2))
assert bSum<aSum, (aSum,bSum)
for pa in sorted((old/'past').rglob('*.webp')):
    pb=new/pa.relative_to(old)
    if pa.name in ('sarcher.webp','uarcher.webp'):
        # Only the two separate archer material variants are authorized.
        from archer_materials import repaint
        import json
        meta=json.loads(pa.with_suffix('.json').read_text())
        expected=repaint(Image.open(pa),meta,pa.stem)
        assert np.array_equal(np.asarray(expected),np.asarray(Image.open(pb).convert('RGBA'))),pa
        assert pa.with_suffix('.json').read_bytes()==pb.with_suffix('.json').read_bytes()
    else:
        assert pa.read_bytes()==pb.read_bytes(), f'Unexpected historical art change: {pa}'
# The integrated build also contains the approved renderer transforms and the deck dust correction.
from runpy import run_path
base=(old/'index.html').read_text()
actual=(new/'index.html').read_text()
if actual!=base:
    for visual in ('para_travel_facing','expedition_vehicle_materials','multan_torana_gateway'):
        base=run_path(str(new/'dev'/(visual+'.py')))['apply_'+visual](base)
    # Only the rear-contact classifier and its call changed in the road
    # renderer. Require both old anchors and compare the entire document.
    road=(new/'dev/road_vehicle_visuals.js').read_text()
    start=road.index('// Timber crossings are walkable')
    anchor='function roadVehiclePose(u,a,b,yaw,now){'
    section=road[start:road.index(anchor,start)]
    assert section.count('function roadDustGround(')==1
    assert base.count(anchor)==1 and base.count('if(at(sx,sy)!==1){')==1
    base=base.replace(anchor,section+anchor).replace('if(at(sx,sy)!==1){','if(roadDustGround(sx,sy)){')
    # Each additional reviewed layer must reproduce exactly in build order.
    for layer in ('multan_wide','para_turn_cost','multan_camera_fit','heli_pickup_cinema','auto_ground_transport','rope_committed_orders','rope_six_descent','drone_scan','historical_archer_cadence'):
        base=run_path(str(new/'dev'/(layer+'.py')))['apply_'+layer](base)
    assert actual==base, 'Unexpected engine or draw changes'
for name in ('base/motor.webp','base/aviation.webp','rigcopter.webp'):
    assert (old/name).read_bytes()==(new/name).read_bytes(),name
print('Alpha, footprint, historical and helicopter assets, scoped renderer PASS',aSum,bSum)
