"""Recommend working, already-paid spare resource capacity before additional purchases."""
def apply_supply_existing_capacity(s):
    a=""" let finished=list.filter(b=>b.done>=1),live=finished.filter(b=>ships(b)&&S.u.some(u=>u.s===0&&u.hp>0&&u.o?.a==='work'&&u.o.id===b.i&&u.at));"""
    b=""" // BHARAT_SUPPLY_EXISTING_CAPACITY_V1 — distinguish real live, incoming, idle and paused sites.
 const assignedCrew=b=>S.u.filter(u=>u.s===0&&u.hp>0&&u.o?.a==='work'&&u.o.id===b.i);
 const paused=b=>b.off>0?'site offline':cityOf(b)?.as?'town assimilating':'';
 let finished=list.filter(b=>b.done>=1),ready=finished.filter(b=>ships(b)&&!paused(b)),live=ready.filter(b=>assignedCrew(b).some(u=>u.at));
 const label=k==='well'?'an engineer':'a worker';"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="""  let open=live.find(b=>workers(b)<slots(b));
  if(open)return ['Low '+r+' · send another worker group here','see:'+open.i];
  let store=built(0,'store')[0];"""
    b="""  let empty=ready.find(b=>!assignedCrew(b).length);
  if(empty)return ['Low '+r+' · staff your spare '+B[k][0]+' · select '+label+' group','see:'+empty.i];
  let open=live.find(b=>assignedCrew(b).length<slots(b));
  if(open)return ['Low '+r+' · send another worker group here','see:'+open.i];
  let incoming=ready.find(b=>!live.includes(b)&&assignedCrew(b).length);
  if(incoming)return ['Low '+r+' · spare '+B[k][0]+' crew on the way','see:'+incoming.i];
  let store=built(0,'store')[0];"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a=""" let staff=finished.find(b=>ships(b)&&workers(b)>0);
 if(staff)return [B[k][0]+' · crew on the way','see:'+staff.i];
 let linked=finished.find(b=>ships(b));
 if(linked){
  let label=k==='well'?'an engineer':'a worker';
  return [B[k][0]+' · select '+label+' group, then tap here','see:'+linked.i]
 }
 if(finished.length){
  let store=built(0,'store')[0];
  return store?[B[k][0]+' · tap Connect and select a storehouse','see:'+finished[0].i]:supplyBuild('store',n)
 }"""
    b=""" let staff=ready.find(b=>assignedCrew(b).length>0);
 if(staff)return [B[k][0]+' · crew on the way','see:'+staff.i];
 let linked=ready[0];
 if(linked)return [B[k][0]+' · select '+label+' group, then tap here','see:'+linked.i];
 let unlinked=finished.find(b=>!ships(b)&&!paused(b));
 if(unlinked){
  let store=built(0,'store')[0];
  return store?[B[k][0]+' · tap Connect and select a storehouse','see:'+unlinked.i]:supplyBuild('store',n)
 }
 if(finished.length)return [B[k][0]+' · '+(paused(finished[0])||'waiting for supply'),'see:'+finished[0].i];"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="""!mine(0,SUPPLY_SOURCE[k]).some(b=>b.done>=1&&ships(b)&&workers(b)>0)"""
    b="""!mine(0,SUPPLY_SOURCE[k]).some(b=>b.hp>0&&b.done>=1&&ships(b)&&workers(b)>0&&!(b.off>0)&&!cityOf(b)?.as)"""
    assert s.count(a)==1
    return s.replace(a,b)
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html')
    p.write_text(apply_supply_existing_capacity(p.read_text()))
