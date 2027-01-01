"""Owner-directed demo polish after independent simulated-browser feedback."""
from pathlib import Path
import re
root=Path('bharat')
html=root/'index.html'
s=html.read_text()
if '/* BHARAT_POLISH_V1 */' not in s:
 def rep(a,b,n=1):
  global s
  count=s.count(a)
  if count!=n: raise SystemExit(f'{count} matches, expected {n}: {a[:120]}')
  s=s.replace(a,b)
 rep("sf:['Special forces','barracks'","sf:['Airborne special forces','barracks'")
 rep("para:['Special forces','barracks'","para:['Expedition special forces','barracks'")
 # The inherited paratrooper unlock should not be cut in the standalone scenario.
 rep("t:['inf','arm','art','nav','tax','pat','workT','oilT','para']","t:['inf','arm','art','nav','tax','pat','workT','oilT']")
 rep("  {t:()=>one()?.k==='city'&&!one().s?'Tap Citizen to train a new worker.'","  {t:()=>one()?.k==='city'&&!one().s?'Tap Worker group or Engineers to train a new worker.'") if "  {t:()=>one()?.k==='city'&&!one().s?'Tap Citizen to train a new worker.'" in s else rep(" {t:()=>one()?.k==='city'&&!one().s?'Tap Citizen to train a new worker.'"," {t:()=>one()?.k==='city'&&!one().s?'Tap Worker group or Engineers to train a new worker.'")
 rep("'More workers bring in more. Tap your city.'","'More workers bring in more. Tap your Expedition Fort.'")
 rep("{t:()=>'A virus will escape from '+nameOf(1)+'’s labs in about '+max(1,Math.round((S.zed.start-S.t)/60))+' minutes, and the dead will rise. Build a '+(LITE?'military base':'barracks')+' and a wall by then. To win, reach the Singularity before '+nameOf(1)+', or take every enemy city.',next:1,last:1}","{t:()=>'Your mission is to defend Sindh. Find and bring Raja Dahir’s daughters to the safety of the Expedition Fort, keep Dahir alive and defeat the invading expedition. Found civilian towns for more supplies as the campaign grows.',next:1,last:1}")
 rep("+st('Plague',S.zed.on?hives().length+(hives().length===1?' hive':' hives'):S.zed.n>=ZED.rounds?'Over':S.zed.n?'Asleep':'Not yet')","+(S.test?st('Optional plague',S.zed.on?hives().length+' hives':'Inactive'):'')")
 rep("+st('Your AI',STAGE(n))+st(nameOf(1)+'’s AI',STAGE(N(1)))+st('Doomsday clock',max(0,S.doom)+' left')","+st('Current objective',goal()?.t||'Complete')+(S.test?st('Expedition AI',STAGE(n)):'')")
 rep("row('all','Place one of everything','›')+row('calm'","row('all','Place one of everything','›')+row('gallery','Unit gallery','›')+row('calm'")
 rep("row('teach','Tutorial','›')","row('teach','Expedition tutorial','›')")
 rep("r('Cities',n=>cities(n.s).length)","r('Civilian towns',n=>cities(n.s).filter(c=>!expeditionHQ(c)).length)")
 rep("+'</table><p>Nuclear launches left before Armageddon: '+S.doom+'</p><button class=\"btn big\" data-a=resume>Back to the war</button>')","+'</table><button class=\"btn big\" data-a=resume>Back to the campaign</button>')")
 # Move key allied showcase units to a clear field on request in the non-saving test map.
 rep("function showAll(){","""/* BHARAT_POLISH_V1 */
function arrangeTestLineup(){
 if(!S.test)return null
 const keys=['para','troops','sspear','sbow','eleph','dahir','surya','parimal'];
 const units=keys.map(k=>S.u.find(u=>u.s===0&&u.k===k)).filter(Boolean)
 if(!units.length)return null
 const xs=[450,500,400,550,350,610,280,680],ys=[1010,960,1060,900,1110,840,1160]
 for(const cy of ys)for(const cx of xs){
  const pos=Array.from({length:units.length},(_,i)=>[cx+(i%4-1.5)*70,cy+(D(i/4)-.5)*76])
  if(!pos.every(([a,b])=>[[-15,0],[15,0],[0,-12],[0,12],[0,0]].every(([dx,dy])=>a+dx>10&&a+dx<W-10&&b+dy>10&&b+dy<H-10&&ground[cell(a+dx,b+dy)]===0&&!bl[cell(a+dx,b+dy)]&&!wl[cell(a+dx,b+dy)])&&S.b.every(q=>dist(q.x,q.y,a,b)>75)))continue
  units.forEach((u,i)=>{const [a,b]=pos[i];u.x=u.px=a;u.y=u.py=b;give(u,null);u.a=.7;u.post=null})
  rehash();return {x:cx,y:cy}
 }
 return null
}
function showAll(){""")
 rep("else if(v==='all'){let q=showAll();dlg.close();paused=false;toast(q?q+' added':'Everything is already here');ui(true)}","else if(v==='all'){let q=showAll(),line=arrangeTestLineup();dlg.close();paused=false;if(line){z=clamp(vw/330,.78,1.8);look(line.x,line.y)}toast(q?q+' added. Use Unit gallery to inspect every type.':'Everything is here. Use Unit gallery.');ui(true)}else if(v==='gallery'){if(S.test)unitGallery()}")
 rep("function menu(){paused=true;","""function unitGallery(){
 if(!S.test)return
 paused=true
 const groups=[['Expedition • modern',Object.keys(U).filter(k=>!ANCIENT.has(k)&&!zed(k)),0],['Kingdom of Sindh',SINDH.concat(['dahir','surya','parimal']),0],['Umayyad expedition',['uspear','ubow','uhorse','ucamel','usiege','qasim'],1]]
 const block=([label,keys,side])=>'<h3>'+label+'</h3><div class="bharatGallery">'+keys.map(k=>'<div class="bharatCard"><canvas width="96" height="96" data-p="'+k+','+side+'"></canvas><strong>'+U[k][0]+'</strong></div>').join('')+'</div>'
 page('Unit gallery','<p>Enlarged portraits for inspecting each unit, independent of the battlefield. Historical figures are stand-ins until the final sheets arrive.</p>'+groups.map(block).join('')+'<button class="btn big go" data-a=menu>Back to testing ground</button>','gallery');paint(dlg)
}
function menu(){paused=true;""")
 rep('</style></head>', '\n.bharatGallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.bharatCard{min-width:0;text-align:center;border:1px solid var(--glassline);border-radius:9px;background:#27281f;padding:4px 3px 8px;color:var(--lit);font-size:11.5px}.bharatCard canvas{display:block;width:100%;max-width:86px;aspect-ratio:1;margin:auto}.bharatCard strong{font-size:11.5px;line-height:1.15;display:block;word-wrap:break-word}\n</style></head>')
 html.write_text(s)
sw=root/'sw.js';s=sw.read_text();s=re.sub(r"(version=prefix\+)'\d+'",r"\g<1>'5'",s,count=1);sw.write_text(s)
