"""Original weathered ground material for existing camp/outpost, draw-only.
No new assets, geometry, walls, objects, jobs or collisions; original Blender
tents, exact anchors, damage effects and procedural missing-art fallback stay.
"""
from pathlib import Path

def apply_umayyad_camp_ground(s):
    if 'BHARAT_UMAYYAD_CAMP_GROUND_V1' in s:return s
    anchor='function drawCamp(b){'
    assert s.count(anchor)==1
    s=s.replace(anchor,"""// BHARAT_UMAYYAD_CAMP_GROUND_V1 — worn earth underneath original camp art.
function campGround(small,down){
 return decal('umayyad-earthen-court-'+(small?'field':'main')+'-'+(down?'burned':'standing'),168,96,(g,r,oval,path)=>{
  // Existing fence radius is 84 x 48. Everything stays inside that footprint.
  // The outpost reuses this local texture at its established .52 scale.
  g.save();g.scale(1,48/84);
  const earth=g.createRadialGradient(0,0,0,0,0,84);
  earth.addColorStop(0,down?'#6e5742e0':'#aa916bdc');
  earth.addColorStop(.63,down?'#756044cc':'#a99165d2');
  earth.addColorStop(.83,down?'#756248a0':'#a58e63a0');
  earth.addColorStop(1,'#9b835800');
  g.fillStyle=earth;g.fillRect(-84,-84,168,168);g.restore();
  // Broad irregular patches of faded vegetation and exposed lighter dust.
  for(let i=0;i<72;i++){const a=r()*TAU,d=Math.sqrt(r())*.91,u=Math.cos(a)*84*d,v=Math.sin(a)*48*d;
   const k=2+r()*7; g.globalAlpha=(1-d)*.26;
   oval(u,v,k,k*.56,down?['#594532','#826344','#9d8158'][i%3]:['#857443','#bca476','#9e8858','#a8a06c'][i%4]);
  }g.globalAlpha=1;
  // Mottled dust and exposed earth rather than a uniformly tan circular pad.
  g.save();g.beginPath();g.ellipse(0,0,80,45,0,0,TAU);g.clip();
  for(let i=0;i<260;i++){const a=r()*TAU,d=Math.sqrt(r())*.94,u=Math.cos(a)*84*d,v=Math.sin(a)*48*d;
   const radius=.3+r()*2.1,fade=Math.max(.16,1-d);
   g.globalAlpha=fade*.53;
   oval(u,v,radius,.2+radius*.51,down?['#483d2b','#6d5538','#bc9865','#988066'][i%4]:['#836a47','#beaa7a','#856f48','#d2b784','#746c43'][i%5]);
  }g.globalAlpha=1;
  // Worn, irregular footways: broad soft impressions only, no physical roads.
  const lane=(pts,w)=>{for(let i=1;i<pts.length;i++){const [u,v]=pts[i-1],[a,b]=pts[i],n=Math.ceil(Math.hypot(a-u,b-v)/2.3);
    for(let j=0;j<n;j++){let p=j/n,dx=(r()-.5)*2,dy=(r()-.5)*1.3,sz=w*(.36+r()*.32);
     oval(u+(a-u)*p+dx,v+(b-v)*p+dy,sz,sz*.56,down?'#8c785225':'#c5b28628')
    }
   }};
  lane([[-2,44],[-3,33],[1,25],[0,14],[4,6]],10);
  lane([[-66,5],[-45,10],[-28,14],[-8,12],[14,10],[42,8],[64,5]],5);
  lane([[-35,14],[-34,-6],[-39,-20]],4);
  lane([[36,12],[34,-4],[39,-20]],4);
  // Feathered granular marks along the entrance, not geometric paving.
  for(let i=0;i<62;i++){let v=11+r()*31,u=(r()-.5)*(15+(v-11)*.23);
   oval(u,v,.28+r()*.72,.20+r()*.33,down?'#463d2f71':(i%3===0?'#c6af7c80':'#80633b58'))
  }
  g.restore();
  // Dissolve all texture marks at the old perimeter, blending into actual terrain.
  g.save();g.globalCompositeOperation='destination-in';g.scale(1,48/84);
  const mask=g.createRadialGradient(0,0,0,0,0,84);
  mask.addColorStop(0,'#ffffffff');mask.addColorStop(.78,'#ffffffff');mask.addColorStop(1,'#ffffff00');
  g.fillStyle=mask;g.fillRect(-84,-84,168,168);g.restore()
 });
}
function drawCamp(b){""",1)
    anchor='  const [ax,ay]=down?[279,161]:small?[157,102]:[281,176],scale=(down&&small ? .52 : 1)/3;'
    assert s.count(anchor)==1
    s=s.replace(anchor,anchor+"""
  // Match the established 84×48 and 43×24.7 ground footprints exactly.
  const g=campGround(small,down),f=small?.52:1;
  x.drawImage(g,b.x-84*f,b.y-48*f,168*f,96*f);""",1)
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_umayyad_camp_ground(a.source.read_text()))
