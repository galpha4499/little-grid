"""Automatic one-shot story camera; no simulation, selection, fog or save changes.
Run after opening/phone handoff and other cinematic layers.
"""
from pathlib import Path
MARK='// BHARAT_STORY_AUTOFOCUS_V1'

def apply_cinematic_camera_autofocus(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep('let cineWorld=null,cineOpening=-1,cineMove=null,cineFlash=0;',
        '''// BHARAT_STORY_AUTOFOCUS_V1 — remember the displayed card, not a target to follow.
let cineWorld=null,cineOpening=-1,cineMove=null,cineFlash=0,cineCard=null;
function manualStoryCamera(){
 if(S&&!openingLocked()){if(cineWorld!==S){cineWorld=S;cineOpening=-1}cineCard=S.dialogue?.[0]||null}
 cancelCine()
}''')
    rep("if(cineWorld!==S){cineWorld=S;cineOpening=-1;cancelCine()}",
        "if(cineWorld!==S){cineWorld=S;cineOpening=-1;cineCard=null;cancelCine()}")
    rep("if(started&&openingLocked()&&!dlg.open&&cineOpening!==S.sc.opening){cineOpening=S.sc.opening;cineGo(openingShot(),now)}",
        '''if(started&&openingLocked()&&!dlg.open&&cineOpening!==S.sc.opening){cineOpening=S.sc.opening;cineGo(openingShot(),now)}
 else if(started&&!openingLocked()&&!dlg.open&&S.won==null&&!S.test&&!S.prac){
  const d=S.dialogue?.[0]||null;
  if(d!==cineCard){
   cineCard=d;cancelCine();
   // If the player is already dragging, targeting, building or issuing a
   // command, consume this one shot quietly instead of stealing the camera.
   if(d&&!drag&&!pts.size&&!mode&&!boxMode&&powerGod<0&&!handGod){
    const p=storyFocus(d);if(p&&(Math.hypot((p.x-cx)*z,(p.y-cy)*z)>24||Math.abs(p.z-z)>.08))cineGo(p,now,560)
   }
  }
 }''')
    # Keep opening gate behavior exactly as before: regular story cards never
    # return to the fort. A new card supersedes the previous pending move.
    rep("if(v==='storynext'){if(dismissStory()){openingReturn();paused=false;acc=0;last=performance.now()}save();ui(true);return}",
        "if(v==='storynext'){cancelCine();if(dismissStory()){openingReturn();paused=false;acc=0;last=performance.now()}save();ui(true);return}")
    # Explicit player map/command actions are final for the current card.
    # Do not mark the card on initial start/continue from a modal (first
    # frame will focus the current queued card).
    rep("if(started&&openingLocked()&&!dlg.open)return;",
        "if(started&&openingLocked()&&!dlg.open)return;\n if(started&&!dlg.open)manualStoryCamera();")
    rep("if(openingLocked())return;cancelCine();cv.setPointerCapture",
        "if(openingLocked())return;manualStoryCamera();cv.setPointerCapture")
    rep("if(openingLocked())return;cancelCine();let [a,b]=toWorld(e.clientX,e.clientY)",
        "if(openingLocked())return;manualStoryCamera();let [a,b]=toWorld(e.clientX,e.clientY)")
    rep("if(openingLocked())return;cancelCine();let r=mini.getBoundingClientRect()",
        "if(openingLocked())return;manualStoryCamera();let r=mini.getBoundingClientRect()")
    rep("if(openingLocked()&&!dlg.open)return;cancelCine();if(dlg.open||",
        "if(openingLocked()&&!dlg.open)return;if(!dlg.open)manualStoryCamera();if(dlg.open||")
    # Explicit look calls may be issued independently by UI helpers. Stop any
    # in-flight tween, but do not mark the story here: new Map2 initialization
    # calls look() before its first story card is displayed.
    rep("function look(a,b){cx=a;cy=b+30/z;clampCam()}",
        "function look(a,b){cancelCine();cx=a;cy=b+30/z;clampCam()}")
    a=s.index('function storyFocus(d){');b=s.index('function storyEyebrow(d){',a)
    s=s[:a]+'''function storyFocus(d){
 if(!d||!S.sc||S.test||openingLocked())return null;
 let p=null,offset=0,wide=false;const live=k=>S.u.find(u=>u.k===k&&u.hp>0&&u.s===0),
 leader=()=>S.u.find(u=>u.s===0&&u.k==='para'&&u.leader&&u.hp>0)||live('para');
 const who=d.speaker,what=d.text;
 if(S.sc.map===1){
  // The translator conversation, village victory, thanksgiving and engineers
  // are all scenes of the same known village, rather than scattered portraits.
  let i=/East Village|Both villages|second village/i.test(who+' '+what)?1:0;
  if(/Village|priest|farmer|translator|Paras|engineer/i.test(who)||/translator|translat|engineers|farmers|temple|villages/i.test(what)){
   if(!S.sc.found?.[i])return null;p=arrivalVillages()[i];wide=true;offset=30
  }else if(/Meghnadh/.test(who))p=leader();
 }else{
  if(/Muhammad ibn al-Qasim|Qasim/.test(who))p=S.u.find(u=>u.k==='qasim'&&u.hp>0&&u.s===1);
  else if(who==='Surya Devi')p=live('surya');
  else if(who==='Parimal Devi')p=live('parimal');
  else if(/Raja Dahir/.test(who))p=king();
  else if(who==='Sindhi villagers'){p=royalHome();wide=true}
  else if(/royal party|Bring the king out|Dahir’s scattered guards/.test(what)){p=king();wide=true;offset=35}
  else if(/king is safe|princesses are across the river/i.test(what)){p=byId.get(S.sc.fort);wide=true}
  else if(/carriage|Surya Devi|Parimal Devi|daughters home/i.test(what)){p=live('surya')||live('parimal');wide=true}
  else if(/first stronghold|last invading stronghold|northern camp and eastern outpost/i.test(what)){p=cities(1).find(b=>b.hp>0&&seen[tcell(b.x,b.y)]&&vis[tcell(b.x,b.y)]);wide=true}
  else if(/oil well|local ore and oil supplies|local ore and oil/i.test(what)&&/engineer/i.test(who))p=mine(0,'well').find(b=>b.hp>0&&seen[tcell(b.x,b.y)])||mine(0,'mine').find(b=>b.hp>0&&seen[tcell(b.x,b.y)])||royalHome();
  else if(/Paras|Meghnadh/.test(who))p=leader();
 }
 if(!p||p.hp<=0||!inRegion(p.x,p.y))return null;
 // Do not move the camera to uncharted ground or expose a hidden enemy.
 // Unknown Qasim/royal locations use existing dialogue/vignette only.
 if(!S.reveal&&(!seen[tcell(p.x,p.y)]||p.s===1&&(!vis[tcell(p.x,p.y)]||p.k&&U[p.k]&&hidden(p,0))))return null;
 const zz=phoneOpeningScreen()?clamp(wide?Math.max(vw/260,vh/540):Math.max(1.65,z),1.4,2.2):clamp(z,1.4,2.3);
 return {x:p.x+offset,y:p.y+24/zz,z:zz}
}
'''+s[b:]
    rep("+(storyFocus(d)?'<button data-a=storyfocus>Focus scene</button>':'')+", "+")
    return s

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    assert a.source.resolve()!=a.output.resolve()
    a.output.write_text(apply_cinematic_camera_autofocus(a.source.read_text()))
