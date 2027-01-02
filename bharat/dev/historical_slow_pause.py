"""Keep existing historical foot sprites walking at a true slow pace and frozen on pause."""
from pathlib import Path
def apply_historical_slow_pause(s):
    if 'BHARAT_HISTORICAL_SLOW_PAUSE_V1' in s:return s
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    r("const eased=new WeakMap()\nfunction ease_(u,a,b){","""// BHARAT_HISTORICAL_SLOW_PAUSE_V1
const eased=new WeakMap()
const historicalHumanFoot=u=>!!(u&&(u.k==='sspear'||u.k==='uspear'||u.k==='sbow'||u.k==='ubow'||u.k==='surya'||u.k==='parimal'));
const historicalGroundPerson=u=>historicalHumanFoot(u)||u.k==='citizen'&&u.villager;
function ease_(u,a,b){""")
    # The stored render anchor and heading should not continue moving after a
    # deliberate pause; new/teleported units still initialize at actual site.
    r("eased.set(u,q);return q}\n let dt=min(.1,(now-q.t)/1000)","eased.set(u,q);return q}\n if(typeof paused!=='undefined'&&paused&&historicalGroundPerson(u)){q.t=now;q.moved=0;return q}\n let dt=min(.1,(now-q.t)/1000)")
    r("p.reset=d>40||d>100*dt+5;\n p.moving=!p.reset&&d>.018;","""p.reset=d>40||d>100*dt+5;
 // At high refresh or very slow escorted pace, .018 per-render would
 // discard all real travel. Keep the stationary settling floor, but accrue
 // every actual small movement while the engine marks walking.
 p.slowFoot=(u.k==='sspear'||u.k==='uspear'||u.k==='sbow'||u.k==='ubow'||u.k==='surya'||u.k==='parimal');
 p.moving=!p.reset&&(p.slowFoot?d>1e-6&&!!(u.mv||d/dt>.15):d>.018);""")
    r("m.moving=d>.018&&d<=40&&d<=100*p.dt+5;","m.moving=(p.slowFoot?p.moving&&d>1e-6:d>.018)&&d<=40&&d<=100*p.dt+5;")
    # Existing f=.1 interpolation is unchanged outside a pause boundary.
    # Use last visible clock for only the walking human family, to avoid the
    # one-frame backwards animation reset caused by toggling paused.
    r("const k=u.k,q=PAST[k],yaw=eased.get(u)?.yaw??vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15,now=S.t+(paused?0:f*.1),since=u.show>0?3-u.show+(paused?0:.1*f):9",
      """const k=u.k,q=PAST[k],yaw=eased.get(u)?.yaw??vehicleAngle(u,f),bearing=Math.round(yaw*16/TAU)&15;
 let now=S.t+(paused?0:f*.1);
 const historicalHuman=HIST_FOOT_MOTION_KEYS.has(k)||VIPS.includes(k);
 if(historicalHuman){
  const previous=(HIST_FOOT_MOTION_KEYS.has(k)?historicalFootMotion:historicalMotion).get(u)?.time;
  if(previous!=null&&Math.abs(now-previous)<=.12&&(paused||now<previous))now=previous
 }
 const since=u.show>0?3-u.show+(historicalHuman?now-S.t:paused?0:.1*f):9""")
    # Traditional workers use distance-driven pastStep. Preserve their existing
    # pose clock and bearing at pause/repeated redraw of the same world.
    r("const now=S.t+((paraArt||engineerArt)&&paused?0:.1*f),seed=(u.i*.618034)%1","const traditionalArt=!!(citizen&&u.villager&&PAST.village1?.i&&PAST.village2?.i);let now=S.t+((paraArt||engineerArt)&&paused?0:.1*f);const seed=(u.i*.618034)%1")
    r("let pose=poses.get(u)\n if(!pose||now-pose.time>.4||now<pose.time){","let pose=poses.get(u)\n if(traditionalArt&&pose&&Math.abs(now-pose.time)<=.12&&(paused||now<pose.time))now=pose.time;\n if(!pose||now-pose.time>.4||now<pose.time){")
    return s
if __name__=='__main__':
 p=Path('index.html');p.write_text(apply_historical_slow_pause(p.read_text()))
