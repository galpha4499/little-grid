"""Fresh Map 2 inherits local ore and oil supply; no resource or army gifts, no save migration."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_MAP2_SUPPLY_CONTINUITY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep('if(royalIntro){royalEncounter();regroupCampGuard','if(royalIntro){establishedMap2Supply();royalEncounter();regroupCampGuard')
 rep('function royalEncounter(){','''// BHARAT_MAP2_SUPPLY_CONTINUITY_V1
function establishedMap2Supply(){
 let h=royalHome(),X=S.sc;if(!h)return;
 for(let k of ['well','mine']){
  if(mine(0,k).length)continue;
  let pos=suggest(0,k,h.x,h.y,500),u=S.u.find(u=>u.s===0&&u.k==='citizen'&&u.hp>0&&!u.o&&!u.villager);if(!pos||!u)continue;
  let b=erect(0,k,...pos,1);if(k==='mine')b.traditional=1;
  let [x,y]=workSpot(b,0,u);[x,y]=snap(0,x,y);u.x=u.px=x;u.y=u.py=y;give(u,{a:'work',id:b.i});u.at=1;u.dig=1
 }
 X.supplyEstablished=!!(mine(0,'well').length&&mine(0,'mine').length)
}
function royalEncounter(){''')
 rep("narrative('Expedition engineer','Use Build: Oil well on a dark oil patch; Mine beside rock. Send engineers to the well and workers to the mine; connect both to a storehouse.')", "narrative('Expedition engineer',X.supplyEstablished?'Our local ore and oil supplies are operational. The village supply lines are established. Keep the crews working and the lines open.':'The village supply lines are ready. Check our local ore and oil supplies before the next battle.')")
 p.write_text(s)
