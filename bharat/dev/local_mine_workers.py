"""BHARAT_LOCAL_MINE_WORKERS_V1: isolated campaign continuity layer."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_LOCAL_MINE_WORKERS_V1' not in s:
    pairs=[["const workerCan=(u,b)=>!waitingEngineer(u)&&(!u.villager||['farm','camp'].includes(typeof b==='string'?b:b?.k))","// BHARAT_LOCAL_MINE_WORKERS_V1\nconst localMineReady=()=>campaignActive()&&(S.sc.map!==1||S.sc.secured[0]&&!arrivalWorksPending())\nconst workerCan=(u,b)=>{let k=typeof b==='string'?b:b?.k;return !waitingEngineer(u)&&(!u.villager||['farm','camp'].includes(k)||k==='mine'&&localMineReady())}"],[".sort((a,b)=>gap(a,p)+(a.o?60:0)-gap(b,p)-(b.o?60:0)).slice(0,n)",".sort((a,b)=>gap(a,p)+(a.o?60:0)+(p.k==='mine'&&localMineReady()&&!a.villager?1000:0)-gap(b,p)-(b.o?60:0)-(p.k==='mine'&&localMineReady()&&!b.villager?1000:0)).slice(0,n)"]]
    for a,b in pairs:
        assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
    p.write_text(s)
