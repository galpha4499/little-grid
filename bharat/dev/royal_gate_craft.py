"""Original royal gate-facade material and textile ornament, draw-only.
Retains all original masonry alpha/scale, wall feet, courtyard, buildings,
open gate and simulation. No new structures, resources, imported assets.
"""
from pathlib import Path

def apply_royal_gate_craft(s):
    if 'BHARAT_ROYAL_GATE_CRAFT_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function royalSandstoneCell(col,row){\n return decal('royal-sandstone-'+col+'-'+row,48,56,(g)=>{",
        """// BHARAT_ROYAL_GATE_CRAFT_V1 — original warm sandstone masonry material.
function royalSandstoneCell(col,row){
 return decal('royal-sandstone-craft-v1-'+col+'-'+row,48,56,(g)=>{""")
    rep("if(!blue){d[i]=clampMath(l*1.11+8);d[i+1]=clampMath(l*1.02+5);d[i+2]=clampMath(l*.83+3)}",
        """if(!blue){
     // Same existing masonry pixels/alpha. Accent the old chiseled relief
     // with warmer sandstone, shadowed mortar and sparse material variation.
     const X=(i/4)%144,Y=Math.floor(i/576),grain=Math.sin(X*.41+Y*.13)*1.8+Math.sin(Y*.65-X*.21)*1.4;
     const shade=(l-128)*.06;
     d[i]=clampMath(l*1.09+14+grain+shade);
     d[i+1]=clampMath(l*.98+6+grain+shade);
     d[i+2]=clampMath(l*.76+4+grain+shade)
    }""")
    rep("""  for(let a of [-9,9]){
   path([[a-1.5,21],[a+1.5,21],[a+1.5,13],[a-1.5,13]],'#63503d');
   path([[a-.8,13],[a-.8,21]],'#a8875b',1);
  }
  // A small royal blue pennant on a gatepost, within the original footprint.
  path([[9,14],[9,-1]],'#4e4334',1.15);path([[9.4,14],[9.4,-1]],'#c1ab78',.4);
  path([[9,-1],[15,1],[21,0],[18,4],[21,7],[15,6],[9,5]],'#476d8f');
  path([[9,-1],[15,1],[21,0]],'#c6aa75',.65);
  path([[9,5],[15,6],[21,7]],'#9e854f',.6);
  oval(9,-1,.8,.8,'#bba16d');""",
        """  // Existing gate wings: two very small woven court cloths sit on the masonry
  // facade rather than the lane. No new wall/arch or opening obstruction.
  if(ART.walls)for(const u of [-19,19]){
   path([[u-3.0,13.6],[u+2.7,13.6],[u+2.7,20.5],[u+.15,19.3],[u-2.4,20.5]],'#52433570');
   path([[u-2.7,13.2],[u+2.6,13.2],[u+2.2,19.9],[u-.2,18.8],[u-2.5,19.9]],'#466781');
   path([[u-2.5,13.45],[u+2.3,13.45]],'#bea175',.62);
   path([[u-2.5,13.8],[u-2.3,19.35],[u-.2,18.32],[u+2,19.35],[u+2.3,13.8]],'#bda16b',.37);
   path([[u-.75,14.1],[u-.60,18.6]],'#89a1a6a0',.50);
   path([[u+1.1,14.1],[u+1.0,18.6]],'#2c4d64b0',.48);
   path([[u-3.05,13.1],[u+2.92,13.1]],'#9f8054',.58);
  }
  // Original gatepost positions: carved sandstone feet and wood/bronze joints,
  // same width, height and open route as the earlier drawing.
  for(let a of [-9,9]){
   path([[a-1.5,21],[a+1.5,21],[a+1.5,13],[a-1.5,13]],'#6c5234');
   path([[a-.85,13],[a-.85,21]],'#b18d59',.96);
   path([[a-1.4,19.9],[a+1.4,19.9],[a+1.4,21],[a-1.4,21]],'#9e8052');
   path([[a-1.4,13],[a+1.4,13],[a+1.4,14.15],[a-1.4,14.15]],'#c1a16b');
   path([[a-1.25,16.15],[a+1.25,16.15]],'#bd9855',.68)
  }
  // Same royal pennant outline; folds and ochre stitchwork catch eastern light.
  path([[9,14],[9,-1]],'#4e4334',1.15);path([[9.4,14],[9.4,-1]],'#c1ab78',.4);
  path([[9,-1],[15,1],[21,0],[18,4],[21,7],[15,6],[9,5]],'#496d88');
  path([[9,-1],[15,1],[15.5,6],[9,5]],'#66899b');
  path([[15,1],[18,4],[15.5,6]],'#365a70');
  path([[9,-1],[15,1],[21,0]],'#d4b174',.73);
  path([[9,5],[15,6],[21,7]],'#c09a58',.65);
  path([[9.65,.2],[14.25,1.65],[20.0,.88]],'#e1c38b99',.35);
  oval(9,-1,.8,.8,'#c9ad6e');""")
    return s
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_royal_gate_craft(a.source.read_text()))
