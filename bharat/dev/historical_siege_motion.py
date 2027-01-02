"""Use existing render-only historical motion on the remaining siege sprite."""
from pathlib import Path
MARK='BHARAT_HISTORICAL_SIEGE_MOTION_V1'
def apply_historical_siege_motion(s):
    if MARK in s:return s
    old="const HIST_STRIDE={uhorse:14,qasim:14,ucamel:20,eleph:18,dahir:18,surya:8,parimal:8,wagon:24,"
    assert s.count(old)==1
    s=s.replace(old,old+"usiege:26,",1)
    old="function drawPast(u,a,b,f){"
    assert s.count(old)==1
    src=r"""// BHARAT_HISTORICAL_SIEGE_MOTION_V1 — reuse the actual rendered-distance
// motion cache for the existing two crew-pose walk cells. No geometry,
// engine, weapon, simulation, atlas or collision changes.
const historicalSiegeMotion=new WeakMap();
function drawHistoricalSiege(u,a,b,yaw,now,since){
 const q=PAST.usiege,p=historicalPose(historicalSiegeMotion,u,a,b,yaw,now);
 const m=historicalMember(p,0,a,b,'usiege',yaw,(u.i*.618034)%1);
 let act=m.moving?'walk':'idle',i=m.moving?D(m.phase*q.r.walk[1])%q.r.walk[1]:0,bearing=m.bearing;
 // Same existing four attack frames at original timing and bearing.
 if(q.r.attack&&since>=0&&since<.8){act='attack';i=D(since/.8*q.r.attack[1]);bearing=Math.round(yaw*16/TAU)&15}
 pastFrame(x,'usiege',u.s,act,i,bearing,a,b)
}
"""
    s=s.replace(old,src+old,1)
    old=" if(HISTORICAL_MOTION_KEYS.has(k))return drawHistoricalMotion(u,a,b,yaw,now,since);"
    assert s.count(old)==1
    s=s.replace(old," if(k==='usiege')return drawHistoricalSiege(u,a,b,yaw,now,since);\n"+old,1)
    return s
if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_historical_siege_motion(p.read_text()))
