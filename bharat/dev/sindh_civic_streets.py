"""Original draw-only civic court and market textile refinement.
Old city, court, paths, market goods, building anchors, job and hit areas remain
identical. No new asset, worker, terrain feature or gameplay structure.
"""
from pathlib import Path

def apply_sindh_civic_streets(s):
    if 'BHARAT_SINDH_CIVIC_STREETS_V1' in s:return s
    i=s.index('function grandSindhGround(kind){')
    j=s.index('function grandSindhCore(g,a,b,f=.95,tier=0,kind=',i)
    old=s[i:j]
    a=old.index('  // Soften edges')
    b=old.index('  // The river footway',a)
    old=old[:a]+'''  // BHARAT_SINDH_CIVIC_STREETS_V1 — old civic precinct, nuanced warm material.
  // A softly mottled packed-earth surface inside the same existing oval.
  g.save();g.scale(1,40/65);
  const ground=g.createRadialGradient(0,7,4,0,7,65);
  ground.addColorStop(0,'#99826083');ground.addColorStop(.68,'#a5946b89');ground.addColorStop(1,'#9d8a5700');
  g.fillStyle=ground;g.fillRect(-65,-58,130,130);g.restore();
  for(let n=0;n<110;n++){let t=r()*TAU,q=Math.sqrt(r()),u=Math.cos(t)*60*q,v=5+Math.sin(t)*36*q;
   oval(u,v,.9+r()*2.8,.6+r()*1.45,['#6e67434a','#c6ae7a4e','#907a5141','#cbb99645'][n%4])
  }
  const east=kind==='east',river=kind==='river',cx=river?4:0;
  // Existing market footprint only: compacted frontage under the same stall,
  // softly shaded into grass so it sits on a working court rather than a lawn.
  const [mx,my]=river?[-36,29]:east?[-53,1]:[-29,26];
  oval(mx-1,my+.7,13.5,6.3,'#6d59464b');
  oval(mx,my+2.1,12.5,5.2,'#b49b6f8e');
  for(let n=0;n<42;n++){let u=mx+(r()-.5)*19,v=my+(r()-.5)*7.4;oval(u,v,.3+r()*.65,.17+r()*.38,['#806a474f','#debe8a59','#a28b5b65'][n%3])}
  for(let n=0;n<7;n++){let u=mx-9.5+n*3.15,v=my+5;path([[u,v],[u+2.9,v-.15]],'#d0b68a75',.52)}

  const court=[[cx-25,-24],[cx+25,-24],[cx+28,19],[cx+15,31],[cx-16,31],[cx-28,19]];
  // The very same sandstone courtyard perimeter: individual weathered stone
  // slabs, warm edges and a thin chisel-cut border, never a new raised obstacle.
  path(court,'#9c8966b0');g.save();g.beginPath();court.forEach(([u,v],i)=>i?g.lineTo(u,v):g.moveTo(u,v));g.closePath();g.clip();
  const stone=['#c1ab83bf','#b29b75cb','#b8a17cc9','#cbb58ecd','#a99370bd','#c4ad87bf'];
  for(let row=0;row<15;row++)for(let col=0;col<13;col++){
   let u=cx-30+col*4.8+(row%2)*2.2,v=-25+row*3.8,w=4.45+r()*.18,h=3.37+r()*.21;
   path([[u+.1,v],[u+w-.14,v+.12],[u+w,v+h-.21],[u+.14,v+h]],stone[Math.floor(r()*stone.length)]);
   path([[u+.28,v+.25],[u+w-.28,v+.25]],'#e4cda087',.37);
   path([[u+.18,v+h-.08],[u+w-.12,v+h-.2]],'#7763487e',.34);
   if((row+col)%6===0)path([[u+2,v+.5],[u+1.55,v+1.5],[u+2.3,v+2.8]],'#8a755345',.24);
   if((row*3+col)%4===1)oval(u+1+r()*2,v+.8+r()*1.5,.55+r()*.24,.25,'#916f474a')
  }
  const edge=[...court,court[0]];
  path(edge,'#745f487f',2.35);path(edge,'#d8c096b7',1.22);
  const inset=court.map(([u,v])=>[cx+(u-cx)*.92,3+(v-3)*.92]);path([...inset,inset[0]],'#a48b6590',.65);
  for(let n=0;n<43;n++){let u=cx-26+r()*52,v=-24+r()*54;oval(u,v,.42+r()*.44,.18+r()*.28,['#7568473c','#c9b08866','#c7a98060'][n%3])}
  g.restore();
'''+old[b:]
    a=old.index('  for(const P of lanes){')
    b=old.index('  for(let n=0;n<68;n++)',a)
    old=old[:a]+'''  for(const P of lanes){
   // Same route coordinates and 6.0 footprint, soft ochre hardpack with
   // tiny mismatched stone borders and granular tread (not modern paving).
   path(P,'#735c416b',6.0);path(P,'#b69c72bf',4.7);path(P,'#ccb58ba8',2.6);
   for(let q=1;q<P.length;q++){const [x0,y0]=P[q-1],[x1,y1]=P[q],dx=x1-x0,dy=y1-y0,d=Math.hypot(dx,dy),nx=-dy/d,ny=dx/d;
    for(let n=1.0;n<d-1.2;n+=2.45){let u=x0+dx*n/d,v=y0+dy*n/d;
     for(const side of [-1,1]){
      const c=side*(2.15+r()*.15),a=u+nx*c,b=v+ny*c;
      path([[a-dx/d*.80,b-dy/d*.80],[a+dx/d*.80,b+dy/d*.80]],['#ddc59a7f','#9f866294','#c6ac83ac'][Math.floor(r()*3)],.58);
     }
     if(r()>.48)oval(u+(r()-.5)*1.55,v+(r()-.5)*.85,.24+r()*.35,.17+r()*.16,'#92734a66')
    }
   }
  }
'''+old[b:]
    # Existing market goods asset at original 22x14 anchor and no additional stall.
    a=old.index('  // Two small woven mats beside an existing shop')
    b=old.index('  const jar=',a)
    old=old[:a]+'''  // The same goods group beside existing market: woven mats, dyed cloth,
  // stacked folds and grain baskets rather than any new shop or fixture.
  oval(-1,2,9,4,'#352c2059');
  path([[-9,-1],[-4,-3],[1,0],[-4,2]],'#766954');
  path([[-8.65,-.91],[-4,-2.7],[.6,.03],[-4,1.7]],'#866d57');
  path([[-9,-1],[-4,-3],[1,0],[-4,2],[-9,-1]],'#d1b182',.43);
  for(let j=0;j<4;j++)path([[-8+j*1.12,-.7-j*.40],[-3+j*1.12,1.2-j*.40]],j%2?'#6a8791':'#c9a77b',.55);
  // Low textile bundles in muted madder and indigo, lying on the old mat.
  for(const [u,v,c,hi] of [[-6.3,-.4,'#a1614d','#c89371'],[-3.65,-1.5,'#567882','#9eaaa4']]){
   path([[u-1.85,v-.88],[u+.55,v-1.65],[u+2.2,v-.7],[u-.15,v+.22]],c);
   path([[u-1.85,v-.88],[u-.15,v+.22],[u-.15,v+1.0],[u-1.85,v-.1]],'#584a3b');
   path([[u-.15,v+.22],[u+2.2,v-.7],[u+2.2,v+.05],[u-.15,v+1.0]],c);
   path([[u-1.4,v-.7],[u+.5,v-1.35],[u+1.6,v-.68]],hi,.42);
   path([[u-.95,v-.5],[u+.7,v-.02]],'#e2c49a9a',.34)
  }
'''+old[b:]
    anchor="  jar(2,-1,1);jar(4.4,0,.78);"
    assert old.count(anchor)==1
    old=old.replace(anchor,anchor+"""
  // Small tied cloth sacks at the same goods group, scaled below a villager.
  for(const [u,v,k] of [[7.2,1.8,1],[8.8,3.1,.76]]){
   oval(u-.5,v+.55,1.6*k,.65*k,'#3f322350');
   path([[u-.5*k,v-2.9*k],[u+.55*k,v-2.9*k],[u+1.25*k,v-1.1*k],[u+1.0*k,v],[u-.95*k,v],[u-1.30*k,v-1.0*k]],'#b69d70');
   path([[u+.35*k,v-2.55*k],[u+.83*k,v-1.1*k],[u+.62*k,v-.15*k]],'#d2bc92',.45*k);
   path([[u-.7*k,v-2.4*k],[u+.75*k,v-2.4*k]],'#6f5737',.42*k)
  }
""",1)
    old=old.replace("decal('grand-sindh-ground-'+kind,144,94","decal('grand-sindh-civic-street-v1-'+kind,144,94",1).replace("decal('period-market-courtyard-goods',22,14","decal('period-market-courtyard-textiles-v1',22,14",1)
    return s[:i]+old+s[j:]

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_sindh_civic_streets(a.source.read_text()))
