"""v51: worker dock actions accurately reflect existing campaign role locks."""
MARK='// BHARAT_WORKER_DOCK_TRUTH_V1'

def apply_worker_dock_truth(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:200],s.count(a))
        s=s.replace(a,b,1)
    rep("const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0),one=()=>sel.length===1?byId.get(sel[0]):null",
        """const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0),one=()=>sel.length===1?byId.get(sel[0]):null
// BHARAT_WORKER_DOCK_TRUTH_V1 — only presentation and matching explicit commands.
const availableWorker=u=>u?.s===0&&u.k==='citizen'&&u.hp>0&&!waitingEngineer(u);
const idleWorkers=()=>S.u.filter(u=>availableWorker(u)&&!u.o);
const engineersHoldNote=()=>S.sc?.secured[0]?'Engineers remain at the fort until the village rebuilding dialogue is complete.':'Secure the first village and finish the rebuilding dialogue to release engineers.';
function workerDockLabel(L){
 if(!campaignActive()||!L.length||!L.every(u=>u.k==='citizen'))return '';
 const label=L.every(u=>u.villager)?'Sindhi villagers':L.every(u=>!u.villager)?'Expedition engineers':'Worker groups';
 return (L.length>1?L.length+' × ':'')+label
}
function workerDockNote(L){
 if(!L.length||!L.every(u=>u.k==='citizen'))return '';
 if(L.every(waitingEngineer))return engineersHoldNote();
 if(!campaignActive())return '';
 if(L.some(waitingEngineer))return 'Engineers await rebuilding. Sindhi workers can gather supplies.';
 if(L.every(u=>u.villager))return localMineReady()?'Farm, gather timber and mine local ore.':'Farm and gather timber.';
 if(L.every(u=>!u.villager))return 'Build, repair and maintain expedition facilities.';
 return 'Sindhi workers gather supplies; engineers maintain the expedition.'
}""")
    rep("let idle=S.u.filter(u=>u.s===0&&u.k==='citizen'&&!u.o).length,arm=", "let idle=idleWorkers().length,arm=")
    rep("h=headline(L.every(u=>u.villager)?'village1':k,L.every(u=>u.villager)?", "h=headline(L.every(u=>u.villager)?'village1':k,workerDockLabel(L)||(L.every(u=>u.villager)?")
    rep("(L.length>1?L.length+' × ':'')+U[k][0],L.every(waitingEngineer)?'Engineers remain at the fort until the village rebuilding dialogue is complete.':att?",
        "(L.length>1?L.length+' × ':'')+U[k][0]),L.every(waitingEngineer)?engineersHoldNote():att?")
    rep(":m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11],hp,",
        ":workerDockNote(L)|| (m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11]),hp,")
    rep("if(L.some(u=>u.k==='citizen'))a+=btn('menu:build','Build','works')",
        "if(L.some(u=>u.k==='citizen')){if(L.some(availableWorker))a+=btn('menu:build','Build','works')}")
    rep("if(L.every(u=>u.k==='citizen'))a=btn('auto','Find work','farm')+a",
        "if(L.every(u=>u.k==='citizen')&&L.some(availableWorker))a=btn('auto','Find work','farm')+a")
    rep("if(mineU.length){if(mineU.every(waitingVIP))", "if(mineU.length){if(mineU.every(waitingEngineer))return toast(engineersHoldNote());if(mineU.every(waitingVIP))")
    rep("else if(v==='idle'){let L=S.u.filter(u=>u.s===0&&u.k==='citizen'&&!u.o);if(!L.length)return toast('Everyone is working');",
        "else if(v==='idle'){let L=idleWorkers();if(!L.length)return toast(S.u.some(waitingEngineer)?engineersHoldNote():'No idle worker groups');")
    rep("else if(v==='menu'&&k){if(k==='build')view.hot=0;",
        "else if(v==='menu'&&k){if(k==='build'&&units().length&&units().every(waitingEngineer))return toast(engineersHoldNote());if(k==='build')view.hot=0;")
    rep("else if(v==='auto'){for(let u of units()){give(u,null);employ(u)}choose([])}",
        """else if(v==='auto'){
  let selected=units(),L=selected.filter(availableWorker);
  if(!L.length)return toast(selected.some(waitingEngineer)?engineersHoldNote():'Select a worker group');
  for(let u of L){give(u,null);employ(u)}
  const assigned=L.filter(u=>u.o?.a==='build'||u.o?.a==='work').length;
  if(assigned)choose([]);else ui(true);
  toast(assigned?assigned+' of '+L.length+' worker groups assigned':'No available work sites for these groups')
 }""")
    return s
