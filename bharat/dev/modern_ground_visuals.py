"""Complete existing expedition road-render visual coverage without new assets."""
from pathlib import Path
MARK='BHARAT_MODERN_GROUND_VISUALS_V1'
def apply_modern_ground_visuals(s):
    if MARK in s:return s
    a="const ROAD_VISUAL_KEYS=new Set(['scout','truck','general']);"
    b="""// BHARAT_MODERN_GROUND_VISUALS_V1 — use the established purely cosmetic
// ground-travel dust and heading stability for the remaining approved
// support-car and logistics sprites. No change to their actions or scale.
const ROAD_VISUAL_KEYS=new Set(['scout','truck','general','atgm','van','merchant']);"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="const spacing=u.k==='scout'?6.5:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'?13:11)*scale;"
    b="""const logistics=u.k==='van'||u.k==='merchant';
   const spacing=u.k==='scout'?6.5:logistics?10:7.5,tx=dx/d,ty=dy/d,scale=VSIZE[u.k]||1,rear=(u.k==='truck'||logistics?13:11)*scale;"""
    assert s.count(a)==1
    return s.replace(a,b)
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_modern_ground_visuals(p.read_text()))
