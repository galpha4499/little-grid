"""Clarify existing paid production queue blockers without changing order rules."""
def apply_production_pause_reason(s):
    a=""" const q=b.q[0],c=cityOf(b),name=campaignQueueName(b,q),
 waiting=b.off>0||LOAD[b.k]&&!(b.pw>0)||c?.as&&!WAR.includes(b.k)||!campaignAllowed(q.ty,q.k);
 return 'Queue '+b.q.length+'/6'+(b.q.length>=6?' full':'')+' · '+name+' '+queuePercent(q)+'%'+(waiting?' · paused':'')"""
    b=""" // BHARAT_PRODUCTION_PAUSE_REASON_V1 — expose the actual structure() queue timers.
 const q=b.q[0],c=cityOf(b),name=campaignQueueName(b,q),
 waiting=b.done<1?'building unfinished':b.off>0?'offline':c?.as&&!WAR.includes(b.k)?'town assimilating':!campaignAllowed(q.ty,q.k)?'unavailable order':LOAD[b.k]&&!(b.pw>0)?(b.gr?'no electricity · check power':'off grid · add a pylon'):'',
 slow=LOAD[b.k]&&b.pw>0&&b.pw<1?' · '+Math.round(b.pw*100)+'% power':'';
 return 'Queue '+b.q.length+'/6'+(b.q.length>=6?' full':'')+' · '+name+' '+queuePercent(q)+'%'+(waiting?' · paused: '+waiting:slow)"""
    assert s.count(a)==1
    return s.replace(a,b)
if __name__=='__main__':
    from pathlib import Path
    p=Path('bharat/index.html')
    p.write_text(apply_production_pause_reason(p.read_text()))
