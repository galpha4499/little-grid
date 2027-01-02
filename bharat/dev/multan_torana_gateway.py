"""Original period-inspired open ceremonial sandstone gateway for the current
Multan Sun Temple courtyard. Preserves gate feet, central walkable route,
court dimensions, blue flags, old shrine fallback, map and gameplay. Entire
detail belongs to the already-cached single court image (no new frame cost).
"""
from pathlib import Path

def apply_multan_torana_gateway(s):
    if 'BHARAT_MULTAN_TORANA_GATEWAY_V1' in s:return s
    a='  // Fixed royal pole remains exactly at its established ground anchor.'
    b='''  // BHARAT_MULTAN_TORANA_GATEWAY_V1 — original open, carved temple torana.
  // Reuse the two existing gatepost feet at x ±9, y21. Only their vertical
  // architectural silhouette changes; the central ground and real path stay
  // entirely open. A period-inspired fictional stonework study, not a claim
  // about the historic Multan temple's exact gateway.
  if(sun&&sunTempleCache?.monumental){
   const pale='#c5ac80',face='#aa8a60',shade='#806446',dark='#624d36',edge='#e0c69a',oxide='#a06d4c',ochre='#b89359';
   for(const u of [-9,9]){
    // Compact original foot and inset tall sculpted shaft, lit from the right.
    path([[u-1.65,20.65],[u+1.33,20.65],[u+2.13,19.85],[u+2.13,2.8],[u+.95,2.1],[u-1.65,3.05]],dark);
    path([[u-1.6,20.18],[u+1.02,20.18],[u+1.02,3.3],[u-1.6,3.3]],face);
    path([[u+1.02,20.18],[u+1.96,19.42],[u+1.96,2.55],[u+1.02,3.3]],pale);
    path([[u-1.6,3.3],[u+1.02,3.3],[u+1.96,2.55],[u-.66,2.55]],edge);
    path([[u-1.29,3.55],[u-1.29,19.3]],shade,.49);
    path([[u+.72,3.65],[u+.72,19.3]],edge,.55);
    // Two small terracotta-painted bands, and vertical carved lozenges.
    for(const v of [4.6,17.7]){
     path([[u-1.58,v],[u+1.02,v],[u+1.02,v+1.4],[u-1.58,v+1.4]],oxide);
     path([[u+1.02,v],[u+1.94,v-.75],[u+1.94,v+.65],[u+1.02,v+1.4]],ochre);
     path([[u-1.58,v+.3],[u+1.02,v+.3]],edge,.35)
    }
    for(const v of [7.7,10.9,14.1]){
     path([[u-.95,v],[u-.25,v-1.15],[u+.48,v],[u-.25,v+1.14]],shade);
     path([[u-.79,v],[u-.25,v-.83],[u+.34,v],[u-.25,v+.78]],pale);
     path([[u-.79,v],[u-.25,v-.83],[u+.34,v]],edge,.28)
    }
    // Graduated stone capital; the shaft's small original bottom footprint
    // stays untouched and only its above-ground carving broadens here.
    path([[u-2.1,3.2],[u+2.05,3.2],[u+2.9,2.48],[u+2.9,1.05],[u-1.22,1.05]],shade);
    path([[u-2.2,2.7],[u+2.05,2.7],[u+2.05,1.25],[u-2.2,1.25]],pale);
    path([[u-2.2,1.25],[u+2.05,1.25],[u+2.9,.52],[u-1.35,.52]],edge);
    path([[u-2.2,2.55],[u+2.05,2.55]],shade,.6);
    // Original corbel inside the top of the opening, not a ground obstacle.
    const d=u<0?1:-1;
    path([[u,4.1],[u+d*2.7,4.1],[u+d*3.8,2.45],[u+d*4.6,1.15],[u,1.15]],face);
    path([[u+d*.4,4.1],[u+d*2.7,4.1],[u+d*3.8,2.45]],dark,.68);
    path([[u+d*.4,3.72],[u+d*2.45,3.72],[u+d*3.45,2.45]],pale,.55);
   }
   // Tiered horizontal lintel suspended well above the open ceremonial lane.
   // Right and top facets inherit the campaign's sandstone illumination.
   path([[-12.25,.75],[12.1,.75],[13.25,-.35],[13.25,-2.9],[-11.04,-2.9],[-12.25,-1.8]],dark);
   path([[-12.25,.45],[12.1,.45],[12.1,-1.82],[-12.25,-1.82]],face);
   path([[12.1,.45],[13.25,-.65],[13.25,-2.9],[12.1,-1.82]],pale);
   path([[-12.25,-1.82],[12.1,-1.82],[13.25,-2.9],[-11.04,-2.9]],edge);
   path([[-12.05,-1.17],[11.9,-1.17],[11.9,-.1],[-12.05,-.1]],oxide);
   path([[-12.02,-1.33],[11.97,-1.33]],edge,.4);
   for(let u of [-9.7,-6.5,-3.3,0,3.3,6.5,9.7]){
    path([[u-.8,-.62],[u,-1.08],[u+.8,-.62],[u,-.16]],pale);
   }
   path([[-10.15,-2.94],[10.8,-2.94],[11.6,-3.7],[11.6,-4.45],[-9.35,-4.45],[-10.15,-3.65]],shade);
   path([[-10.15,-3.06],[10.8,-3.06],[10.8,-3.92],[-10.15,-3.92]],pale);
   path([[-10.15,-3.92],[10.8,-3.92],[11.6,-4.68],[-9.35,-4.68]],edge);
   // A second gently raised lintel, small corbelled stone tips and a
   // central solar crest make the entrance read as a carved torana.
   // This upper carving never contacts the ground or carries new flags.
   const rail=[[-11,-6.0],[-10.8,-7.6],[-9.25,-7.1],[-7.3,-6.3],[7.3,-6.3],[9.45,-7.15],[10.95,-7.6],[11.0,-6.1],[8.1,-4.8],[-8.1,-4.8]];
   path(rail,shade);
   path([[-10.65,-6.02],[-10.55,-7.03],[-8.9,-6.62],[-7.25,-5.92],[7.25,-5.92],[9.1,-6.67],[10.65,-7.08],[10.72,-6.09],[8.0,-5.16],[-8.0,-5.16]],face);
   path([[-10.55,-7.25],[-8.9,-6.84],[-7.25,-6.15],[7.25,-6.15],[9.1,-6.89],[10.65,-7.28]],edge,.55);
   for(let u of [-7.5,-4.5,-1.5,1.5,4.5,7.5])path([[u-.65,-5.47],[u,-5.9],[u+.65,-5.47]],pale,.35);
   path([[-3.0,-6.0],[3.15,-6.0],[2.35,-7.1],[-2.35,-7.1]],shade);
   path([[-2.45,-6.85],[2.55,-6.85],[2.04,-8.1],[-2.0,-8.1]],pale);
   oval(.1,-8.85,2.15,1.7,'#715937');oval(.15,-9.0,1.7,1.33,'#d1ab64');
   for(let i=0;i<8;i++){const t=i*TAU/8;
    path([[.15+Math.cos(t-.2)*.7,-9+Math.sin(t-.2)*.53],[.15+Math.cos(t)*1.55,-9+Math.sin(t)*1.16],[.15+Math.cos(t+.2)*.7,-9+Math.sin(t+.2)*.53]],'#f0d59a');
   }
   oval(.2,-9,.62,.47,'#9d713d');
  }
'''+a
    assert s.count(a)==1
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_multan_torana_gateway(a.source.read_text()))
