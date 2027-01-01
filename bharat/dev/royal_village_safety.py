"""Keep initial guards near camp and protect opening royal-village timing."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_ROYAL_VILLAGE_SAFETY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep('if(royalIntro){royalEncounter();finalStronghold(q)}','if(royalIntro){royalEncounter();regroupCampGuard(S.u.filter(u=>u.s===1&&u.guard),q,f);finalStronghold(q)}')
 rep("let n=[24,32,40][S.diff??1];for(let i=0;i<n;i++){let u=muster(1,['uspear','ubow','uhorse','ucamel'][i%4],x,y+70,i);u.guard=1}territory();rehash()", "let n=[24,32,40][S.diff??1],L=[];for(let i=0;i<n;i++){let u=muster(1,['uspear','ubow','uhorse','ucamel'][i%4],x,y+70,i);u.guard=1;L.push(u)}regroupCampGuard(L,b,byId.get(X.fort));territory();rehash()")
 rep('function finalStronghold(q){','''// BHARAT_ROYAL_VILLAGE_SAFETY_V1
function regroupCampGuard(L,c,f){
 let pool=[],placed=[],other=S.u.filter(u=>!L.includes(u)),route=field(4,...snap(4,c.x,c.y+40));
 for(let y=max(15,c.y-180);y<min(H-15,c.y+125);y+=10)for(let x=max(15,c.x-220);x<min(W-15,c.x+220);x+=10){let p={x,y},idx=cell(x,y),d=gap(c,p);if(ground[idx]!==0||bl[idx]||wl[idx]||d<65||d>245||f&&gap(f,p)<230||route&&route[idx]>=OUT)continue;pool.push(p)}
 pool.sort((a,b)=>gap(c,a)-gap(c,b)+(a.y-c.y)*.7-(b.y-c.y)*.7);
 let priority=u=>u.k==='qasim'?100:u.k==='usiege'?80:room(u);
 for(let u of L.slice().sort((a,b)=>priority(b)-priority(a))){let p=pool.find(p=>!placed.some(v=>gap(v,p)<(room(u)+room(v))/2+2)&&!other.some(v=>gap(v,p)<(room(u)+room(v))/2+2));if(!p)p=pool.find(p=>!placed.some(v=>gap(v,p)<10));if(!p)continue;u.x=u.px=p.x;u.y=u.py=p.y;placed.push(u)}
}
function finalStronghold(q){''')
 rep("(t.k==='city'?t.name:B[t.k][0])+' is under attack'","(t.old?'The royal village':t.k==='city'?t.name:B[t.k][0])+' is under attack'")
 p.write_text(s)
import re
sw=Path('bharat/sw.js');sw.write_text(re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'33'",sw.read_text(),count=1))
