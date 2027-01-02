"""Original solar relief at the existing protected shrine within the northern royal courtyard on Map 2.
Creative alternate-history representation, not an architectural reconstruction.
The source shrine cell, alpha, scale, position and all other locations stay.
"""
from pathlib import Path

def apply_multan_sun_temple_art(s):
 if 'BHARAT_MULTAN_SUN_TEMPLE_ART_V1' in s:return s
 anchor='function templePiece(a,b,k=1,g=x){if(ART.temple)g.drawImage(ART.temple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else pastPiece(2,a,b,k,g,false)}'
 assert s.count(anchor)==1
 s=s.replace(anchor,"""// BHARAT_MULTAN_SUN_TEMPLE_ART_V1 — a small original gilded solar relief.
// A creative visual identifier for this scenario, not a historical reconstruction.
let sunTempleCache=null;
function multanSunTempleArt(art){
 if(art!==ART.temple||art.width!==132||art.height!==180)return art;
 if(sunTempleCache?.art===art)return sunTempleCache.canvas;
 const p=document.createElement('canvas');p.width=132;p.height=180;
 const g=p.getContext('2d');g.drawImage(art,0,0);g.globalCompositeOperation='source-atop';
 // Follow the existing dark north-west face; relief stays inside stone silhouette.
 g.save();g.translate(62.9,101.7);g.transform(.90,.33,0,1,0,0);
 const disc=(a,b,r,c)=>{g.beginPath();g.arc(a,b,r,0,TAU);g.fillStyle=c;g.fill()};
 const stroke=(r,c,w)=>{g.beginPath();g.arc(0,0,r,0,TAU);g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 disc(-.9,.75,9.0,'#3e2c1d9c');
 const bronze=g.createLinearGradient(-9,0,8,-4);
 bronze.addColorStop(0,'#725132');bronze.addColorStop(.50,'#b28d50');bronze.addColorStop(1,'#e1c17b');
 disc(0,0,8.5,bronze);disc(0,0,7.45,'#a17d43');
 stroke(7.65,'#d8b873',.60);
 // Solar rays embossed in the already existing facade plane.
 for(let i=0;i<12;i++){const a=i*TAU/12,lo=a-.105,hi=a+.105;
  g.beginPath();g.moveTo(Math.cos(lo)*4.15,Math.sin(lo)*4.15);
  g.lineTo(Math.cos(a)*7.05,Math.sin(a)*7.05);
  g.lineTo(Math.cos(hi)*4.15,Math.sin(hi)*4.15);g.closePath();
  g.fillStyle=i>=6?'#e3c180':'#c8a35c';g.fill()
 }
 disc(-.30,.30,4.05,'#76512d');disc(0,0,3.50,'#c5a059');
 const sun=g.createRadialGradient(1.2,-1.3,.35,0,0,3.6);
 sun.addColorStop(0,'#fff0b7');sun.addColorStop(.43,'#efd187');sun.addColorStop(1,'#a97b39');
 disc(0,0,2.75,sun);g.restore();g.globalCompositeOperation='source-over';
 sunTempleCache={art,canvas:p};return p
}
function templePiece(a,b,k=1,g=x,sun=false){if(ART.temple)g.drawImage(sun?multanSunTempleArt(ART.temple):ART.temple,0,0,132,180,a-22*k,b-38*k,44*k,60*k);else pastPiece(2,a,b,k,g,false)}""",1)
 anchor="if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);"
 assert s.count(anchor)==1
 s=s.replace(anchor,"if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g,sun);",1)
 # Keep the historical generic court cache independent of the current Northern court.
 anchor="function drawPastFort(b){\n const picture=decal('old-sindhi-fort-royal-court-v1',112,128,"
 assert s.count(anchor)==1
 s=s.replace(anchor,"function drawPastFort(b){\n const sun=!!(S.sc?.royalIntro&&!S.test&&!S.prac&&S.sc.fort===b.i);\n const picture=decal(sun?'north-multan-sun-court-v1':'old-sindhi-fort-royal-court-v1',112,128,",1)
 return s

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
 assert a.source.resolve()!=a.output.resolve()
 a.output.write_text(apply_multan_sun_temple_art(a.source.read_text()))
