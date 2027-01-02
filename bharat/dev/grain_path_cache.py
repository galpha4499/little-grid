"""Cache only the existing visible ground-grain Path2D; no visual simplification."""
from pathlib import Path
def apply_grain_path_cache(s):
    mark='BHARAT_GRAIN_PATH_CACHE_V1'
    if mark in s:return s
    a='let grainP=null\nfunction grain(){'
    assert s.count(a)==1
    s=s.replace(a,"""// BHARAT_GRAIN_PATH_CACHE_V1: same pattern, same rectangle runs and opacity.
// Reuse one path while the visible 10-unit terrain-cell bounds stay unchanged.
let grainP=null,grainMask=null
function grain(){""",1)
    a=""";x.beginPath()
 for(let b=r0;b<=r1;b++){let from=-1;for(let a=c0;a<=c1+1;a++){let ok=a<=c1&&ground[b*GW+a]===0;if(ok&&from<0)from=a;if(!ok&&from>=0){x.rect(from*C,b*C,(a-from)*C,C);from=-1}}}
 x.globalAlpha=clamp((z-1.25)*1.5,0,.9);x.fillStyle=grainP;x.fill();x.globalAlpha=1"""
    b=""";
 const map=S.sc?.map===1?1:2;
 if(!grainMask||grainMask.world!==S||grainMask.map!==map||grainMask.c0!==c0||grainMask.c1!==c1||grainMask.r0!==r0||grainMask.r1!==r1){
  const path=new Path2D();
  for(let b=r0;b<=r1;b++){let from=-1;for(let a=c0;a<=c1+1;a++){let ok=a<=c1&&ground[b*GW+a]===0;if(ok&&from<0)from=a;if(!ok&&from>=0){path.rect(from*C,b*C,(a-from)*C,C);from=-1}}}
  grainMask={world:S,map,c0,c1,r0,r1,path};
 }
 x.globalAlpha=clamp((z-1.25)*1.5,0,.9);x.fillStyle=grainP;x.fill(grainMask.path);x.globalAlpha=1"""
    assert s.count(a)==1
    return s.replace(a,b,1)
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_grain_path_cache(p.read_text()))
