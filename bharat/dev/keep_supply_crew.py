from pathlib import Path
p=Path('bharat/index.html')
s=p.read_text()
if 'BHARAT_KEEP_SUPPLY_CREW_V1' not in s:
 pairs=[["const crewFor=(s,p,n)=>S.u.filter(u=>u.s===s&&u.k==='citizen'&&workerCan(u,p)&&u.o?.a!=='build'&&u.o?.a!=='pray'&&gap(u,p)<700).sort((a,b)=>gap(a,p)+(a.o?60:0)+(p.k==='mine'&&localMineReady()&&!a.villager?1000:0)-gap(b,p)-(b.o?60:0)-(p.k==='mine'&&localMineReady()&&!b.villager?1000:0)).slice(0,n)","// BHARAT_KEEP_SUPPLY_CREW_V1 — implicit builders prefer not to stop the last active oil or metal group.\nfunction liveSupplyWorker(u){\n if(u.s!==0||u.hp<=0||u.o?.a!=='work'||!u.at)return null;\n const b=byId.get(u.o.id);\n return b&&b.s===0&&b.hp>0&&b.done>=1&&!(b.off>0)&&!cityOf(b)?.as&&ships(b)&&['well','mine'].includes(b.k)?JOB[b.k]:null\n}\nfunction crewFor(s,p,n,protect=false){\n const list=S.u.filter(u=>u.s===s&&u.k==='citizen'&&workerCan(u,p)&&u.o?.a!=='build'&&u.o?.a!=='pray'&&gap(u,p)<700).sort((a,b)=>gap(a,p)+(a.o?60:0)+(p.k==='mine'&&localMineReady()&&!a.villager?1000:0)-gap(b,p)-(b.o?60:0)-(p.k==='mine'&&localMineReady()&&!b.villager?1000:0));\n if(protect&&s===0&&campaignActive()){\n  const active={metal:0,oil:0},priority=[],reserve=[];\n  for(const u of S.u){const r=liveSupplyWorker(u);if(r)active[r]++}\n  for(const u of list){const r=liveSupplyWorker(u);if(r&&active[r]<=1)reserve.push(u);else{priority.push(u);if(r)active[r]--}}\n  return priority.concat(reserve).slice(0,n)\n }\n return list.slice(0,n)\n}"],["return selected.length?selected:crewFor(0,p,size).filter(usable)","return selected.length?selected:crewFor(0,p,size,true).filter(usable)"]]
 for a,b in pairs:
  assert s.count(a)==1, a[:100]
  s=s.replace(a,b,1)
 p.write_text(s)
