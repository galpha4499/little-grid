"""Original cosmetic detailing for the old royal fort. Existing scale and walls retained."""
from pathlib import Path

def apply_royal_landmark_polish(s):
    if 'BHARAT_ROYAL_LANDMARK_POLISH_V2' in s:
        return s
    i=s.index('function drawPastFort(b){')
    j=s.index('\nfunction drawBuilding(b){',i)
    return s[:i]+'''// BHARAT_ROYAL_LANDMARK_POLISH_V2 — one cached fortified royal village.
function drawPastFort(b){
 const picture=decal('old-sindhi-fort-village',112,128,(g,r,oval,path)=>{
  // Weathered ochre courtyard, compact stone-paved forecourt and a worn entrance track.
  oval(-3,9,38,24,'#66543b56');oval(0,10,34,23,'#b4a07d6c');
  path([[-29,-13],[29,-13],[29,21],[18,30],[-18,30],[-29,21]],'#ac92716e');
  for(let row=0;row<7;row++)for(let col=0;col<9;col++){
   let a=-26+col*6+(row%2)*2.4,v=-11+row*4.8;
   let c=['#baa48080','#a89272a0','#c3ae8a80','#95826788'][Math.floor(r()*4)];
   path([[a,v],[a+5.5,v],[a+5.5,v+4.4],[a,v+4.4]],c);
   path([[a,v+.2],[a+5.3,v+.2]],'#d8c39a77',.35);
  }
  // Approach is entirely inside the original gate footprint, not a new path.
  path([[-8,11],[8,11],[10,34],[-10,34]],'#b89e7288');
  path([[0,14],[0,35]],'#d4bc8d66',1.2);
  for(let n=0;n<26;n++){let a=(r()-.5)*55,v=15+r()*15;oval(a,v,.45+r()*.75,.23+r()*.42,['#70674b75','#cbbb9190','#88765077'][n%3])}
  // A low defensive enclosure, not an empty keep. Preserve the original wall feet.
  const lowWall=(c,row,a,b,h=.65)=>{g.save();g.translate(a,b);g.scale(1,h);wallCell(g,c,row,0,0);g.restore()};
  if(ART.walls){for(let a of [-24,0,24])lowWall(0,1,a,-18);for(let a of [-32,32])for(let v of [-9,10])lowWall(12,1,a,v)}
  // Several existing period homes in natural native proportions around a modest shrine.
  const homes=[[0,-23,-13,.87],[1,22,-15,.91],[2,1,-6,.80],[3,-21,10,.82],[0,22,10,.85]];
  homes.sort((p,q)=>p[2]-q[2]);
  for(const [kind,a,b,k] of homes){
   if(kind===2&&typeof templePiece==='function')templePiece(a,b,k,g);else pastPiece(kind,a,b,k,g)
  }
  // Open gate: the worn centre track is visible between the low stone wings.
  if(ART.walls){lowWall(0,1,-22,22);lowWall(0,1,22,22);for(let a of [-32,32])lowWall(1,6,a,22,.72)}
  for(let a of [-9,9]){
   path([[a-1.5,21],[a+1.5,21],[a+1.5,13],[a-1.5,13]],'#63503d');
   path([[a-.8,13],[a-.8,21]],'#a8875b',1);
  }
  // A small royal blue pennant on a gatepost, within the original footprint.
  path([[9,14],[9,-1]],'#4e4334',1.15);path([[9.4,14],[9.4,-1]],'#c1ab78',.4);
  path([[9,-1],[15,1],[21,0],[18,4],[21,7],[15,6],[9,5]],'#476d8f');
  path([[9,-1],[15,1],[21,0]],'#c6aa75',.65);
  path([[9,5],[15,6],[21,7]],'#9e854f',.6);
  oval(9,-1,.8,.8,'#bba16d');
 });
 x.drawImage(picture,b.x-56,b.y-64,112,128);if(b.hp<b.mx*.55)smoke(b.x-12,b.y-14)
}'''+s[j:]

if __name__=='__main__':
    p=Path('bharat/index.html')
    p.write_text(apply_royal_landmark_polish(p.read_text()))
