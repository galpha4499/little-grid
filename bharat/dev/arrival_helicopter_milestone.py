"""Preserve live-oil helicopter unlock and global active+queued cap at the Map 1 reward.

No changes to standard reward, costs, recruitment duration, other vehicles,
Map 2, saved legacy queues, or the committed invasion timer.
"""
from pathlib import Path

def apply_arrival_helicopter_milestone(s):
    if 'BHARAT_ARRIVAL_HELICOPTER_MILESTONE_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep("function arrivalHost(){","""// BHARAT_ARRIVAL_HELICOPTER_MILESTONE_V1
// Older in-progress Map 1 worlds at wave two have already passed the milestone.
const arrivalHelicopterUnlocked=()=>!campaignActive()||S.sc?.map!==1||!!(S.sc.resourceTime||S.sc.wave>=2||S.sc.complete)
function arrivalHost(){""")
    rep("muster(0,'atgm',v.x+5,v.y+75,2);muster(0,'heli',v.x+25,v.y+70,3);say(0,'The engineers have restored another scout car and the helicopter; a missile team has joined them.',v.x,v.y,'lab');narrative('Expedition engineer','The oil well is operational. The helicopter can fly, another scout car is ready, and the missile team has joined us.')",
        """muster(0,'atgm',v.x+5,v.y+75,2);
  // A previously saved queue may already fill the cap. Keep it as paid, but
  // do not create another helicopter or substitute an unrequested gift.
  const heliGranted=helicopterCount(0)<HELICOPTER_CAP;if(heliGranted)muster(0,'heli',v.x+25,v.y+70,3);
  say(0,heliGranted?'The engineers have restored another scout car and the helicopter; a missile team has joined them.':'The engineers have restored another scout car; a missile team has joined them. Helicopter capacity is already assigned.',v.x,v.y,'lab');
  narrative('Expedition engineer',heliGranted?'The oil well is operational. The helicopter can fly, another scout car is ready, and the missile team has joined us.':'The oil well is operational. Another scout car is ready, and the missile team has joined us. Our helicopter slots are already assigned.')""")
    rep("return 'Secure the first village to unlock production';let [a,m]=U[k][10]",
        "return 'Secure the first village to unlock production';if(!s&&k==='heli'&&!arrivalHelicopterUnlocked())return 'Get oil and metal flowing first';let [a,m]=U[k][10]")
    rep("airbase:'Builds helicopters.',fort:","airbase:arrivalHelicopterUnlocked()?'Builds helicopters.':'Helicopter training starts when oil and metal are flowing.',fort:")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_arrival_helicopter_milestone(p.read_text()))
