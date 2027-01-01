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
function drawTraditionalWork(b){
 pad(b);x.save();x.translate(b.x,b.y);x.globalAlpha=b.done<1?.35+.65*b.done:1
 if(b.k==='farm'){
  // Clip the existing golden crop texture to the field's projected footprint.
  x.save();x.beginPath();x.moveTo(-36,4);x.lineTo(7,-23);x.lineTo(38,1);x.lineTo(-5,29);x.closePath();x.clip();x.fillStyle='#8b673d';x.fillRect(-40,-26,82,60)
  // Sample the clean crop rows from the user-owned Singularity farm cell.
  for(let yy=-26;yy<36;yy+=12)for(let xx=-42;xx<42;xx+=20)x.drawImage(ART.build,126,220,55,32,xx,yy,20,12)
  x.restore();pastPiece(0,-22,-4,.52);disc(21,13,3,2,'#6d4b2c',.65)
 }else if(b.k==='camp'){
  pastPiece(1,-12,-5,.92)
  for(let i=0;i<5;i++){let a=4+i*3,v=5+i*2;stroke([[a,v],[a+22,v+10]],'#553d29',4);stroke([[a,v-1],[a+22,v+9]],'#bc9561',1.2);disc(a+22,v+10,2.2,1.6,'#c9a77c')}
 }else{pastPiece(3,-7,1,1.45);pastPiece(1,18,4,.68)}
 x.restore();if(b.done<1)bar(b.x,b.y+22,30,b.done,'#ffd45e');if(b.hp<b.mx*.55)smoke(b.x-8,b.y-14)
}
function drawAncientBridges(){
 // Preserve the engine's existing bridge locations/passability; weathered timber decks replace the painted highway.
 for(let a of [188,528,858]){x.save();x.translate(a,0);x.fillStyle='#6b5140';x.fillRect(-16,752,32,94);x.fillStyle='#867052';
  for(let y=752;y<846;y+=4){x.fillStyle=['#897353','#927a56','#766146','#a0875d'][D(y/4)%4];x.fillRect(-16,y,32,3.6);stroke([[-15,y+3.5],[15,y+3.5]],'#3b3025',.55)}
  stroke([[-16,752],[-16,846]],'#403324',2);stroke([[16,752],[16,846]],'#c1a477',1.5);x.restore()
 }
}
function drawBuilding(b){""")
    rep(" if(WALLS.includes(b.k))return drawWall(b)\n if(!b.sea)pad(b)"," if(WALLS.includes(b.k))return drawWall(b)\n if(traditionalWork(b))return drawTraditionalWork(b)\n if(!b.sea)pad(b)")
    rep('x.drawImage(ART.land,0,0,W,H)\n','x.drawImage(ART.land,0,0,W,H);drawAncientBridges()\n')
    p.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'22'",s,count=1);sw.write_text(s)
