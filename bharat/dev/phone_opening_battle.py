"""Phone-only cinematic handoff to River Village, with Para selection ready.
No simulation, movement, enemy-spawn, fog, save-schema or desktop changes.
Call apply_phone_opening_battle(s) after cinematic_story and opening gate.
"""
from pathlib import Path
MARK = '// BHARAT_PHONE_OPENING_BATTLE_V1'

def apply_phone_opening_battle(s):
    if MARK in s:
        return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('function openingShot(){', '''// BHARAT_PHONE_OPENING_BATTLE_V1 — a one-time camera/selection handoff only.
const phoneOpeningScreen=()=>vw<=600&&vh>=vw*1.1;
function openingBattleShot(v){
 if(!v)return null;
 // Keep the central temple and eastern approach in the unobstructed map
 // between the top narrative and lower selection controls on portrait phones.
 return {x:v.x+65,y:v.y+24,z:Math.min(2.15,Math.max(1.25,vw/250,vh/540))};
}
const firstPhoneBattle=()=>phoneOpeningScreen()&&S.sc?.map===1&&!S.test&&!S.sc.secured?.[0]&&!openingLocked()&&S.won==null;
function openingBattleParas(){return S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0).map(u=>u.i)}
function openingShot(){''')
    rep("if(S.sc.opening===1){const v=arrivalVillages()[0];return {x:(h.x+v.x)*.5,y:(h.y+v.y)*.5+44,z:max(1.08,vw/930)}}",
        "if(S.sc.opening===1){const v=arrivalVillages()[0];if(phoneOpeningScreen())return openingBattleShot(v);return {x:(h.x+v.x)*.5,y:(h.y+v.y)*.5+44,z:max(1.08,vw/930)}}")
    rep("function openingReturn(){cancelCine();const h=byId.get(S.sc?.hq);if(h){z=max(1.6,vw/750);look(h.x,h.y)}cineOpening=0;if(cineMotion())cineFlash=performance.now()}",
        """function openingReturn(){
 cancelCine();
 if(firstPhoneBattle()){
  const p=openingBattleShot(arrivalVillages()[0]);if(p){cx=p.x;cy=p.y;z=p.z;clampCam();choose(openingBattleParas())}
 }else{const h=byId.get(S.sc?.hq);if(h){z=max(1.6,vw/750);look(h.x,h.y)}}
 cineOpening=0;if(cineMotion())cineFlash=performance.now()
}""")
    # A concise mission title and direct command instruction in the selected
    # squad panel; no extra overlays or buttons. Keep desktop unchanged.
    # Support the independent resource-advice stage without changing its
    # supply/upgrade guidance; fallback is used by existing baseline previews.
    supply=":[g.t,g.action?.()||'see:'+at.i]:null;}"
    if supply in s:
        rep(supply,":[firstPhoneBattle()?'Protect the Devi temple · River village':g.t,g.action?.()||'see:'+at.i]:null;}")
    else:
        rep("if(S.sc?.map===1)return g&&at?[g.t,g.action?.()||'see:'+at.i]:null;",
            "if(S.sc?.map===1)return g&&at?[firstPhoneBattle()?'Protect the Devi temple · River village':g.t,g.action?.()||'see:'+at.i]:null;")
    rep("m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11],hp,X)",
        "firstPhoneBattle()&&L.every(u=>u.k==='para')?'Tap open ground beside the temple to advance. Tap a red enemy to attack.':m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11],hp,X)")
    # The mission locator must never replace the already selected Paras with
    # the river village. It locates the same battle area without issuing orders.
    locator="if(!(S.sc&&!S.test&&S.tut==null))choose([o.i]);look(o.x,o.y)"
    if locator not in s:locator="if(!(S.sc&&S.sc.map!==1&&!S.test&&S.tut==null))choose([o.i]);look(o.x,o.y)"
    rep(locator, """if(firstPhoneBattle()&&o===arrivalVillages()[0]){const p=openingBattleShot(o);if(p){cx=p.x;cy=p.y;z=p.z;clampCam()}}
    else{"""+locator+"}")
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_phone_opening_battle(a.source.read_text()))
