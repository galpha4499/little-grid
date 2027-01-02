"""Actual revealed actors receive close-up shots; scene transitions yield to play."""
MARK='// BHARAT_SPEAKER_CAMERA_FOCUS_V1'
def apply_speaker_camera_focus(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    rep("cineMove={world:S,from:{x:cx,y:cy,z},dest,at:now,duration};cineFlash=now;",
        "cineMove={world:S,from:{x:cx,y:cy,z},dest,at:now,duration,story:!!p.story,target:p.target};cineFlash=now;")
    rep("function cineFrame(now){",'''// BHARAT_SPEAKER_CAMERA_FOCUS_V1 — cosmetic one-shot framing, never a new game gate.
function storyCameraBusy(){
 if(drag||pts.size||mode||boxMode||powerGod>=0||handGod)return true;
 // Do not steal the view during a fresh manual command or selected combat.
 const elapsed=S.t-view.ord;
 if(sel.length&&Number.isFinite(elapsed)&&elapsed>=0&&elapsed<1.3)return true;
 return sel.some(i=>{const u=byId.get(i);return u&&!u.q&&u.s===0&&u.hp>0&&!carriedPara(u)&&(u.o?.a==='hit'||u.show>2.25||u.hit!=null&&S.t>=u.hit&&S.t-u.hit<1)})
}
function cineFrame(now){''')
    rep("if(d&&!drag&&!pts.size&&!mode&&!boxMode&&powerGod<0&&!handGod){",
        "if(d&&!storyCameraBusy()){")
    rep("if(cineMove){let m=cineMove;if(m.world!==S){cancelCine();return}",
        "if(cineMove){let m=cineMove;if(m.world!==S||m.story&&(storyCameraBusy()||!storyVisible(byId.get(m.target)))){cancelCine();return}")
    a=s.index('function storyFocus(d){');b=s.index('function storyEyebrow(d){',a)
    s=s[:a]+'''function storyFocus(d){
 if(!d||!S.sc||S.test||openingLocked())return null;
 let p=null,offset=0,wide=false;
 const live=k=>S.u.find(u=>u.k===k&&u.hp>0&&u.s===0&&storyVisible(u)),
 major=()=>S.u.find(u=>u.s===0&&u.k==='para'&&u.leader&&storyVisible(u)),
 squad=near=>{const P=S.u.filter(u=>u.s===0&&u.k==='para'&&storyVisible(u));return near?nearest(P,near.x,near.y)?.o:major()||P[0]},
 localSpeaker=(u,place)=>u&&place&&gap(u,place)<165?u:null;
 const who=d.speaker,what=d.text;
 if(S.sc.map===1){
  let i=/East Village|Both villages|second village/i.test(who+' '+what)?1:0;
  if(/Village|priest|farmer|translator|Paras|engineer/i.test(who)||/translator|translat|engineers|farmers|temple|villages/i.test(what)){
   if(!S.sc.found?.[i])return null;const place=arrivalVillages()[i];
   // A named commander or actual Para group in this encounter earns a
   // closer shot. Anonymous elder/priest/translator voices use the village
   // itself; never invent a portrait or imply a distant commander is here.
   p=/Meghnadh/.test(who)?localSpeaker(major(),place):who==='Paras'?localSpeaker(squad(place),place):null;
   if(!p){p=place;wide=true;offset=30}
  }else if(/Meghnadh/.test(who))p=major();
 }else{
  if(/Muhammad ibn al-Qasim|Qasim/.test(who))p=S.u.find(u=>u.k==='qasim'&&u.hp>0&&u.s===1);
  else if(who==='Surya Devi')p=live('surya');
  else if(who==='Parimal Devi')p=live('parimal');
  else if(/Raja Dahir/.test(who))p=king();
  else if(who==='Sindhi villagers'){p=royalHome();wide=true}
  else if(/royal party|Bring the king out|Dahir’s scattered guards/.test(what)){p=king();wide=true;offset=35}
  else if(/king is safe|princesses are across the river/i.test(what)){p=byId.get(S.sc.fort);wide=true}
  else if(/carriage|Surya Devi|Parimal Devi|daughters home/i.test(what)){
   const place=live('surya')||live('parimal');p=/Meghnadh/.test(who)?localSpeaker(major(),place):null;
   if(!p){p=place;wide=true}
  }
  else if(/first stronghold|last invading stronghold|northern camp and eastern outpost/i.test(what)){p=cities(1).find(b=>b.hp>0&&seen[tcell(b.x,b.y)]&&vis[tcell(b.x,b.y)]);wide=true}
  else if(/oil well|local ore and oil supplies|local ore and oil/i.test(what)&&/engineer/i.test(who)){p=mine(0,'well').find(b=>b.hp>0&&seen[tcell(b.x,b.y)])||mine(0,'mine').find(b=>b.hp>0&&seen[tcell(b.x,b.y)])||royalHome();wide=true}
  else if(/Meghnadh/.test(who))p=major();
  else if(who==='Paras')p=squad();
 }
 if(!storyVisible(p))return null;
 // Close-ups retain the actual sprite and terrain, never a new asset or
 // follow camera. Establishing shots leave the full village/court in frame.
 const zz=wide?(phoneOpeningScreen()?clamp(Math.max(vw/260,vh/540),1.4,2.2):clamp(Math.max(vw/580,vh/520),1.4,1.85)):(phoneOpeningScreen()?2.45:2.5);
 return {x:p.x+offset,y:p.y+(wide?24:18)/zz,z:zz,story:true,target:p.i}
}
function storyVisible(p){
 if(!p||p.hp<=0||!inRegion(p.x,p.y)||!p.q&&(carriedPara(p)||p.fly||p.boat||p.rope))return false;
 return !!(S.reveal||seen[tcell(p.x,p.y)]&&(p.s!==1||vis[tcell(p.x,p.y)]&&!(p.k&&U[p.k]&&hidden(p,0))))
}
'''+s[b:]
    return s
