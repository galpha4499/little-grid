"""Render local Sindhi food, timber and metal supply; economy is unchanged."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_LOCAL_SUPPLY_V1' not in s:
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 rep("b.s===0&&(b.k==='mine'&&S.sc&&!S.test||(b.traditional||c&&!expeditionHQ(c))&&['farm','camp','store'].includes(b.k))","b.s===0&&(S.sc&&!S.test&&['mine','farm','camp'].includes(b.k)||(b.traditional||c&&!expeditionHQ(c))&&['farm','camp','store'].includes(b.k))")
 rep("ART.pastTown&&(k==='city'||k==='mine'&&S.sc&&!S.test||['farm','camp','store'].includes(k)&&c&&!expeditionHQ(c))","ART.pastTown&&(k==='city'||S.sc&&!S.test&&['mine','farm','camp'].includes(k)||['farm','camp','store'].includes(k)&&c&&!expeditionHQ(c))")
 rep("k==='mine'&&S?.sc&&!S.test||k.startsWith('period-')","S?.sc&&!S.test&&['mine','farm','camp'].includes(k)||k.startsWith('period-')")
 rep("drawImage(traditionalPicture(k==='mine'?k:k.slice(7)),1,3,34,30)","drawImage(traditionalPicture(k.startsWith('period-')?k.slice(7):k),1,3,34,30)")
 rep("btn('build:'+k,B[k][0],k,{c:cost(0,'b',k)","btn('build:'+k,B[k][0],S.sc&&!S.test&&['mine','farm','camp'].includes(k)?'period-'+k:k,{c:cost(0,'b',k)")
 rep("if(S.sc?.map===1&&!S.sc.secured.every(Boolean))villageLane(p)","if(S.sc&&!S.test)villageLane(p)")
 rep("let l=lane(q),pipe=a.k==='well'\n","let l=lane(q),pipe=a.k==='well'\n  // BHARAT_LOCAL_SUPPLY_V1: ore is visually hauled on earthen tracks; transfer still uses the existing link.\n  if(S.sc&&!S.test&&a.s===0&&a.k==='mine'&&!b.sea){villageLane(l.path);continue}\n")
 rep("if(q.b===b.i&&q.p&&L[q.d]){let v=L[q.d]","if(q.b===b.i&&q.p&&L[q.d]&&!(S.sc&&!S.test&&byId.get(q.a)?.s===0&&byId.get(q.a)?.k==='mine')){let v=L[q.d]")
 # Show the local labor group with two period workers and the original engineer supervisor.
 rep("for(const [ox,oy,n] of workerGroup){\n   const sheet=PEOPLE","""for(const [ox,oy,n] of workerGroup){
   if(n>0&&S.sc&&!S.test&&!u.s&&site&&u.o?.a==='work'&&['mine','farm','camp'].includes(site.k)&&PAST.village1?.i&&PAST.village2?.i){
    let key=(u.i+n)%2?'village1':'village2';pastFrame(x,key,0,'idle',D(idle*2+n)%2,facing,a+ox,b+oy);continue
   }
   const sheet=PEOPLE""")
 rep("Secure oil, metal and production","Get oil flowing and the expedition base working")
 rep("Sindhi farmers and timber workers provide supplies.","Sindhi farmers, timber workers and miners provide supplies.")
 rep("Work the mine and oil well, then bring vehicles and the helicopter into service.","Local crews supply food, timber and metal. Engineers get the oil well operational, then bring vehicles and the helicopter into service.")
 p.write_text(s)
