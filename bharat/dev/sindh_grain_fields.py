"""Original camera-matched period grain fields. Draw only: exactly the existing farm
polygon, hut, lot, job rates, map, pathing and workers. No external art or assets.
"""
from pathlib import Path

def apply_sindh_grain_fields(s):
    if 'BHARAT_SINDH_GRAIN_FIELDS_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep('function traditionalPicture(k){\n return decal(\'villager-work-\'+k,94,82,(g,r,oval,path)=>{','''// BHARAT_SINDH_GRAIN_FIELDS_V1 — native camera, varied hand-planted grain furrows.
function periodFarmVariant(b){return Math.abs(b.i||0)%3}
function traditionalPicture(k,variant=0){
 return decal('villager-work-'+k+(k==='farm'?'-grain-'+variant:''),94,82,(g,r,oval,path)=>{''')
    i=s.index("  }else if(k==='farm'){",s.index('function traditionalPicture(k,variant=0)'))
    j=s.index("  }else if(k==='camp'){",i)
    s=s[:i]+'''  }else if(k==='farm'){
   // Exactly the previous irregular lot outline and little farm shelter.
   // Parallelogram coordinates follow the original 35° camera/field perspective.
   const P=[[-36,4],[-23,-6],[-8,-15],[7,-23],[22,-13],[38,1],[23,12],[9,20],[-5,29],[-21,18]];
   const F=(q,v)=>[-36+43*q+31*v,4-27*q+24*v];
   const pal=[
    {soil:'#8f7547',ridge:'#b7a05b',trough:'#765d36',stalk:'#796b36',grain:'#cba34d',light:'#e3c77a',dark:'#a1823d'},
    {soil:'#8b784d',ridge:'#b0a566',trough:'#76663e',stalk:'#778248',grain:'#c2ad5d',light:'#d9c981',dark:'#968c45'},
    {soil:'#8d7046',ridge:'#bc9c59',trough:'#785637',stalk:'#816d36',grain:'#d1aa56',light:'#e6c983',dark:'#a38142'}
   ][Math.max(0,Math.min(2,variant|0))];
   // Local decal RNG only: independent texture positions, no gameplay randomness.
   for(let n=0;n<(variant|0)*17;n++)r();
   oval(-3,6,32,20,'#544c3650');path(P,pal.soil);
   g.save();g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip();
   const soil=g.createLinearGradient(-33,0,35,0);
   soil.addColorStop(0,'#7e643e');soil.addColorStop(.6,pal.soil);soil.addColorStop(1,pal.ridge);
   g.fillStyle=soil;g.fillRect(-40,-27,83,59);
   // Fine dry earth mottling and little pebbles, broken rather than tiled.
   for(let n=0;n<125;n++){let [u,v]=F(r(),r());oval(u,v,.4+r()*1.35,.21+r()*.53,n%4===0?'#c8ad7760':n%3===0?'#55452c48':'#b0956160')}
   // Long parallel slightly irregular furrows replace the obvious repeating grid.
   const rows=10;
   for(let row=0;row<rows;row++){
    let v=.07+row*.095,curve=(q)=>v+Math.sin(q*TAU+row*.7)*.006;
    let ridge=[],trough=[];
    for(let n=0;n<8;n++){let q=.025+n*.136;ridge.push(F(q,curve(q)));trough.push(F(q,curve(q)+.043))}
    path(trough,pal.trough,1.0);path(ridge,pal.ridge,3.5);
    path(ridge,'#c2a76a55',.80);
    // Mature grain grows in uneven clumps, each with fine stalks, kernels and
    // small cast shade from the upper-right light. Sparse gaps preserve furrows.
    for(let n=0;n<25;n++){
     if(r()<.035)continue;
     let q=.035+n*.038+r()*.025,[u,y]=F(q,curve(q)+(r()-.5)*.037),h=1.75+r()*1.65;
     oval(u-.45,y+.27,1.20,.48,'#5c4b3355');
     oval(u+.12,y-h*.52,.89,.50,pal.grain+'85');
     for(let blade=0;blade<4;blade++){
      let dx=(blade-1.5)*(.45+r()*.24),hh=h*(.75+r()*.34),tip=u+dx+(r()-.5)*.31,top=y-hh;
      path([[u+(blade-1)*.11,y],[tip-dx*.16,y-hh*.57],[tip,top]],pal.stalk,.31);
      path([[tip-.14,top+.20],[tip+.17,top-.50]],blade===3?pal.dark:pal.grain,.72);
      path([[tip+.12,top+.04],[tip+.25,top-.40]],pal.light,.32);
     }
    }
   }
   // Narrow hand-tended earthen channels at the plot edge, not new roads/water.
   path([F(.025,.02),F(.975,.02)],'#6c54375e',1.35);
   path([F(.98,.05),F(.98,.96)],'#c1a06b83',1.1);
   g.restore();
   path([...P,P[0]],'#7258398e',1.05);path([[7,-23],[22,-13],[38,1]],'#c0a16e79',.75);
   // Existing small shelter and modest tied sheaves in the old storage corner.
   pastPiece(0,-22,-4,.52,g);
   for(let j=0;j<3;j++){
    let u=18+j*2.6,y=13+j*.65;oval(u-.5,y+.4,1.6,.72,'#51432f67');
    path([[u-1.5,y-.3],[u-1.1,y-2.8],[u-.4,y-3.9],[u+.4,y-3.6],[u+1.1,y-1.6],[u+1.5,y-.2]],pal.grain);
    for(let n=0;n<3;n++)path([[u-.75+n*.63,y-.27],[u-.62+n*.53,y-3.2+n*.17]],n===2?pal.dark:pal.light,.36);
    path([[u-1.2,y-1.45],[u+1.05,y-1.58]],'#86613f',.48)
   }
'''+s[j:]
    rep("const picture=traditionalPicture(b.k)","const picture=traditionalPicture(b.k,b.k==='farm'?periodFarmVariant(b):0)")
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_sindh_grain_fields(a.source.read_text()))
