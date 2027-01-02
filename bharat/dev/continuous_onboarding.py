"""v44 low-risk, render/UI-only first-battle guidance and siege progress.

Preserve opening camera by device, plot, build/rebuild state, all orders and
simulation. Apply after existing phone/story/landscape and resource UI layers.
"""
from pathlib import Path
MARK = '// BHARAT_CONTINUOUS_ONBOARDING_V1'

def apply_continuous_onboarding(s: str) -> str:
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:140],s.count(a))
        s=s.replace(a,b,1)

    # Existing portrait handoff only: it selects four Paras while keeping
    # view on the River village. Clarify where they actually are.
    rep('function openingBattleParas(){',
        '''// BHARAT_CONTINUOUS_ONBOARDING_V1 — UI-only phase and selection cues.
const firstArrivalBattle=()=>!!(S.sc?.map===1&&!S.test&&!S.prac&&!S.sc.secured?.[0]&&!openingLocked()&&S.won==null);
function offscreenOpeningParas(L){
 return !!(firstPhoneBattle()&&L.length&&L.every(u=>u.k==='para'&&u.s===0&&u.hp>0&&!onscreen(u.x,u.y,0)));
}
function openingParasHint(L){
 if(!firstArrivalBattle()||!L.length||!L.every(u=>u.k==='para'&&u.s===0&&u.hp>0))return null;
 const v=arrivalVillages()[0];if(v&&!onscreen(v.x,v.y,0))return 'Tap the objective above to locate the village, then tap the temple.';
 if(!L.every(u=>!onscreen(u.x,u.y,0)))return null;
 const h=byId.get(S.sc.hq),atFort=h&&L.every(u=>gap(u,h)<150),locate=offscreenOpeningParas(L);
 if(L.some(u=>u.o?.a==='go'||u.o?.a==='hit'))return 'Off-screen · Paras advancing.'+(locate?' Tap Locate to follow.':'');
 return atFort?'At the fort, off-screen. Tap the temple or nearby ground to advance.':locate?'Paras off-screen · tap Locate to find them.':'Paras off-screen · tap the temple or nearby ground to advance.';
}
function locateOpeningParas(){
 const L=units();if(!offscreenOpeningParas(L))return false;
 const g=L.reduce((v,u)=>[v[0]+u.x/L.length,v[1]+u.y/L.length],[0,0]);
 // Center on an actual selected squad, without changing selection or orders.
 const c=nearest(L,...g)?.o;if(!c)return false;look(c.x,c.y);return true
}
function openingBattleParas(){''')
    # Keep existing damage/attrition warning higher priority, but the stuck
    # at-fort clue must not be masked by automatic "Dug in" after a few seconds.
    rep("att?'Losing health in enemy land. Bring a supply truck.':dug?'Dug in. Takes 40% less damage.':",
        "att?'Losing health in enemy land. Bring a supply truck.':openingParasHint(L)?openingParasHint(L):dug?'Dug in. Takes 40% less damage.':")
    rep("m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11],hp,X)",
        """firstArrivalBattle()&&L.every(u=>u.k==='para')?'Tap the temple or nearby ground to advance. Tap a red enemy to attack.':m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11],hp,(offscreenOpeningParas(L)?'<button data-a=locateparas aria-label="Locate selected Paras">Locate</button>':'')+X)""")
    # Landscape/desktop opening camera remains unchanged. The visible
    # objective now explains how to select the army and locate the village.
    rep("firstPhoneBattle()?'Protect the Devi temple · River village':g.t,g.action?.()||'see:'+at.i",
        """firstPhoneBattle()?'Protect the Devi temple · River village':firstArrivalBattle()&&!sel.length?'Protect the Devi temple · Select Army, then locate the village':g.t,g.action?.()||'see:'+at.i""")
    rep("tipButton(mission[0],S.sc?.map!==1&&mission[1]?.startsWith('see:'))",
        "tipButton(mission[0],(S.sc?.map!==1||firstArrivalBattle())&&mission[1]?.startsWith('see:'))")
    # Only the user's camera is moved by the new button.
    rep("if(started&&!dlg.open)manualStoryCamera();",
        "if(started&&!dlg.open)manualStoryCamera();\n if(v==='locateparas'){if(locateOpeningParas())ui(true);return}")
    # The actual scripted siege guard IDs, not all enemy army units.
    # Unknown legacy saves without these IDs retain existing generic copy.
    rep("if(S.sc?.royalIntro&&!S.sc.dahirSafe)return g&&at?[g.t,'see:'+at.i]:null;",
        """if(S.sc?.royalIntro&&!S.sc.dahirSafe){
 if(g&&at&&!S.sc.dahirMet&&Array.isArray(S.sc.royalGuard)){
  const count=S.sc.royalGuard.filter(i=>{const u=byId.get(i);return u&&u.s===1&&u.hp>0}).length;
  return [count?'Besiegers remaining: '+count+'/'+S.sc.royalGuard.length+' · Defeat them':'Besiegers defeated · Approach Dahir with Paras','see:'+at.i]
 }
 return g&&at?[g.t,'see:'+at.i]:null;
}""")
    # Existing compact selection panel can afford one 44px touch target;
    # no extra row or new global HUD control.
    rep('</style></head>', '''/* BHARAT_CONTINUOUS_ONBOARDING_V1 */
#head>button[data-a=locateparas]{flex:none;min-width:44px;min-height:44px;height:44px;white-space:nowrap;padding:0 8px}
</style></head>''')
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_continuous_onboarding(a.source.read_text()))
