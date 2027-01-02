"""Original cloth material detail on the approved standing camp renders only.
No new asset files, anchor/scale change, gameplay or military layout change.
"""
from pathlib import Path

def apply_umayyad_camp_cloth(s):
    if 'BHARAT_UMAYYAD_CAMP_CLOTH_V1' in s:return s
    anchor='function drawCamp(b){'
    assert s.count(anchor)==1
    s=s.replace(anchor,"""// BHARAT_UMAYYAD_CAMP_CLOTH_V1 — dyed woven material on existing rendered roof planes.
const campClothCache=new Map();
function campCloth(art,small){
 const key=small?'field':'main',old=campClothCache.get(key),size=small?[309,194]:[557,340];
 if(art.width!==size[0]||art.height!==size[1])return art;
 if(old?.art===art)return old.canvas;
 const p=document.createElement('canvas');p.width=art.width;p.height=art.height;
 const g=p.getContext('2d');g.drawImage(art,0,0);
 const poly=(P,c)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.fillStyle=c;g.fill()};
 // Each quadrilateral traces an actual cloth panel in this original render.
 // Interpolate along the fabric surface; the diagonal edges, canvas grain and
 // existing right-hand light and shadows remain in the inherited image.
 const roofs=small?[
  [[88,35],[114,61],[114,86],[88,61],1],
  [[158,17],[186,44],[186,66],[158,42],2],
  [[226,36],[251,62],[251,86],[226,61],1],
  [[157,65],[190,97],[190,128],[157,97],0]
 ]:[
  [[151,37],[180,67],[180,94],[151,65],1],
  [[237,30],[266,57],[266,90],[237,60],2],
  [[331,30],[360,58],[360,92],[331,59],1],
  [[416,42],[445,70],[445,103],[416,72],2],
  [[100,91],[133,123],[133,154],[100,122],2],
  [[180,86],[208,114],[208,146],[180,115],1],
  [[379,88],[411,119],[411,149],[379,117],1],
  [[454,91],[487,123],[487,154],[454,121],2],
  [[115,156],[148,188],[148,216],[115,185],1],
  [[436,161],[468,192],[468,223],[436,191],1],
  [[155,204],[192,239],[192,268],[155,235],2],
  [[396,208],[430,241],[430,270],[396,239],2],
  [[281,106],[330,155],[330,200],[281,153],0]
 ];
 const mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];
 g.globalCompositeOperation='source-atop';
 for(let [a,b,c,d,k] of roofs){
  // Subtle alternation of muted canvas colours; stronger command-pavilion trim.
  poly([a,b,c,d],['#b88c665e','#c4b78d45','#c0ad9240'][k]);
  let ribbon=(lo,hi,color)=>poly([mix(a,d,lo),mix(b,c,lo),mix(b,c,hi),mix(a,d,hi)],color);
  ribbon(.67,.86,k===0?'#864b3bc4':k===1?'#a47b4a85':'#8c80637a');
  ribbon(k===0?.64:.70,k===0?.68:.73,k===0?'#e1c184bb':'#d5c49a95');
 }
 // Matching folded cloth on the pavilion's shadowed side, above the entrance.
 const shade=small?[[157,65],[124,98],[124,104],[157,73]]:[[281,106],[231,156],[231,165],[281,115]];
 poly(shade,'#8e664977');
 // Existing porch awning on chief tent, original pole and dark opening stay.
 const porch=small?[[142,115],[173,112],[173,129],[142,130]]:[[265,181],[297,178],[297,193],[265,194]];
 poly(porch,'#92513fbf');
 const [a,b,c,d]=porch;
 poly([mix(a,d,.75),mix(b,c,.75),c,d],'#bca16acb');
 // Source-atop preserves the inherited silhouette and antialiased fence.
 g.globalCompositeOperation='source-over';
 campClothCache.set(key,{art,canvas:p});return p
}
function drawCamp(b){""",1)
    anchor='  x.drawImage(art,b.x-ax*scale,b.y-ay*scale,art.width*scale,art.height*scale);'
    assert s.count(anchor)==1
    s=s.replace(anchor,'  x.drawImage(down?art:campCloth(art,small),b.x-ax*scale,b.y-ay*scale,art.width*scale,art.height*scale);',1)
    return s

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
 assert a.source.resolve()!=a.output.resolve()
 a.output.write_text(apply_umayyad_camp_cloth(a.source.read_text()))
