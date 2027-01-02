"""BHARAT_REGULAR_WAVE_CAP_V1: isolated campaign continuity layer."""
from pathlib import Path
p=Path('bharat/index.html');s=p.read_text()
if 'BHARAT_REGULAR_WAVE_CAP_V1' not in s:
    pairs=[["if(S.t>=X.next){\n  X.next=S.t+V.gap[d]","if(S.t>=X.next){\n  // BHARAT_REGULAR_WAVE_CAP_V1\n  room_=V.cap-S.u.filter(u=>u.s===1&&u.hp>0).length;\n  X.next=S.t+V.gap[d]"],["let w=X.wave,n=min(room_,V.most[d],Math.round(V.size[d]+V.grow[d]*w)),L=[]","let w=X.wave,siegeRoom=min(5,D((w+1)/2),max(0,room_-3)),regularRoom=max(0,room_-siegeRoom),n=min(regularRoom,V.most[d],Math.round(V.size[d]+V.grow[d]*w)),L=[]"],["for(let [k,f] of SCEN.mix)for(let j=Math.round(n*f);j-->0;i++)L.push(muster(1,k,c.x,c.y+95,i));for(let j=min(5,D((w+1)/2));j-->0;i++)L.push(muster(1,'usiege',c.x,c.y+95,i))","for(let [k,f] of SCEN.mix)for(let j=Math.round(n*f);j-->0&&L.length<regularRoom;i++)L.push(muster(1,k,c.x,c.y+95,i));for(let j=siegeRoom;j-->0&&L.length<room_;i++)L.push(muster(1,'usiege',c.x,c.y+95,i))"],["if(S.sec%SCEN.regrow===0&&room_>0&&mineU.filter(u=>u.guard).length<SCEN.guardMost)","if(S.sec%SCEN.regrow===0&&S.u.filter(u=>u.s===1&&u.hp>0).length<V.cap&&mineU.filter(u=>u.guard).length<SCEN.guardMost)"]]
    for a,b in pairs:
        assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
    p.write_text(s)
