"""Review fix: the six plague sheets (21 MB decoded) load when the plague is first drawn, as the robots' sheets do.
They appear only in the testing ground, yet one that failed to load stopped the whole campaign from opening."""
from pathlib import Path
import re
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_PLAGUE_ON_DEMAND_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("const ART={...Object.fromEntries(DEAD.map(k=>[k,0])),land:0","const ART={land:0")
 rep("function deadFrame(g,kind,face,row,a,b,k){\n g.drawImage(ART[DEAD[kind]],","""// BHARAT_PLAGUE_ON_DEMAND_V1: fetched once, on first use; the service worker still keeps them for offline play.
const deadArt=[]
function deadSheet(i){
 if(deadArt[i]===undefined){deadArt[i]=null;const q=new Image();q.src=DEAD[i]+'.webp';q.decode().then(()=>{deadArt[i]=q}).catch(()=>{})}
 return deadArt[i]
}
function deadFrame(g,kind,face,row,a,b,k){
 const sheet=deadSheet(kind);if(!sheet)return
 g.drawImage(sheet,""")
 p.write_text(s)

