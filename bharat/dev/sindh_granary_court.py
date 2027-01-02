"""Original period storage-court dressing. Keeps existing store shed, canopy,
anchors, production, transport and the same small cached lot. No new art files."""
from pathlib import Path

def apply_sindh_granary_court(s):
    if 'BHARAT_SINDH_GRANARY_COURT_V1' in s:return s
    a="""  }else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}
 });
}"""
    b="""  }else if(k==='store'){
   // BHARAT_SINDH_GRANARY_COURT_V1 — the existing storehouse, not another market.
   // The low stone loading apron is decorative inside the same store lot.
   const P=[[-17,4],[-3,-2],[22,7],[12,19],[-5,25],[-22,16]];
   path(P,'#594a3658');path(P.map(([u,v])=>[u+.5,v-.6]),'#9b815bc4');
   g.save();g.beginPath();P.forEach(([u,v],i)=>i?g.lineTo(u,v):g.moveTo(u,v));g.closePath();g.clip();
   for(let row=0;row<8;row++)for(let col=0;col<9;col++){
    const u=-24+col*5.3+(row%2)*2.3,v=-3+row*3.5;
    path([[u,v],[u+4.9,v+.2],[u+4.8,v+3.1],[u+.1,v+3]],['#b39a76be','#a88e68bd','#c2a881ae'][Math.floor(r()*3)]);
    path([[u+.2,v+.2],[u+4.8,v+.2]],'#d4bd977a',.35);
   }
   g.restore();
   path([[-22,16],[-5,25],[12,19]],'#7a6248b0',1);
   path([[-21.5,15.7],[-5,23.8],[11.8,18.2]],'#c1a57fc9',.55);
   // The existing canopy and masonry shed retain their exact anchors and scale.
   pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g);
   // Subdued durable grain sacks and closed terracotta storage jars set by the loading edge.
   const sack=(u,v,z=1)=>{
    oval(u-.6*z,v+.46*z,3.6*z,1.2*z,'#3d302857');
    path([[u-3*z,v-.2*z],[u-3.1*z,v-2.8*z],[u-1.6*z,v-3.8*z],[u+1.8*z,v-3.8*z],[u+3*z,v-2.1*z],[u+2.7*z,v-.2*z],[u,v+.35*z]],'#9b805d');
    path([[u-2.7*z,v-2.7*z],[u-1.4*z,v-3.5*z],[u+1.7*z,v-3.6*z],[u+2.7*z,v-2.2*z],[u+.15*z,v-1.65*z]],'#c2a778');
    path([[u-2.5*z,v-3*z],[u-1.3*z,v-2.25*z],[u+.8*z,v-2.35*z]],'#dac091b8',.52*z);
    path([[u-1.9*z,v-.9*z],[u+.15*z,v-.5*z],[u+1.8*z,v-.9*z]],'#76624890',.4*z);
    path([[u-.7*z,v-3.65*z],[u+.7*z,v-3.6*z]],'#706046',.5*z)
   }
   const jar=(u,v,z=1,light='#b98160')=>{
    oval(u-.6*z,v+.45*z,2.65*z,1.1*z,'#3e2b225f');
    path([[u-1.9*z,v],[u-2.45*z,v-2.2*z],[u-2.2*z,v-4.05*z],[u-1.25*z,v-5.0*z],[u+1.4*z,v-5*z],[u+2.35*z,v-3.8*z],[u+2.45*z,v-2.1*z],[u+1.85*z,v]],'#77523f');
    path([[u+.1*z,v-.12*z],[u+.8*z,v-4.55*z],[u+1.75*z,v-4.0*z],[u+2.12*z,v-2.1*z],[u+1.5*z,v-.25*z]],light);
    oval(u,v-4.95*z,1.55*z,.57*z,'#a97856');oval(u,v-5.14*z,1.42*z,.43*z,'#5f4936');
    path([[u-1.2*z,v-5.2*z],[u+1.25*z,v-5.2*z]],'#b49c72',.65*z);
    path([[u-1.9*z,v-2.25*z],[u-.3*z,v-1.9*z],[u+1.9*z,v-2.3*z]],'#a4785494',.45*z)
   }
   sack(-14,12,.94);sack(-8.9,14.2,1);sack(-18,17,.86);
   sack(-12.7,18.8,.97);sack(-6.8,19.9,.9);
   jar(2,15.5,.98,'#ae805c');jar(7.1,14.2,.86,'#ad9470');
   jar(4.7,19.2,1.08,'#c18a66');jar(10,17.9,.78,'#a7805a');
  }else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}
 });
}"""
    assert s.count(a)==1
    s=s.replace(a,b,1)
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_sindh_granary_court(a.source.read_text()))
