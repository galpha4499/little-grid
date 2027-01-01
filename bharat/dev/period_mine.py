"""Draw-only period mine for the campaign. The oil well and all economy rules remain untouched."""
from pathlib import Path

def apply_period_mine(s):
    if 'BHARAT_PERIOD_MINE_V1' in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('return b.s===0&&(b.traditional||c&&!expeditionHQ(c))&&[\'farm\',\'camp\',\'store\'].includes(b.k)&&ART.pastTown&&ART.build',
        "return b.s===0&&(b.k==='mine'&&S.sc&&!S.test||(b.traditional||c&&!expeditionHQ(c))&&['farm','camp','store'].includes(b.k))&&ART.pastTown&&ART.build")
    rep("  if(k==='farm'){\n   // Existing crop texture",
        """  // BHARAT_PERIOD_MINE_V1: shallow ore quarry, hand-sorted stone, timber shelter; same anchor and footprint.
  if(k==='mine'){
   // The visual ground footprint stays within the existing 40×26 mine lot.
   oval(-3,5,22,12,'#584a343e');oval(-4,3,20,10,'#94795870');
   const rim=[[-21,1],[-19,-3],[-17,-6],[-13,-7],[-10,-10],[-4,-9],[0,-9],[3,-7],[8,-6],[9,-2],[11,0],[8,4],[5,8],[-1,8],[-7,11],[-12,8],[-17,7],[-19,4]];
   path(rim,'#766044');path([[-21,1],[-17,-6],[-10,-10],[0,-9],[8,-6],[5,-4],[-6,-5],[-14,-3],[-17,2]],'#b09a71');
   path([[-16,1],[-10,-5],[-2,-6],[7,-3],[8,1],[2,5],[-7,7],[-14,4]],'#69543b');
   const hollow=[[-13,1],[-11,-1],[-9,-3],[-5,-3],[-2,-4],[1,-3],[5,-2],[4,0],[3,2],[-2,4],[-5,4],[-10,3]];
   path(hollow,'#453a2c');
   g.save();g.beginPath();hollow.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip();
   const depth=g.createRadialGradient(-3,-1,0,-3,-1,10);depth.addColorStop(0,'#302a22');depth.addColorStop(1,'#695640');g.fillStyle=depth;g.fillRect(-15,-6,24,13);
   for(let i=0;i<22;i++){let a=-13+r()*19,b=-4+r()*8;path([[a,b],[a+.7+r()*1.8,b+r()*.45]],'#c3ab7d20',.4)}g.restore();
   // Scored rock strata and scattered fine dust, within the chipped earth rim.
   g.save();g.beginPath();rim.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip();
   for(let i=0;i<65;i++){let a=-21+r()*32,b=-10+r()*21;if(a>-12&&a<5&&b>-4&&b<5)continue;path([[a,b],[a+.4+r()*2,b+(r()-.5)*.7]],i%2?'#d1b58b54':'#493d2d3e',.32+r()*.23)}g.restore();
   path([[-16,2],[-11,5],[-5,7],[5,4],[8,1]],'#9b835e',1);
   // A few slate-grey facets and golden-earth chips indicate ore, not machinery.
   function rock(u,v,w,h,i){
    oval(u-.5,v+.55,w*.58,h*.33,'#40382c65');
    const cols=[['#928b7a','#b1aa96','#676356'],['#817d70','#a8a492','#5c5b52'],['#a48d6d','#c3ac88','#77634c']];
    const [m,l,d]=cols[i%3],P=[[u-w*.46,v-h*.04],[u-w*.24,v-h*.62],[u+w*.12,v-h*.79],[u+w*.49,v-h*.35],[u+w*.39,v+h*.16],[u-w*.15,v+h*.23]];
    path(P,m);path([P[0],P[1],P[2],P[3],[u-.05*w,v-h*.23]],l);path([[u-.05*w,v-h*.23],P[3],P[4],P[5]],d);
   }
   for(let i=0;i<9;i++){let a=i*TAU/9,u=-5+Math.cos(a)*13.5,v=1+Math.sin(a)*7.2;if(i===1)continue;rock(u,v,2.5+r()*2.8,2.4+r()*1.7,i)}
   // Weather-beaten open-sided timber shade, roofed in small split planks.
   // Lower posts and ore sacks sit behind its eaves, not on the hauling lane.
   oval(12,0,10.5,4.8,'#332b2145');
   path([[5,-4],[5,-15]],'#5b4631',1.6);path([[5.3,-4],[5.3,-15]],'#b49a70',.5);
   path([[18,3],[18,-9]],'#5b4631',1.6);path([[18.3,3],[18.3,-9]],'#b49a70',.5);
   path([[21,-3],[21,-14]],'#59432d',1.5);
   path([[5,-4],[18,3],[21,-3],[8,-10]],'#7d674b');
   path([[7,-7],[11,-5],[11,-2],[7,-4]],'#ad9268');path([[15,-5],[19,-3],[19,-1],[15,-3]],'#9a825e');
   const roof=[[2,-14],[10,-22],[24,-15],[16,-7]];
   path(roof,'#a28a61');path([[2,-14],[16,-7],[16,-5],[2,-12]],'#705535');path([[16,-7],[24,-15],[24,-13],[16,-5]],'#624b32');
   for(let j=0;j<6;j++){let p=j/6,a=2+8*p,b=-14-8*p,c=16+8*p,d=-7-8*p;
    path([[a,b],[c,d]],j%2?'#7a6042':'#c2a97d',.48);
    path([[a+.8,b-.3],[c-.7,d-.3]],'#d1b78b60',.35)
   }
   path([[10,-22],[24,-15]],'#d4bd91',.58);
   g.save();g.beginPath();roof.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip();for(let i=0;i<27;i++){let a=2+r()*20,b=-22+r()*15;path([[a,b],[a+1.5+r()*3,b+.5+r()*1.2]],i%2?'#573e2c36':'#d8bb8e3b',.32)}g.restore();
   // Two small hand-sorted mounds at the front retain space for the original belt access.
   const piles=[[-13,9],[-2,12]];
   for(let j=0;j<piles.length;j++){const [a,b]=piles[j];oval(a,b,5.8,2.7,'#5a4b3650');for(let n=0;n<7;n++)rock(a+(r()-.5)*8,b+(r()-.5)*3.7,2+r()*2.5,1.8+r()*2.1,n+j)}
   for(let i=0;i<15;i++)oval(-20+r()*39,-7+r()*21,.38+r()*.5,.23+r()*.36,i%2?'#beaa8260':'#5d503a60')
  }else if(k==='farm'){
   // Existing crop texture""")
    rep("return ART.pastTown&&(k==='city'||['farm','camp','store'].includes(k)&&c&&!expeditionHQ(c))",
        "return ART.pastTown&&(k==='city'||k==='mine'&&S.sc&&!S.test||['farm','camp','store'].includes(k)&&c&&!expeditionHQ(c))")
    rep("}else if(k.startsWith('period-')&&['farm','camp','store'].includes(k.slice(7))&&ART.pastTown&&ART.build)g.drawImage(traditionalPicture(k.slice(7)),1,3,34,30);",
        "}else if((k==='mine'&&S?.sc&&!S.test||k.startsWith('period-')&&['mine','farm','camp','store'].includes(k.slice(7)))&&ART.pastTown&&ART.build)g.drawImage(traditionalPicture(k==='mine'?k:k.slice(7)),1,3,34,30);")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');before=p.read_text();after=apply_period_mine(before)
    if after!=before:p.write_text(after)
