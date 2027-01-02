"""Original royal cloth art moves gently in the existing scene, purely
presentation. Same masonry, posts, cached footprint, palette and ornaments."""
from pathlib import Path

def apply_sindh_royal_banners(s):
    if 'BHARAT_SINDH_ROYAL_BANNERS_V1' in s:return s
    old="""  // Existing gate wings: two very small woven court cloths sit on the masonry
  // facade rather than the lane. No new wall/arch or opening obstruction.
  if(ART.walls)for(const u of [-19,19]){
   path([[u-3.0,13.6],[u+2.7,13.6],[u+2.7,20.5],[u+.15,19.3],[u-2.4,20.5]],'#52433570');
   path([[u-2.7,13.2],[u+2.6,13.2],[u+2.2,19.9],[u-.2,18.8],[u-2.5,19.9]],'#466781');
   path([[u-2.5,13.45],[u+2.3,13.45]],'#bea175',.62);
   path([[u-2.5,13.8],[u-2.3,19.35],[u-.2,18.32],[u+2,19.35],[u+2.3,13.8]],'#bda16b',.37);
   path([[u-.75,14.1],[u-.60,18.6]],'#89a1a6a0',.50);
   path([[u+1.1,14.1],[u+1.0,18.6]],'#2c4d64b0',.48);
   path([[u-3.05,13.1],[u+2.92,13.1]],'#9f8054',.58);
  }"""
    new="""  // Existing woven gate cloths are now drawn as a small live overlay after
  // this fixed court picture; masonry, mounts and cached footprint unchanged."""
    assert s.count(old)==1;s=s.replace(old,new,1)
    old="""  // Same royal pennant outline; folds and ochre stitchwork catch eastern light.
  path([[9,14],[9,-1]],'#4e4334',1.15);path([[9.4,14],[9.4,-1]],'#c1ab78',.4);
  path([[9,-1],[15,1],[21,0],[18,4],[21,7],[15,6],[9,5]],'#496d88');
  path([[9,-1],[15,1],[15.5,6],[9,5]],'#66899b');
  path([[15,1],[18,4],[15.5,6]],'#365a70');
  path([[9,-1],[15,1],[21,0]],'#d4b174',.73);
  path([[9,5],[15,6],[21,7]],'#c09a58',.65);
  path([[9.65,.2],[14.25,1.65],[20.0,.88]],'#e1c38b99',.35);
  oval(9,-1,.8,.8,'#c9ad6e');
 });
 x.drawImage(picture,b.x-56,b.y-64,112,128);if(b.hp<b.mx*.55)smoke(b.x-12,b.y-14)"""
    new="""  // Fixed royal pole remains exactly at its established ground anchor.
  path([[9,14],[9,-1]],'#4e4334',1.15);path([[9.4,14],[9.4,-1]],'#c1ab78',.4);
 });
 x.drawImage(picture,b.x-56,b.y-64,112,128);drawRoyalBannerLife(b);if(b.hp<b.mx*.55)smoke(b.x-12,b.y-14)"""
    assert s.count(old)==1;s=s.replace(old,new,1)
    old='function drawPastFort(b){'
    new="""// BHARAT_SINDH_ROYAL_BANNERS_V1 — animate only the three existing cloths.
// Anchored gold stitchwork follows the same gentle visual phase as the cloth.
// No cache variants, state changes, extra objects, or historical claim.
function royalBannerPose(time,id){
 const p=time*2.3+(id||0)*.21,w=Math.sin(p),soft=Math.sin(p*.67+.85);
 return {fly:1.35*w+.25*soft,fold:.65*Math.sin(p+.8),width:.85+.15*(.5+.5*soft),
   hang:[.78*Math.sin(p+.3),.78*Math.sin(p+1.7)],hem:[.38*Math.sin(p*.9+.6),.38*Math.sin(p*.9+1.4)]}
}
function drawRoyalBannerLife(b){
 const F=royalBannerPose(S.t,b.i),g=x;
 g.save();g.translate(b.x,b.y);g.lineJoin='round';g.lineCap='round';
 const path=(P,c,w=0)=>{
  g.beginPath();P.forEach(([u,v],i)=>i?g.lineTo(u,v):g.moveTo(u,v));
  if(w){g.strokeStyle=c;g.lineWidth=w;g.stroke()}else{g.closePath();g.fillStyle=c;g.fill()}
 };
 // Small hanging gate cloths, exactly the existing two mounts and fabric.
 if(ART.walls)for(const [i,u] of [-19,19].entries()){
  const warped=P=>P.map(([a,b])=>{const q=clamp((b-13.2)/6.7,0,1);return [a+F.hang[i]*q,b+F.hem[i]*q]});
  const W=(P,c,w=0)=>path(warped(P),c,w);
  W([[u-3.0,13.6],[u+2.7,13.6],[u+2.7,20.5],[u+.15,19.3],[u-2.4,20.5]],'#52433570');
  W([[u-2.7,13.2],[u+2.6,13.2],[u+2.2,19.9],[u-.2,18.8],[u-2.5,19.9]],'#466781');
  W([[u-2.5,13.45],[u+2.3,13.45]],'#bea175',.62);
  W([[u-2.5,13.8],[u-2.3,19.35],[u-.2,18.32],[u+2,19.35],[u+2.3,13.8]],'#bda16b',.37);
  W([[u-.75,14.1],[u-.60,18.6]],'#89a1a6a0',.50);
  W([[u+1.1,14.1],[u+1.0,18.6]],'#2c4d64b0',.48);
  path([[u-3.05,13.1],[u+2.92,13.1]],'#9f8054',.58);
 }
 // The existing royal pennant keeps the hoist still while the trailing
 // hem rises/falls a few screen pixels. Its original colours/size remain.
 const warped=P=>P.map(([a,b])=>{
  const q=clamp((a-9)/12,0,1);
  return [9+(a-9)*F.width,b+q*F.fly+Math.sin(Math.PI*q)*F.fold]
 });
 const W=(P,c,w=0)=>path(warped(P),c,w);
 W([[9,-1],[15,1],[21,0],[18,4],[21,7],[15,6],[9,5]],'#496d88');
 W([[9,-1],[15,1],[15.5,6],[9,5]],'#66899b');
 W([[15,1],[18,4],[15.5,6]],'#365a70');
 W([[9,-1],[15,1],[21,0]],'#d4b174',.73);
 W([[9,5],[15,6],[21,7]],'#c09a58',.65);
 W([[9.65,.2],[14.25,1.65],[20.0,.88]],'#e1c38b99',.35);
 g.fillStyle='#c9ad6e';g.beginPath();g.ellipse(9,-1,.8,.8,0,0,TAU);g.fill();g.restore()
}
function drawPastFort(b){"""
    assert s.count(old)==1;s=s.replace(old,new,1)
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_sindh_royal_banners(a.source.read_text()))
