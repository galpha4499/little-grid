"""A separate original monumental Sun Temple in the existing northern court.

Current north-only art: original existing grandTemple stone tower, selectively
stretched upper tiers, original warm pigment and solar symbolism. The base
remains inside the established wall feet. The first River village Devi shrine
is visually scaled down; its original game anchor, world/hit geometry and plot
are unchanged. The legacy royal courtyard and optional art fallbacks remain.
"""
from pathlib import Path

def apply_multan_monumental_precinct(s):
    if 'BHARAT_MULTAN_MONUMENTAL_PRECINCT_V1' in s:return s
    a='function multanSunTempleArt(art){'
    assert s.count(a)==1
    # Keep the exact original small solar relief available for missing grand art.
    s=s.replace(a,'function smallMultanSunTempleArt(art){',1)
    a="if(sunTempleCache?.art===art)return sunTempleCache.canvas;"
    assert s.count(a)==1
    s=s.replace(a,"if(sunTempleCache?.art===art&&!sunTempleCache.monumental)return sunTempleCache.canvas;",1)
    a="function templePiece(a,b,k=1,g=x,sun=false){if(ART.temple)g.drawImage(sun?multanSunTempleArt(ART.temple):ART.temple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else pastPiece(2,a,b,k,g,false)}"
    b='''// BHARAT_MULTAN_MONUMENTAL_PRECINCT_V1 — original grand solar shrine, not an exact historical reconstruction.
function multanSunTempleArt(art){
 const tower=ART.grandTemple||ART.deviTemple;
 if(art!==ART.temple||art.width!==132||art.height!==180)return art;
 if(!tower||tower.width!==132||tower.height!==180)return smallMultanSunTempleArt(art);
 if(sunTempleCache?.art===art&&sunTempleCache.tower===tower&&sunTempleCache.monumental)return sunTempleCache.canvas;
 try{
  const p=document.createElement('canvas');p.width=132;p.height=180;
  const g=p.getContext('2d',{willReadFrequently:true});
  // The inherited stone plinth, portico and shadow are unchanged. Only the
  // original upper spire stretches: the finial keeps its natural proportions.
  g.drawImage(tower,0,110,132,70,0,110,132,70);
  g.drawImage(tower,0,52,132,58,0,22,132,88);
  g.drawImage(tower,0,38,132,14,0,8,132,14);
  const src=g.getImageData(0,0,132,180);
  g.globalCompositeOperation='source-atop';
  const pg=(P,c)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.fillStyle=c;g.fill()};
  const ln=(P,c,w=.8)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()};
  const oval=(u,v,a,b,c)=>{g.beginPath();g.ellipse(u,v,a,b,0,0,TAU);g.fillStyle=c;g.fill()};
  const sY=v=>22+(v-52)*88/58;
  // Warm sandstone and brick pigments follow both projected faces, allowing
  // the inherited grain, moldings and westward shadows to show through.
  pg([[72,22],[37,sY(97)],[81,110],[79,42]],'#915e3d36');
  pg([[78,24],[106,sY(97)],[81,110],[79,42]],'#a9794147');
  // Raised gold/terracotta moldings on the existing ascending tiers.
  for(const [a,y,m,z,b,q] of [[62,58,77,65,88,58],[54,69,80,77,93,69],[47,79,82,87,98,79],[40,89,84,98,104,89],[35,99,85,110,109,99]]){
   const A=sY(y),M=sY(z),B=sY(q);
   pg([[a,A],[m,M],[b,B],[b,B+1.9],[m,M+1.95],[a,A+1.9]],'#a67747bc');
   ln([[a,A+.25],[m,M+.25],[b,B+.25]],'#e0b876dd',.82);
   ln([[a,A+1.7],[m,M+1.7],[b,B+1.7]],'#765332c6',.64)
  }
  // A prominent, embossed sun-disc in the dark projected tower face;
  // original radial design, no copied sacred image or asserted reconstruction.
  g.save();g.translate(65.6,80.7);g.transform(.88,.27,0,1,0,0);
  oval(-.55,.9,13.0,12.3,'#4a33249d');
  const metal=g.createLinearGradient(-11,6,10,-8);
  metal.addColorStop(0,'#775635');metal.addColorStop(.45,'#ba8f49');metal.addColorStop(1,'#e6c176');
  oval(0,0,12.3,11.65,metal);oval(0,0,10.85,10.35,'#a77a42');
  for(let i=0;i<12;i++){
   const t=i*TAU/12,a=t-.14,b=t+.14;
   pg([[Math.cos(a)*5.65,Math.sin(a)*5.4],[Math.cos(t)*10.1,Math.sin(t)*9.75],[Math.cos(b)*5.65,Math.sin(b)*5.4]],i>=6?'#ecd18b':'#c79a52')
  }
  oval(-.25,.25,5.25,5.0,'#6f5031');oval(0,0,4.65,4.42,'#c6a056');
  const sun=g.createRadialGradient(1.25,-1.3,.4,0,0,4.3);
  sun.addColorStop(0,'#fff0b5');sun.addColorStop(.47,'#ecd07f');sun.addColorStop(1,'#a5783a');
  oval(0,0,4.1,3.95,sun);g.restore();
  // The existing portico becomes a warm carved lintel and column base. The
  // actual dark doorway, original front stair and roof remain legible.
  pg([[40,114],[65,124],[78,119],[78,122],[65,127],[40,117]],'#a16d46bb');
  ln([[40,114.1],[65,124.1],[78,119.2]],'#dfb97cdd',.75);
  for(let j=0;j<4;j++){const u=44+j*5,v=116+j*1.98;pg([[u-.7,v+.5],[u,v-.7],[u+.7,v+.5]],'#e4c68caa')}
  // New decorative motifs must not alter the extended silhouette or the
  // original semi-transparent cast shadow. Preserve every original alpha.
  g.globalCompositeOperation='source-over';
  const result=g.getImageData(0,0,132,180);
  for(let j=0;j<result.data.length;j+=4){
   if(src.data[j+3]<250){for(let k=0;k<4;k++)result.data[j+k]=src.data[j+k]}
   else result.data[j+3]=src.data[j+3]
  }
  g.putImageData(result,0,0);
  sunTempleCache={art,tower,canvas:p,monumental:true};return p
 }catch{return smallMultanSunTempleArt(art)}
}
function templePiece(a,b,k=1,g=x,sun=false){
 if(ART.temple){
  const art=sun?multanSunTempleArt(ART.temple):ART.temple;
  if(sun&&sunTempleCache?.canvas===art&&sunTempleCache.monumental){
   // The existing court's small shrine anchor is unchanged. Width stays
   // within its existing side houses and walls; height stays in the 112×128 cache.
   const u=k*1.58,v=k*1.80;
   g.drawImage(art,0,0,132,180,a-22*u,b-38*v,44*u,60*v)
  }else g.drawImage(art,0,0,132,180,a-22*k,b-38*k,44*k,60*k)
 }else pastPiece(2,a,b,k,g,false)
}'''
    assert s.count(a)==1
    s=s.replace(a,b,1)
    a="if(i===2)grandTemplePiece(u,v,w,g);else if(i===6)grandGatePiece(u,v,w,g);"
    b="if(i===2)grandTemplePiece(u,v,kind==='river'&&S.sc?.map===1&&!S.test&&!S.prac?w*.67:w,g);else if(i===6)grandGatePiece(u,v,w,g);"
    assert s.count(a)==1
    s=s.replace(a,b,1)
    # Existing north-only court stamp: flatter ornate processional paving. No
    # change to old generic courtyard, wall feet, path, road or simulation.
    a="  // A low defensive enclosure, not an empty keep. Preserve the original wall feet."
    assert s.count(a)==1
    b='''  if(sun){
   // Richer ceremonial stonework purely within the original forecourt/path.
   // Under the structures/units, not obstacles or new lots.
   const left=[[-27,-10],[-25,15],[-17,25]],right=[[27,-10],[25,15],[17,25]];
   for(const P of [left,right]){
    path(P,'#88634581',2.5);path(P,'#c59d71b0',1.55);
    for(let i=1;i<P.length;i++){
     const [u,v]=P[i-1],[a,b]=P[i],du=a-u,dv=b-v,L=Math.hypot(du,dv);
     for(let n=2;n<L-1;n+=3.9){let x=u+du*n/L,y=v+dv*n/L;
      path([[x-du/L*.9,y-dv/L*.9],[x-dv/L*.64,y+du/L*.64],[x+du/L*.9,y+dv/L*.9],[x+dv/L*.64,y-du/L*.64]],'#e1c99eaf')}
    }
   }
   // Abstract floral inset (not a copied historical seal) in the gate approach.
   // Flat decor remains visibly walkable under the original open gate.
   const [u,v]=[0,23.2];
   oval(u,v,7.2,4.15,'#87654d9d');oval(u,v,6.45,3.6,'#d1ad79cf');oval(u,v,5.2,2.9,'#a978559f');
   for(let i=0;i<8;i++){let t=i*TAU/8,a=t-.27,b=t+.27;
    path([[u+Math.cos(t)*1.2,v+Math.sin(t)*.68],[u+Math.cos(a)*3.5,v+Math.sin(a)*1.95],[u+Math.cos(t)*4.6,v+Math.sin(t)*2.56],[u+Math.cos(b)*3.5,v+Math.sin(b)*1.95]],'#e6c998b9')}
   oval(u,v,1.25,.7,'#795938b4');
  }
'''+a
    return s.replace(a,b,1)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve();a.output.write_text(apply_multan_monumental_precinct(a.source.read_text()))
