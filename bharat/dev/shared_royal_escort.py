"""Keep both royal passengers following one saved living escort, without altering rescue stakes."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_SHARED_ROYAL_ESCORT_V1' not in s:
 a="function story(){\n burn()"
 b="""// BHARAT_SHARED_ROYAL_ESCORT_V1
function followRoyalPair(X,ladies){
 const L=ladies.filter(u=>u.s===0&&u.hp>0);
 if(!L.length)return;
 const eligible=u=>u?.s===0&&u.k==='para'&&u.hp>0&&!u.fly&&!u.boat&&!u.rope;
 const midpoint=L.reduce((q,u)=>({x:q.x+u.x/L.length,y:q.y+u.y/L.length}),{x:0,y:0});
 let p=byId.get(X.escortPara);
 if(!eligible(p)){
  const P=S.u.filter(u=>eligible(u)&&(X.met||L.some(v=>gap(v,u)<ROYAL_CONTACT)));
  p=nearest(P,midpoint.x,midpoint.y)?.o;
  if(p)X.escortPara=p.i;else delete X.escortPara
 }
 if(!p){if(X.met)for(let u of L)if(u.o?.escort)give(u,null);return}
 if(!X.met){
  X.met=1;say(0,LINES.found,midpoint.x,midpoint.y,'lab');
  if(X.royalIntro)narrative('Major Meghnadh','Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.')
 }
 // Keep the pair in one formation when the escort advances. Do not touch manual orders once safe.
 if(L.some(u=>gap(p,u)>26)||L.some(u=>gap(u,midpoint)>16)){
  for(let u of L)give(u,{a:'go',x:p.x+(u.k==='surya'?-9:9),y:p.y+8,atk:false,escort:1})
 }else for(let u of L)if(u.o?.escort)give(u,null)
}
function story(){
 burn()"""
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 a="""  for(let u of ladies){let p=nearest(S.u.filter(v=>v.s===0&&v.k==='para'&&v.hp>0),u.x,u.y);if(p&&(X.met||p.d<ROYAL_CONTACT)){if(!X.met){X.met=1;say(0,LINES.found,u.x,u.y,'lab');if(X.royalIntro)narrative('Major Meghnadh','Surya Devi. Parimal Devi. Stay with the Paras in your royal carriage. We will lead you south to your father at the Expedition Fort.')}if(p.d>26)give(u,{a:'go',x:p.o.x+(u.k==='surya'?-9:9),y:p.o.y+8,atk:false})}}"""
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,"  followRoyalPair(X,ladies)",1)
 p.write_text(s)
