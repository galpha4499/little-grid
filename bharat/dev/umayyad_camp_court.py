"""Original cached domestic camp details inside the existing standing compounds.
No new art files, objects, simulation, camp radius, route or encounter changes.
"""
from pathlib import Path

def apply_umayyad_camp_court(s):
 if 'BHARAT_UMAYYAD_CAMP_COURT_V1' in s:return s
 anchor='function drawCamp(b){'
 assert s.count(anchor)==1
 s=s.replace(anchor,"""// BHARAT_UMAYYAD_CAMP_COURT_V1 — decorative canvas, pottery and baggage,
// positioned in previously empty, already-rendered courtyard space.
const campCourtCache=new Map();
function campCourt(small){
 const key=small?'field':'main',old=campCourtCache.get(key);
 if(old)return old;
 const [ox,oy,w,h]=small?[92,114,125,58]:[188,188,190,90];
 const p=document.createElement('canvas');p.width=w;p.height=h;
 const g=p.getContext('2d');g.translate(-ox,-oy);
 const oval=(a,b,rx,ry,c)=>{g.beginPath();g.ellipse(a,b,rx,ry,0,0,TAU);g.fillStyle=c;g.fill()};
 const poly=(P,c)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.fillStyle=c;g.fill()};
 const line=(P,c,k=1)=>{g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.strokeStyle=c;g.lineWidth=k;g.stroke()};
 // Every small object is lit from the existing right side, shadow left.
 function pot(a,b,k,tone){
  g.save();g.translate(a,b);g.scale(k,k);
  oval(-3,2,8.7,3.2,'#2824194b');oval(-1,1,5.4,2.6,'#35282160');
  const mat=g.createLinearGradient(-6,0,6,-2);
  const colors=tone?['#72533d','#ae7d55','#ca9b70']:['#604b36','#997647','#bc9b64'];
  mat.addColorStop(0,colors[0]);mat.addColorStop(.58,colors[1]);mat.addColorStop(1,colors[2]);
  g.beginPath();g.moveTo(-3.6,-11);g.quadraticCurveTo(-7,-8,-6,-3);
  g.quadraticCurveTo(-4,2,0,2);g.quadraticCurveTo(5,2,6,-3);
  g.quadraticCurveTo(7,-8,3.6,-11);g.closePath();g.fillStyle=mat;g.fill();
  oval(0,-11,4.2,1.8,colors[2]);oval(0,-11.2,2.7,.9,'#4a3829');
  line([[-5,-4],[-2,-3],[3,-3],[5,-4]],'#6c4e365f',.7);
  line([[3,-9],[4.5,-6],[4,-4]],'#e6c58d91',.9);
  g.restore()
 }
 function bedroll(a,b,k){
  g.save();g.translate(a,b);g.scale(k,k);
  oval(-4,4,14,4,'#24201945');
  poly([[-13,-2],[8,-7],[14,-2],[14,2],[-7,8],[-13,3]],'#7d674a');
  poly([[-13,-2],[8,-7],[14,-2],[-7,4]],'#ba9a70');
  poly([[-7,4],[14,-2],[14,2],[-7,8]],'#947954');
  for(let j of [0,1]){
   const u=-5+j*11,v=-4-j*2.5;
   line([[u,v],[u+6,v+5],[u+6,v+9]],'#5e4b36',1.5);
   line([[u+1,v],[u+7,v+5]],'#d9be8e',.65)
  }
  oval(-10,3,2.2,3.6,'#9b8058');oval(-10,3,1.1,2.2,'#69543d');
  g.restore()
 }
 function yardMat(a,b,k){
  g.save();g.translate(a,b);g.scale(k,k);
  // Woven reed sitting mat in the empty area outside existing porch posts.
  poly([[-22,-5],[7,-13],[25,-5],[-3,5]],'#372b2338');
  const corners=[[-20,-6],[7,-14],[24,-6],[-3,3]];
  poly(corners,'#704937');poly([[-16,-6],[7,-12],[20,-6],[-3,1]],'#aa7b59');
  poly([[-12,-5],[7,-10],[16,-6],[-3,-1]],'#864f3e');
  for(let i=0;i<10;i++){let t=i/10;line([[-18+25*t,-6-7*t],[-1+25*t,2-7*t]],i%3===0?'#674431b0':'#d2b68990',.55)}
  line([[-18,-6],[-1,2]],'#d2b38a',1.0);line([[6,-13],[22,-6]],'#d2b38a',1);
  poly([[-5,-3],[2,-7],[9,-5],[2,-1]],'#be9d6f');poly([[-1,-3],[2,-5],[5,-4],[2,-2]],'#73503c');
  line([[-3,2],[22,-6]],'#73543e',1);
  for(let i=0;i<5;i++){const t=i/4;line([[-20+17*t,-6+9*t],[-22+17*t,-5+9*t]],'#d0b180',.6)}
  g.restore()
 }
 if(small){
  yardMat(157,159,.78);pot(104,134,.75,1);pot(112,141,.65,0);
  bedroll(209,141,.7);pot(210,128,.75,0)
 }else{
  yardMat(281,242,1.20);pot(213,214,1,1);pot(224,224,.82,0);pot(203,227,.67,0);
  bedroll(345,230,.95);bedroll(349,241,.88);pot(354,215,.88,0);
 }
 const result={canvas:p,ox,oy};campCourtCache.set(key,result);return result
}
function drawCamp(b){""",1)
 anchor='  x.drawImage(down?art:campCloth(art,small),b.x-ax*scale,b.y-ay*scale,art.width*scale,art.height*scale);'
 assert s.count(anchor)==1
 s=s.replace(anchor,anchor+"""
  // Keep the existing destroyed image and missing/incompatible art fallback.
  if(!down&&art.width===(small?309:557)&&art.height===(small?194:340)){
   const p=campCourt(small);x.drawImage(p.canvas,b.x+(p.ox-ax)*scale,b.y+(p.oy-ay)*scale,p.canvas.width*scale,p.canvas.height*scale)
  }""",1)
 return s

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
 assert a.source.resolve()!=a.output.resolve()
 a.output.write_text(apply_umayyad_camp_court(a.source.read_text()))
