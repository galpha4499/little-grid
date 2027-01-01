"""Keep the villages visually preindustrial using the existing farm texture and period settlement atlas."""
from pathlib import Path
import re
root=Path('bharat');p=root/'index.html';s=p.read_text()
if 'BHARAT_PERIOD_VILLAGES_V1' not in s:
    def rep(a,b):
        global s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('function lotOpen(c,a,b,kept){',"""function lotOpen(c,a,b,kept){
 if(!kept&&b>744&&b<852&&[188,528,858].some(x=>Math.abs(a-x)<32))return false;""")
    rep('pave(lane_(c),3.2,age(N(c.s)))','pave(lane_(c),3.2,expeditionHQ(c)?age(N(c.s)):0)')
    rep('function drawBuilding(b){',"""// BHARAT_PERIOD_VILLAGES_V1: original crop texture and period huts, not modern tractors at the villages.
function traditionalWork(b){
 const c=cityOf(b);return b.s===0&&(b.traditional||c&&!expeditionHQ(c))&&['farm','camp','store'].includes(b.k)&&ART.pastTown&&ART.build
}
function traditionalPicture(k){
 return decal('villager-work-'+k,94,82,(g,r,oval,path)=>{
  if(k==='farm'){
   // Existing crop texture at native camera angle, with an irregular earthen border.
   const P=[[-36,4],[-23,-6],[-8,-15],[7,-23],[22,-13],[38,1],[23,12],[9,20],[-5,29],[-21,18]];
   path(P,'#88704b');g.save();g.beginPath();P.forEach(([a,b],i)=>i?g.lineTo(a,b):g.moveTo(a,b));g.closePath();g.clip()
   for(let yy=-26;yy<36;yy+=12)for(let xx=-42;xx<42;xx+=20)g.drawImage(ART.build,126,220,55,32,xx,yy,20,12)
   g.fillStyle='#8c70412a';g.fillRect(-40,-26,82,60)
   for(let j=0;j<4;j++)path([[-29+j*8,7+j*6],[-13+j*8,-4+j*5],[6+j*8,-16+j*5]],'#6d542b88',.9)
   g.restore();path([...P,P[0]],'#886b4088',1.3);pastPiece(0,-22,-4,.52,g);oval(21,13,3,2,'#6d4b2c88')
  }else if(k==='camp'){
   pastPiece(1,-12,-5,.92,g)
   for(let i=0;i<5;i++){let a=4+i*3,v=5+i*2;path([[a,v],[a+22,v+10]],'#553d29',4);path([[a,v-1],[a+22,v+9]],'#bc9561',1.2);oval(a+22,v+10,2.2,1.6,'#c9a77c')}
  }else{pastPiece(3,-7,1,1.45,g);pastPiece(1,18,4,.68,g)}
 });
}
function drawTraditionalWork(b){
 pad(b);x.save();x.globalAlpha=b.done<1?.35+.65*b.done:1
 const picture=traditionalPicture(b.k)
 x.drawImage(picture,b.x-47,b.y-41,94,82);x.restore();
 if(b.done<1)bar(b.x,b.y+22,30,b.done,'#ffd45e');if(b.hp<b.mx*.55)smoke(b.x-8,b.y-14)
}
function drawAncientBridges(){
 // Conceal the baked modern deck, posts and rails. Cache each original-terrain patch and timber replacement.
 const px=ART.land.width/W,py=ART.land.height/H;
 for(let a of [188,528,858]){if(!onscreen(a,798,90))continue;const src=a+(a===858?-58:58);
  const picture=decal('period-bridge-'+a,72,136,(g,r,oval,path)=>{
   g.drawImage(ART.land,(src-36)*px,730*py,72*px,136*py,-36,-68,72,136)
   // Feather only the neighboring terrain patch so the original shoreline blends naturally at the edges.
   g.save();g.globalCompositeOperation='destination-in';
   let fade=g.createLinearGradient(-36,0,36,0);fade.addColorStop(0,'#0000');fade.addColorStop(.13,'#000');fade.addColorStop(.87,'#000');fade.addColorStop(1,'#0000');g.fillStyle=fade;g.fillRect(-36,-68,72,136)
   fade=g.createLinearGradient(0,-68,0,68);fade.addColorStop(0,'#0000');fade.addColorStop(.05,'#000');fade.addColorStop(.95,'#000');fade.addColorStop(1,'#0000');g.fillStyle=fade;g.fillRect(-36,-68,72,136);g.restore()
   g.fillStyle='#3d3228';g.fillRect(-23,-47,46,97);g.fillStyle='#6b5140';g.fillRect(-19,-46,38,94)
   for(let y=-46;y<48;y+=3.5){g.fillStyle=['#836c4b','#917a56','#766146','#a0875d','#947b54'][(D((y+46)/3.5))%5];g.fillRect(-19,y,38,3.2);path([[-18,y+3.2],[18,y+3.2]],'#4c3828',.45)}
   for(let side of [-1,1]){let a=side*21;path([[a,-49],[a,50]],'#4a3725',4);path([[a-1,-49],[a-1,50]],'#b69a6b',1);for(let y=-47;y<52;y+=12){g.fillStyle='#6b4c30';g.fillRect(a-2,y-4,4,8);g.fillStyle='#bea47c';g.fillRect(a-2,y-4,2,2)}}
  });
  x.drawImage(picture,a-36,730,72,136)
 }
}
function drawPastFort(b){
 // Period masonry and courtyard buildings at the old royal fort, not the expedition's modern bunker.
 const picture=decal('old-sindhi-fort',112,128,(g,r,oval,path)=>{
  oval(0,9,38,24,'#63513f55');
  if(ART.walls){for(let a of [-24,0,24])wallCell(g,0,1,a,-18);for(let a of [-32,32])for(let b of [-9,10])wallCell(g,12,1,a,b)}
  pastPiece(5,7,-5,1.15,g);pastPiece(2,-18,8,.8,g)
  if(ART.walls){wallCell(g,0,1,-22,22);wallCell(g,0,1,22,22);wallCell(g,0,5,0,22);for(let a of [-32,32])wallCell(g,1,6,a,22)}
 });
 x.drawImage(picture,b.x-56,b.y-64,112,128);if(b.hp<b.mx*.55)smoke(b.x-12,b.y-14)
}
function drawBuilding(b){""")
    rep(" if(WALLS.includes(b.k))return drawWall(b)\n if(!b.sea)pad(b)"," if(WALLS.includes(b.k))return drawWall(b)\n if(b.old&&ART.pastTown)return drawPastFort(b)\n if(traditionalWork(b))return drawTraditionalWork(b)\n if(!b.sea)pad(b)")
    rep('x.drawImage(ART.land,0,0,W,H)\n','x.drawImage(ART.land,0,0,W,H);drawAncientBridges()\n')
    p.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'22'",s,count=1);sw.write_text(s)
