"""Original draw-only timber bridge craft polish. Apply after bridge_banks.
The local terrain cleanup, crossing centres, bridge decal rectangle, existing
deck/rail width, world geometry, pathing and hit areas are unchanged.
"""
from pathlib import Path

def apply_bridge_timber_craft(s):
    if 'BHARAT_BRIDGE_TIMBER_CRAFT_V1' in s:return s
    begin=s.index('function drawAncientBridges(){')
    end=s.index('   // Worn earth ramps',begin)
    tail=s.index('  });\n  x.drawImage(picture,a-48,722,96,152);',end)
    s=s[:end]+'''   // BHARAT_BRIDGE_TIMBER_CRAFT_V1: earthen approach, hand-cut beams and low joined timber rails.
   // Keep the exact established bridge extent: deck -24..24, y -47..50,
   // end apron and bank feather unchanged, no new gameplay objects or crossing.
   for(let side of [-1,1]){
    const y=side*47,d=side;
    oval(-3,y+d*5,27,8,'#54442e47');oval(0,y+d*7,26,10,'#9b835c75');
    path([[-24,y-d*2],[24,y-d*2],[23,y+d*6],[17,y+d*11],[-16,y+d*11],[-23,y+d*6]],'#99805a78');
    path([[-17,y-d*3],[17,y-d*3],[18,y+d*9],[-18,y+d*9]],'#b8a17a84');
    // Worn dressed stone wing abutments at the existing ends: the central lane
    // is still earth, with no wall or post across the entrance.
    for(let edge of [-1,1]){
     let u=edge*20;
     path([[u-5,y-d*3],[u+5,y-d*3],[u+5,y+d*6],[u-5,y+d*6]],'#594c3a90');
     for(let j=0;j<3;j++)for(let k=0;k<2;k++){
      let a=u-4+k*4.8+(j%2)*.8,b=y+d*(j*3.0-.4),w=4.4+r()*.6,h=2.55+r()*.3;
      path([[a,b-1.3],[a+w,b-1.3],[a+w-.1,b+h-1.3],[a+.2,b+h-1.1]],['#8d7c64','#ac9879','#958469','#b29d7d'][Math.floor(r()*4)]);
      path([[a+.4,b-1.07],[a+w-.35,b-1.04]],'#e0cba289',.48);
      path([[a+.2,b+h-1.2],[a+w-.2,b+h-1.4]],'#534734b0',.48)
     }
    }
    for(let j=0;j<36;j++){let u=(r()-.5)*46,v=y+d*(3+r()*10);oval(u,v,.35+r()*.85,.18+r()*.46,['#65594356','#e2c89569','#8f765655'][j%3])}
   }
   // Cast shadow left of the old deck and visible water-darkened crossbeam ends.
   let beamShade=g.createLinearGradient(-34,0,-23,0);beamShade.addColorStop(0,'#25372b00');beamShade.addColorStop(1,'#24372d80');g.fillStyle=beamShade;g.fillRect(-34,-46,12,95);
   oval(-25,-47,7,3,'#25372b33');oval(-25,49,7,3,'#25372b33');
   g.fillStyle='#3e2e22';g.fillRect(-24,-47,48,97);
   g.fillStyle='#59432e';g.fillRect(-23,-47,46,94);
   // Use the actual pre-existing terrain sample to add very short contact glints
   // only where the adjacent exposed ground is water, never extend the banks.
   function water(u,v){
    const X=Math.round((u+66)*3),Y=Math.round((v+84)*3),i=(Y*396+X)*4;
    return source[i+2]>source[i]*1.12+5&&source[i+1]>source[i]*1.12+5
   }
   for(let y=-42;y<43;y+=16){
    g.fillStyle='#463124';g.fillRect(-25,y,50,2.9);g.fillStyle='#9f7c50';g.fillRect(-25,y-.3,50,.9);
    for(let side of [-1,1]){let u=side*23.8;
     // Wooden beam-end face with a small pegged vertical support, behind deck.
     path([[u-1.3,y+.1],[u+1.3,y+.1],[u+1.3,y+4.8],[u-1.3,y+4.8]],'#583e2a');
     path([[u+.15,y+.3],[u+1.0,y+.3],[u+1.0,y+4.55],[u+.15,y+4.55]],'#9c7850');
     path([[u-1.25,y-.45],[u+1.25,y-.45],[u+1.8,y+2.25],[u-1.25,y+2.1]],'#68492e');
     path([[u-1.23,y-.4],[u+1.18,y-.4],[u+1.47,y+.4],[u-1.2,y+.4]],'#b1925e');
     oval(u,y+1.2,.65,.42,'#392b20b0');
     if(water(side*38,y)){
      oval(side*26.3-.55,y+2.2,2.75,1.0,'#173f3d55');
      path([[side*25.7,y+2.8],[side*27.1,y+3.25],[side*28.2,y+2.8]],'#9ccdc989',.48)
     }
    }
   }
   // Hewn timber boards have staggered split joints, differential wear and
   // slightly chequered grain rather than long mechanically identical slats.
   const timber=['#92774f','#a68a5f','#886941','#a98c61','#967951','#826140','#a18154'];
   let y=-46,row=0;
   while(y<47.5){
    let h=Math.min(3.0+r()*1.1,47.5-y),u0=-19+r()*.38,u1=19-r()*.38;
    let join=-10+r()*20,split=row%3!==1;
    for(const [l,rgt] of split?[[u0,join-.16],[join+.16,u1]]:[[u0,u1]]){
     const wood=timber[Math.floor(r()*timber.length)];
     g.fillStyle=wood;g.fillRect(l,y,rgt-l,Math.max(.4,h-.27));
     const shade=g.createLinearGradient(l,0,rgt,0);shade.addColorStop(0,'#3d2a1930');shade.addColorStop(.6,'#ffffff00');shade.addColorStop(1,'#ffe3a21e');
     g.fillStyle=shade;g.fillRect(l,y,rgt-l,Math.max(.4,h-.27));
     path([[l+.2,y+.24],[rgt-.3,y+.24]],'#d0b47c90',.42);
     path([[l+.1,y+h-.12],[rgt-.1,y+h-.12]],'#39281db0',.50);
     for(let n=0;n<5;n++){let u=l+.3+r()*Math.max(.2,rgt-l-1.5),v=y+.65+r()*Math.max(.2,h-1.2),length=2+r()*8;
      path([[u,v],[Math.min(rgt-.25,u+length*.53),v+(r()-.5)*.35],[Math.min(rgt-.25,u+length),v+(r()-.5)*.48]],n%2?'#d0ad7270':'#563b2378',.22+r()*.17)}
    }
    if(split){path([[join-.18,y+.3],[join-.18,y+h-.25]],'#3e2c20d0',.32);path([[join+.28,y+.4],[join+.28,y+h-.3]],'#c8a2759c',.35)}
    if(row%4===2){let u=-12+r()*23,v=y+h*.52;oval(u,v,1.05,.36,'#69472b80');oval(u+.2,v,.5,.18,'#4d3421a0')}
    for(let u of [-17.2,17.2]){oval(u,y+h*.55,.43,.30,'#422f21cc');oval(u+.14,y+h*.48,.16,.11,'#dbb88592')}
    row++;y+=h
   }
   // Shallow cross-deck light and left rail shadow unify the many individual boards.
   const deckLight=g.createLinearGradient(-19,0,19,0);
   deckLight.addColorStop(0,'#392a1b55');deckLight.addColorStop(.13,'#58422b30');
   deckLight.addColorStop(.44,'#f4d9a00d');deckLight.addColorStop(.7,'#ecd69e17');
   deckLight.addColorStop(1,'#ffe3b319');g.fillStyle=deckLight;g.fillRect(-19,-46,38,93.5);
   // Sunlit raised timber rail, tenon posts and short bindings; all confined
   // to the existing kerb envelope and no painted cross-bar across the lane.
   for(let side of [-1,1]){
    const u=side*21;
    g.fillStyle='#4b3726';g.fillRect(u-2,-49,4,99);
    g.fillStyle='#7d5a36';g.fillRect(u-1.25,-49,2.5,97);
    path([[u-.7,-48.5],[u-.7,49]],'#b28c5c',.68);
    path([[u+1.5,-48],[u+1.5,50]],'#3d2c20bf',.75);
    for(let v=-45;v<47;v+=11.5){
     const low=v+5.75,top=v-5.10;
     // Cast shadow into the walkway and lower tucked rail face.
     path([[u-1.6,v+1.4],[u-4.9,v+4.7]],'#49301e77',1.6);
     path([[u-1.6,top],[u+1.7,top],[u+1.7,low-4],[u-1.6,low-4]],'#624727');
     path([[u-1.6,top],[u+1.7,top],[u+1.12,top-1.0],[u-1.1,top-1.0]],'#bc9860');
     path([[u+.9,top+.1],[u+.9,low-4.2]],'#caab74',.83);
     path([[u-1.4,top+.2],[u-.2,low-4.2]],'#392717a0',.70);
     path([[u-.92,top+.2],[u+.25,low-4.2]],'#a37a4ca5',.48);
    }
    for(let v=-45;v<49;v+=11.5){
     // Squared upright post with brighter top cap/pegged joint; height reads
     // above the deck but the post never enlarges the original 4.4-wide kerb.
     path([[u-2.2,v+.9],[u+1.8,v+.9],[u+1.8,v-6.2],[u-2.2,v-6.2]],'#47311e');
     path([[u-1.8,v+.4],[u+1.1,v+.4],[u+1.1,v-6.2],[u-1.8,v-6.2]],side<0?'#926d42':'#a47e4b');
     path([[u-2.0,v-6.2],[u+1.5,v-6.2],[u+.9,v-7.3],[u-1.5,v-7.3]],'#d0ad75');
     path([[u-1.5,v-1.4],[u+1.3,v-1.4]],'#5a462cdd',.52);
     path([[u-1.5,v-2.1],[u+1.3,v-2.1]],'#c3a575c9',.52);
     oval(u-.1,v-4.3,.45,.36,'#65482e')
    }
   }
'''+s[tail:]
    s=s.replace("decal('period-bridge-bank-v1-'+a,96,152","decal('period-bridge-timber-craft-v1-'+a,96,152",1)
    return s
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_bridge_timber_craft(a.source.read_text()))
