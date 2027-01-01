"""Standalone scenario separation: expedition HQ and period civilian towns."""
from pathlib import Path
import re
root=Path('bharat')
html=root/'index.html'
s=html.read_text()
if '/* BHARAT_SETTLEMENTS_V1 */' not in s:
 def rep(a,b,n=1):
  global s
  count=s.count(a)
  if count!=n: raise SystemExit(f'{count} matches, expected {n}: {a[:130]}')
  s=s.replace(a,b)
 # Keep the engine's capital node/save identity for territory and industry, while making the
 # expedition's capital a separate non-residential fortified headquarters.
 rep("const SINDH=['sspear','sbow','eleph']","/* BHARAT_SETTLEMENTS_V1 */\nconst expeditionHQ=b=>b?.k==='city'&&b.cap0===1,HQVEH=['scout','truck']; B.city[0]='Civilian town';\nconst SINDH=['sspear','sbow','eleph']")
 rep("c.cap0=s+1;territory();if(s)continue","c.cap0=s+1;if(expeditionHQ(c))c.name='Expedition Fort';territory();if(s)continue")
 rep("function growCity(c,free){\n c.h??=[];","function growCity(c,free){\n if(expeditionHQ(c)){c.h=[];return}\n c.h??=[];")
 rep("if(c.k==='city'&&c.s<1&&c.done>=1){growCity(c)","if(c.k==='city'&&c.s<1&&c.done>=1&&!expeditionHQ(c)){growCity(c)")
 rep("delete q.seen;S=q;byId.clear()","delete q.seen;S=q;for(const c of S.b)if(expeditionHQ(c)){c.h=[];if(c.name==='New Dawn')c.name='Expedition Fort'}byId.clear()")
 # Actual generated period imagery is loaded as its own compact, transparent atlas.
 rep("carts:0,rigcopter:0,space:0}","carts:0,rigcopter:0,space:0,pastTown:0}")
 rep("'works2','carts','rigcopter','space'].includes(k)","'works2','carts','rigcopter','space','pastTown'].includes(k)")
 rep("function drawHome({a,b,j,kind,floors}){x.drawImage(ART.town","function drawHome({a,b,j,kind,floors}){if(ART.pastTown)return pastPiece({shops:3,park:4,clock:5}[kind]??min(2,floors-1),a,b);x.drawImage(ART.town")
 rep("function drawCity(b){\n if(b.s===1)return drawCamp(b)","""function pastPiece(i,a,b,k=1,g=x){g.drawImage(ART.pastTown,i*132,0,132,180,a-22*k,b-38*k,44*k,60*k)}
function drawExpeditionFort(b){
 // Existing modern fortress art, reused at its existing native footprint.
 x.save();disc(b.x,b.y+4,52,29,'#655c4080');house('fort',b.s,b.x,b.y,b.done,x);x.restore()
 if(b.hp<b.mx*.55)smoke(b.x-14,b.y-17)
}
function drawPastCity(b){
 const f=.95+.08*level(b),done=b.done<1;
 x.save();disc(b.x,b.y+7,65*f,42*f,'#9a805465');x.globalAlpha=done?.35+.6*b.done:1;
 const pieces=[[0,-43,-13,1.22],[2,6,-19,1.55],[1,45,-4,1.24],[3,-26,20,1.35],[4,26,22,1.06]];
 if(level(b)>0)pieces.push([5,42,-34,1.25]);
 pieces.sort((a,b)=>a[2]-b[2]);
 for(const [i,dx,dy,k] of pieces)pastPiece(i,b.x+dx*f,b.y+dy*f,k*f);
 x.restore();if(b.off>0)arcs(b.x,b.y-14,44);if(!done&&b.hp<b.mx*.5)smoke(b.x-20,b.y-10)
}
function drawCity(b){
 if(expeditionHQ(b))return drawExpeditionFort(b)
 if(b.s===1)return drawCamp(b)
 if(ART.pastTown)return drawPastCity(b)""")
 # Player-facing HQ uses fort icon and logistics vehicle orders. Other military production remains as-is.
 rep("const face=b=>b.sea&&b.k==='data'","const face=b=>expeditionHQ(b)?'fort':b.sea&&b.k==='data'")
 rep("  h=headline(b.k==='pad'?'pad':face(b),b.k==='city'?b.name:nameB(b),sub","  if(expeditionHQ(b))sub='Expedition headquarters · '+Math.ceil(b.hp)+' health · engineers and light vehicles';\n  h=headline(b.k==='pad'?'pad':face(b),b.k==='city'?b.name:nameB(b),sub")
 rep("if(b.k==='city')a+=order_('u','citizen',b,'Worker group','citizen')+btn('menu:build','Build','works')","if(b.k==='city')a+=order_('u','citizen',b,expeditionHQ(b)?'Engineers':'Worker group','citizen')+btn('menu:build','Build','works');if(expeditionHQ(b))for(const k of HQVEH)a+=order_('u',k,b,U[k][0],k)")
 rep("if(b.k==='city')a=btn('district','Districts','city',{n:'+'+district(b).beds})+a","if(b.k==='city'&&!expeditionHQ(b))a=btn('district','Districts','city',{n:'+'+district(b).beds})+a")
 rep("+['barracks','plant','factory','dock','airbase','fort','store','silo'].filter(k=>built(0,k).length", "+(cities(0).some(expeditionHQ)?btn('open:hq','Expedition Fort','fort'):'')+['barracks','plant','factory','dock','airbase','fort','store','silo'].filter(k=>built(0,k).length")
 rep("else if(v==='open'){let L=built(0,k),","else if(v==='open'&&k==='hq'){let c=cities(0).find(expeditionHQ);if(c){choose([c.i]);look(c.x,c.y)}}\n else if(v==='open'){let L=built(0,k),")
 html.write_text(s)
sw=root/'sw.js'
s=sw.read_text()
s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'4'",s,count=1)
if "'./pastTown.webp'" not in s:s=s.replace("'./works.webp'","'./pastTown.webp','./works.webp'",1)
sw.write_text(s)
