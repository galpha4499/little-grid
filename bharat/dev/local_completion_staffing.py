"""Prefer the nearest eligible assigned builder for limited resource jobs on completion."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_LOCAL_COMPLETION_STAFFING_V1' not in s:
 a=" if(b.k==='farm'||b.k==='well'||b.k==='rig'||b.k==='camp'||b.k==='mine'||b.k==='coal'){for(let u of S.u)if(u.o?.a==='build'&&u.o.id===b.i&&workers(b)<slots(b))give(u,{a:'work',id:b.i})}"
 b=""" // BHARAT_LOCAL_COMPLETION_STAFFING_V1: the nearby completing crew should staff the resource first, not a distant earlier ID.
 if(b.k==='farm'||b.k==='well'||b.k==='rig'||b.k==='camp'||b.k==='mine'||b.k==='coal'){
  let crew=campaignActive()&&b.s===0?S.u.filter(u=>u.s===b.s&&u.hp>0&&u.o?.a==='build'&&u.o.id===b.i&&workerCan(u,b)).sort((a,c)=>gap(a,b)-gap(c,b)||a.i-c.i):S.u;
  for(let u of crew)if(u.o?.a==='build'&&u.o.id===b.i&&workers(b)<slots(b))give(u,{a:'work',id:b.i})
 }"""
 assert s.count(a)==1,(a,s.count(a));p.write_text(s.replace(a,b,1))
