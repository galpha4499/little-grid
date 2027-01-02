"""Choose the actual usable production queue from the existing Train building card."""
def apply_production_shortcut_ready(s):
    a="function roleTrainingQueueReason(c){"
    b="""// BHARAT_PRODUCTION_SHORTCUT_READY_V1 — focus a usable queue before an idle but blocked one.
function campaignProductionShortcut(k){
 const all=built(0,k).filter(b=>b.hp>0),ready=all.filter(b=>!b.as&&!(b.off>0)&&b.q.length<6&&(!LOAD[b.k]||b.pw>0)&&(!cityOf(b)?.as||WAR.includes(b.k))&&!b.q.some(q=>!campaignAllowed(q.ty,q.k)));
 const remaining=b=>b.q.reduce((total,q)=>total+max(0,q.T-q.t),0)/((openTown(cityOf(b))&&district(cityOf(b)).clock?1.2:1)*(LOAD[b.k]?b.pw:1));
 return ready.sort((a,b)=>remaining(a)-remaining(b)||a.i-b.i)[0]||all.sort((a,b)=>a.q.length-b.q.length||a.i-b.i)[0]||null
}
function roleTrainingQueueReason(c){"""
    assert s.count(a)==1
    s=s.replace(a,b)
    a="else if(v==='open'){let L=built(0,k),i=L.findIndex(q=>q.i===sel[0]),c=L.sort((a,b)=>a.q.length-b.q.length)[0];choose([c.i]);if(!onscreen(c.x,c.y,-30))look(c.x,c.y)}"
    b="else if(v==='open'){let c=campaignActive()?campaignProductionShortcut(k):built(0,k).sort((a,b)=>a.q.length-b.q.length)[0];if(!c)return toast('No completed '+(B[k]?.[0]||'production building')+' is ready');choose([c.i]);if(!onscreen(c.x,c.y,-30))look(c.x,c.y)}"
    assert s.count(a)==1
    return s.replace(a,b)
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html')
    p.write_text(apply_production_shortcut_ready(p.read_text()))
