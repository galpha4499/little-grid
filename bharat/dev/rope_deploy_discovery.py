"""Discoverable campaign rope deployment, truthful live readiness and safe placement."""
from pathlib import Path

def apply_rope_deploy_discovery(s):
    if 'BHARAT_ROPE_DEPLOY_DISCOVERY_V1' in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:100],s.count(a))
        s=s.replace(a,b,1)
    rep("function ui(force){","""// BHARAT_ROPE_DEPLOY_DISCOVERY_V1 — UI derives readiness from the existing fictional game rules.
function ropeDockIntent(L){
 if(!campaignActive())return null;
 const H=L.filter(u=>u.k==='heli'&&u.hp>0),explicit=L.filter(u=>u.k==='para'&&u.hp>0);
 if(!H.length&&!explicit.length)return null;
 const available=ropeHelis(),P=explicit.length?explicit:S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0&&H.some(h=>gap(h,u)<=ROPE_NEAR));
 const plan=ropePlan(P),selectedCraftOK=explicit.length||H.includes(plan?.h);
 if(plan&&selectedCraftOK)return {P:plan.P,h:plan.h,reason:''};
 let reason='Move Paras near a helicopter';
 if(S.sc?.map===1&&(!S.sc.secured[0]||arrivalWorksPending()))reason='Helicopter deployment unlocks after village rebuilding';
 else if(!available.length)reason=S.u.some(u=>u.s===0&&u.k==='heli'&&u.hp>0)?'Helicopter busy · wait for landing':'No available helicopter yet';
 else if(!explicit.length&&!H.some(h=>available.includes(h)))reason='Selected helicopter busy · wait for landing';
 else if(plan&&!selectedCraftOK)reason='Another helicopter is nearer · select the Paras to deploy';
 else if(P.length&&P.every(u=>u.fly))reason='Paras are already in the air';
 else{
  const waiting=P.filter(u=>!u.fly&&!u.boat&&u.dropT>S.t&&available.some(h=>(explicit.length||H.includes(h))&&gap(h,u)<=ROPE_NEAR));
  if(waiting.length)reason='Rope deploy recharges in '+Math.ceil(min(...waiting.map(u=>u.dropT-S.t)))+'s';
  else if(!explicit.length)reason='Bring Paras near this helicopter'
 }
 return {P:[],h:null,reason}
}
function ropeModeState(m){
 const groups=m.ids.map(i=>byId.get(i)).filter(u=>u?.s===0&&u.k==='para'&&u.hp>0),plan=ropePlan(groups),
 ready=!!plan&&plan.h.i===m.craft&&plan.P.length===m.ids.length;
 return {groups:ready?plan.P:[],ready,reason:!ready?'Deployment changed · cancel and select Paras again':!m.x?'Tap open ground you have seen':!dropGround(m.x,m.y)?'Choose open ground you have seen':plan.P.length+' Para group'+(plan.P.length===1?'':'s')+' will deploy here'}
}
function ui(force){""")
    rep("let [wx,wy]=toWorld(sx,sy);if(!inRegion(wx,wy))return","let [wx,wy]=toWorld(sx,sy);if(!inRegion(wx,wy)){if(mode?.m==='drop'&&mode.craft){mode.x=null;mode.y=null;ui(true);toast('Choose open ground you have seen')}return}")
    rep("if(mode?.m==='drop'){if(!dropGround(wx,wy))return toast('Choose open ground you have seen');mode.x=wx;mode.y=wy;return ui(true)}","""if(mode?.m==='drop'){
  if(!dropGround(wx,wy)){if(mode.craft){mode.x=null;mode.y=null;ui(true)}return toast('Choose open ground you have seen')}
  mode.x=wx;mode.y=wy;return ui(true)
 }""")
    rep("let o=hitTest(wx,wy),mineU=units(),b=one()","""let o=hitTest(wx,wy),mineU=units(),b=one()
 if(!mode&&mineU.length&&mineU.every(u=>u.fly?.rope)){if(o&&o.s===0&&!right)return choose([o.i]);return toast('Paras are deploying · wait until they land')}""")
    rep("""else if(mode?.m==='drop')h=headline(mode.rope?'heli':'sf',mode.rope?'Helicopter deployment':'Airdrop',mode.x?mode.ids.length+' special forces will drop here':'Tap any ground you have seen',null,'<button data-a=nope>Back</button>')""","""else if(mode?.m==='drop')h=headline(mode.rope?'heli':'sf',mode.craft?'Rope deployment':mode.rope?'Helicopter deployment':'Airdrop',mode.craft?ropeModeState(mode).reason:mode.x?mode.ids.length+' special forces will drop here':'Tap any ground you have seen',null,'<button data-a=nope>Back</button>')""")
    rep("""let ex=L.filter(groundExplorer),ft=L.filter(groundFortifier),m=mix(L),""","""let ex=L.filter(groundExplorer),ft=L.filter(groundFortifier),ropeUI=ropeDockIntent(L),m=mix(L),""")
    rep("L.every(waitingEngineer)?engineersHoldNote():att?","L.every(u=>u.fly?.rope)?'Rope deployment · selected groups ready to command after landing':L.every(waitingEngineer)?engineersHoldNote():att?")
    rep("""else{a+=btn('stop','Hold here','fort');""","""else if(!L.every(u=>u.fly?.rope)){if(ropeUI)a+=btn('rope-deploy','Rope deploy','heli',{n:ropeUI.P.length||null,off:!ropeUI.P.length});a+=btn('stop','Hold here','fort');""")
    rep("if(L.some(u=>u.k==='sf'||u.k==='para'&&ropeNear(u))){let rd=dropUnits(L).length","if(L.some(u=>u.k==='sf')||!ropeUI&&L.some(u=>u.k==='para'&&ropeNear(u))){let rd=dropUnits(L).length")
    rep("""else if(mode?.m==='drop'){c='<button data-a=nope>Cancel</button><button class=go data-a=yes'+(mode.x?'':' disabled')+'>'+(mode.rope?'Deploy here':'Drop here')+'</button>'}""","""else if(mode?.m==='drop'){const ready=mode.craft?ropeModeState(mode).ready&&mode.x&&dropGround(mode.x,mode.y):mode.x;c='<button data-a=nope>Cancel</button><button class=go data-a=yes'+(ready?'':' disabled')+'>'+(mode.rope?'Deploy here':'Drop here')+'</button>'}""")
    rep("""else if(mode.m==='drop'){let n=airdrop(mode.ids.map(i=>byId.get(i)).filter(Boolean),mode.x,mode.y);mode=null;if(n)choose([]);else toast('No special forces are ready');ui(true)}""","""else if(mode.m==='drop'){
   if(mode.craft){const r=ropeModeState(mode);if(!r.ready||!dropGround(mode.x,mode.y))return toast(r.reason);
    const n=airdrop(r.groups,mode.x,mode.y),deployed=r.groups.filter(u=>u.fly?.rope===mode.craft).map(u=>u.i);
    if(!n||!deployed.length)return toast('No Paras could deploy');
    choose(deployed);toast(n+' Para group'+(n===1?'':'s')+' deploying · selected for landing');
   }else{let n=airdrop(mode.ids.map(i=>byId.get(i)).filter(Boolean),mode.x,mode.y);mode=null;if(n)choose([]);else toast('No special forces are ready');ui(true)}
  }""")
    rep("""else if(v==='drop'){let L=dropUnits(units());""","""else if(v==='rope-deploy'){
  const r=ropeDockIntent(units());if(!r?.P.length)return toast(r?.reason||'Select Paras or a helicopter');
  mode={m:'drop',rope:true,craft:r.h.i,ids:r.P.map(u=>u.i),x:null,y:null};fold(false);ui(true);
 }
 else if(v==='drop'){let L=dropUnits(units());""")
    return s

if __name__=='__main__':
    p=Path('bharat/index.html');p.write_text(apply_rope_deploy_discovery(p.read_text()))
