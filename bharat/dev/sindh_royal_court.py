"""Original royal courtyard/residence art. Draw-only improvement within the same
fortified village: original wall feet, building anchors, minor shrine, gate path
and simulation remain unchanged. Optional original residence asset falls back to
the existing courtyard house.
"""
from pathlib import Path

def apply_sindh_royal_court(s):
    if 'BHARAT_SINDH_ROYAL_COURT_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('pastTownLife:0,temple:0,grandTemple:0','pastTownLife:0,temple:0,royalResidence:0,grandTemple:0')
    rep("'pastTownLife','temple','grandTemple'","'pastTownLife','temple','royalResidence','grandTemple'")
    rep("if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife')return;",
        "if(k==='grandTemple'||k==='grandGateway'||k==='pastTownLife'||k==='royalResidence')return;")
    rep("function drawPastFort(b){\n const picture=decal('old-sindhi-fort-sandstone',112,128,(g,r,oval,path)=>{",
        """// BHARAT_SINDH_ROYAL_COURT_V1 — original compact royal residence + layered paved interior.
function royalResidencePiece(a,b,k,g){
 if(ART.royalResidence)g.drawImage(ART.royalResidence,0,0,132,180,a-22*k,b-38*k,44*k,60*k);
 else pastPiece(1,a,b,k,g)
}
function drawPastFort(b){
 const picture=decal('old-sindhi-fort-royal-court-v1',112,128,(g,r,oval,path)=>{""")
    i=s.index("  // Weathered ochre courtyard",s.index('function drawPastFort(b){'))
    j=s.index("  // A low defensive enclosure",i)
    s=s[:i]+'''  // Existing walled court becomes a lived-in royal household: worn sandstone
  // side terraces and a clear central approach. No new lot/obstacle or gate.
  oval(-3,9,38,24,'#66543b56');oval(0,10,34,23,'#b4a07d6c');
  const court=[[-29,-13],[29,-13],[29,21],[18,30],[-18,30],[-29,21]];
  path(court,'#aa9473b0');
  g.save();g.beginPath();court.forEach(([u,v],i)=>i?g.lineTo(u,v):g.moveTo(u,v));g.closePath();g.clip();
  // Fine weathered flagstones, deliberately broken up by the side platforms.
  for(let row=0;row<10;row++)for(let col=0;col<13;col++){
   let a=-30+col*4.8+(row%2)*1.8,v=-12+row*4.4;
   path([[a,v],[a+4.52,v],[a+4.52,v+4.05],[a,v+4.05]],['#baa58295','#aa92709b','#c4ae8b90','#94806478'][Math.floor(r()*4)]);
   path([[a+.25,v+.30],[a+4.28,v+.30]],'#e0c8a272',.35);
   if((row+col)%5===0)path([[a+2.1,v+.7],[a+1.4,v+2.2],[a+2.6,v+3.3]],'#7e694a48',.28);
  }
  for(let n=0;n<50;n++){let a=-28+r()*56,v=-11+r()*39;oval(a,v,.25+r()*.66,.15+r()*.36,['#7b694a55','#cbb7905b','#a98d615a'][n%3])}
  // Low sandstone terrace edges in the original house-side courtyards.
  function terrace(P){
   path(P.map(([u,v])=>[u-1.1,v+1.65]),'#65523d68');
   path(P.map(([u,v])=>[u,v+.95]),'#937a58');
   path(P,'#c4ae89ad');
   const A=P[P.length-1],B=P[P.length-2];
   path([A,B,[B[0],B[1]+.95],[A[0],A[1]+.95]],'#927657');
   path([A,B],'#dcc49a',.65);
  }
  terrace([[-27,-13],[-13,-13],[-10,8],[-26,12]]);
  terrace([[13,-13],[27,-13],[26,12],[10,8]]);
  // Clear ceremonial approach from the existing south gate, warm compacted stone.
  path([[-7.5,8],[7.5,8],[10,34],[-10,34]],'#c0aa8098');
  for(let v=10;v<34;v+=4.6)path([[-7.1-(v-10)*.085,v],[7.1+(v-10)*.085,v]],'#9d866565',.56);
  for(let v=11;v<34;v+=5.1){let w=7.4+(v-11)*.09;
   path([[-w,v],[-w+2.4,v],[-w+2.4,v+1.55],[-w,v+1.55]],'#c8b28b');
   path([[w-2.4,v],[w,v],[w,v+1.55],[w-2.4,v+1.55]],'#c8b28b');
  }g.restore();
  // Tiny stone planter/greenery groups beside, not on, the main gate passage.
  for(const [u,v] of [[-14,7],[14,7]]){
   oval(u-.8,v+.8,3.4,1.8,'#31402965');
   path([[u-2.9,v-1.3],[u+2.9,v-1.3],[u+2.3,v+1.4],[u-2.3,v+1.4]],'#ad946a');
   oval(u,v-1.35,2.9,1.45,'#d0b88b');oval(u,v-1.35,2.3,1.0,'#817d4a');
   for(let n=0;n<7;n++)oval(u-1.7+r()*3.4,v-2.0-r()*1.8,.62+r()*.67,.42+r()*.62,['#53673b','#7b8849','#99a15f'][n%3]);
  }
  // Small woven textile beside the royal residence; kept off the central path.
  path([[16,-1],[23,-1],[24,3],[16,3]],'#847d64');
  path([[16.3,-.65],[22.65,-.65],[23.4,2.7],[16.3,2.7]],'#667e80');
  for(let n=0;n<4;n++)path([[16.8+n*1.6,-.35],[17.2+n*1.6,2.45]],'#c7aa78',.39);
  path([[16.2,-1],[23,-1]],'#d1b48b',.45);path([[16.2,3],[24,3]],'#d1b48b',.45);
'''+s[j:]
    # The same rear-right domestic site becomes the compact royal residence;
    # its body width is no larger than the prior house, and the backdrop shrine
    # and all other building positions/scales are preserved.
    rep("const homes=[[0,-23,-13,.87],[1,22,-15,.91],[2,1,-6,.80],[3,-21,10,.82],[0,22,10,.85]];",
        "const homes=[[1,-23,-13,.87],[7,22,-15,.91],[2,1,-6,.80],[3,-21,10,.82],[0,22,10,.85]];")
    rep("for(const [kind,a,b,k] of homes)if(kind!==2)pastShadow(kind,a,b,k,g);",
        "for(const [kind,a,b,k] of homes)if(kind!==2&&kind!==7)pastShadow(kind,a,b,k,g);")
    rep("if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);else pastPiece(kind,a,b,k,g,false)",
        "if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);else if(kind===7)royalResidencePiece(a,b,k,g);else pastPiece(kind,a,b,k,g,false)")
    return s

def apply_sindh_royal_court_sw(s):
    if './royalResidence.webp' in s:return s
    return s.replace('const files=[',"const files=['./royalResidence.webp',",1)

def apply_sindh_royal_court_offline_source(s):
    return s.replace("'pastTownLife','temple','grandTemple'","'pastTownLife','temple','royalResidence','grandTemple'")

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_royal_court(a.source.read_text()))
