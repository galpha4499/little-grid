"""Contextual scout transport controls and truthful independent selection/render."""
MARK='// BHARAT_SCOUT_TRANSPORT_UI_V1'
def apply_scout_transport_ui(s):
    if MARK in s:return s
    def rep(a,b):
        nonlocal s
        assert s.count(a)==1,(a[:120],s.count(a))
        s=s.replace(a,b,1)
    # World and minimap render only the carrier, never duplicated transported sprites.
    rep(" for(let u of S.u){if(carriage&&(u===carriage.a||u===carriage.b))continue;",
        " for(let u of S.u){if(carriedPara(u)||carriage&&(u===carriage.a||u===carriage.b))continue;")
    rep(" for(let u of S.u)if(sel.includes(u.i)&&u.o&&(u.o.a==='go'||u.o.a==='hit'))",
        " for(let u of S.u)if(!carriedPara(u)&&sel.includes(u.i)&&u.o&&(u.o.a==='go'||u.o.a==='hit'))")
    rep(" for(let p of S.p)if(p.s===0||S.reveal||vis[tcell(p.x,p.y)]){let a=p.px",
        " for(let [,k,u] of list)if(k===1&&u.s===0&&u.k==='scout')drawScoutRideMark(u,f);\n for(let p of S.p)if(p.s===0||S.reveal||vis[tcell(p.x,p.y)]){let a=p.px")
    rep("function drawMini(){",'''// BHARAT_SCOUT_TRANSPORT_UI_V1 — small in-world indicator, purely decorative.
function drawScoutRideMark(u,f,g=x){
 if(!campaignActive()||u.s!==0||u.k!=='scout'||!scoutPassenger(u))return;
 const a=u.px+(u.x-u.px)*f,b=u.py+(u.y-u.py)*f,scale=clamp(1/z,.6,1.5);
 g.save();g.translate(a,b-10);g.scale(scale,scale);g.translate(8,-3);
 g.fillStyle='#28271ee8';g.strokeStyle='#c6a56d';g.lineWidth=1;
 g.beginPath();g.arc(0,0,6,0,TAU);g.fill();g.stroke();
 g.fillStyle='#f0dfb5';g.font='700 8px system-ui';g.textAlign='center';g.textBaseline='middle';g.fillText('1',0,.25);g.restore()
}
function drawMini(){''')
    rep(" for(let u of S.u)if(u.s===0||vis[tcell(u.x,u.y)]&&!hidden(u,0)){g.fillStyle=",
        " for(let u of S.u)if(!carriedPara(u)&&(u.s===0||vis[tcell(u.x,u.y)]&&!hidden(u,0))){g.fillStyle=")
    # All selection entry points share the same eligibility guard.
    rep("const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0),one=()=>sel.length===1?byId.get(sel[0]):null",
        "const units=()=>sel.map(i=>byId.get(i)).filter(o=>o&&!o.q&&o.s===0&&!carriedPara(o)),one=()=>{const o=sel.length===1?byId.get(sel[0]):null;return o&&!carriedPara(o)?o:null}")
    rep("function choose(ids,keep){fold(false);sel=ids;",
        "function choose(ids,keep){fold(false);sel=ids.filter(i=>{const o=byId.get(i);return !o||!carriedPara(o)});")
    rep("const selectableArmy=u=>u?.s===0&&u.hp>0&&!u.q&&!civ(u.k)&&!royalUnit(u);",
        "const selectableArmy=u=>u?.s===0&&u.hp>0&&!u.q&&!civ(u.k)&&!royalUnit(u)&&!carriedPara(u);")
    rep("d=r;for(let u of S.u){if(u.s&&(!vis[tcell(u.x,u.y)]&&!S.reveal||hidden(u,0)))continue;",
        "d=r;for(let u of S.u){if(carriedPara(u)||u.s&&(!vis[tcell(u.x,u.y)]&&!S.reveal||hidden(u,0)))continue;")
    rep("S.u.filter(u=>u.s===0&&u.k===k&&onscreen(u.x,u.y,0)).map(u=>u.i)",
        "S.u.filter(u=>u.s===0&&u.k===k&&!carriedPara(u)&&onscreen(u.x,u.y,0)).map(u=>u.i)")
    rep("L=S.u.filter(u=>u.s===0&&!royalUnit(u)&&u.x>a-4",
        "L=S.u.filter(u=>u.s===0&&!royalUnit(u)&&!carriedPara(u)&&u.x>a-4")
    rep("function openingBattleParas(){return S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0).map(u=>u.i)}",
        "function openingBattleParas(){return S.u.filter(u=>u.s===0&&u.k==='para'&&u.hp>0&&!carriedPara(u)).map(u=>u.i)}")
    rep("p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope?p:null",
        "p&&p.s===0&&p.k==='para'&&p.hp>0&&!p.fly&&!p.boat&&!p.rope&&!carriedPara(p)?p:null")
    rep("const H=L.filter(u=>u.k==='heli'&&u.hp>0),explicit=L.filter(u=>u.k==='para'&&u.hp>0);",
        "const H=L.filter(u=>u.k==='heli'&&u.hp>0),explicit=L.filter(u=>u.k==='para'&&u.hp>0&&!carriedPara(u));")
    rep("u.k==='para'&&u.hp>0&&H.some(h=>gap(h,u)<=ROPE_NEAR)",
        "u.k==='para'&&u.hp>0&&!carriedPara(u)&&H.some(h=>gap(h,u)<=ROPE_NEAR)")
    rep("u?.s===0&&u.k==='para'&&u.hp>0),plan=ropePlan(groups)",
        "u?.s===0&&u.k==='para'&&u.hp>0&&!carriedPara(u)),plan=ropePlan(groups)")
    rep("sel=sel.filter(i=>{let o=byId.get(i);return o&&(o.s===0||o.q||vis[tcell(o.x,o.y)])})",
        "sel=sel.filter(i=>{let o=byId.get(i);return o&&!carriedPara(o)&&(o.s===0||o.q||vis[tcell(o.x,o.y)])})")
    rep("arm=S.u.filter(u=>u.s===0&&!civ(u.k)&&u.k!=='scout'&&!royalUnit(u)).length",
        "arm=S.u.filter(u=>u.s===0&&!civ(u.k)&&u.k!=='scout'&&!royalUnit(u)&&!carriedPara(u)).length")
    rep("S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'&&!royalUnit(u)),all=",
        "S.u.filter(u=>u.s===0&&!civ(u.k)&&!naval(u.k)&&u.k!=='scout'&&!royalUnit(u)&&!carriedPara(u)),all=")
    rep("if(!L.length)return toast('No army yet. Build a '+(LITE?'military base':'barracks'));choose(L.map(u=>u.i));",
        "if(!L.length)return toast(S.u.some(carriedPara)?'Paras are aboard scouts · select a scout to disembark':'No army yet. Build a '+(LITE?'military base':'barracks'));choose(L.map(u=>u.i));")
    # Keep transported passengers unselectable by ground-targeted divine effects.
    rep("if(v.hp<=0||!visibleGod(v.x,v.y)||Math.hypot(a-v.x,b-v.y)>80)continue",
        "if(v.hp<=0||carriedPara(v)||!visibleGod(v.x,v.y)||Math.hypot(a-v.x,b-v.y)>80)continue")
    rep("let u=S.u.filter(v=>!v.s&&!v.fly&&!v.boat&&!naval(v.k)&&!flies(v.k)",
        "let u=S.u.filter(v=>!v.s&&!v.fly&&!v.boat&&!carriedPara(v)&&!naval(v.k)&&!flies(v.k)")
    # Commands depend on actual selected pair, not a target chosen by stale markup.
    rep("function ui(force){",'''function scoutTransportDock(L){
 if(!campaignActive()||L.length!==1)return null;
 const disembark=scoutDisembarkIntent(L);
 if(disembark?.para&&disembark.scout)return {kind:'leave',intent:disembark,action:'disembark-scout:'+disembark.scout.i+':'+disembark.para.i,label:'Disembark',pic:'para',note:disembark.ready?'1 Para group aboard · disembark onto open ground':disembark.reason};
 const board=scoutBoardIntent(L);
 if(!board?.para||!board.scout)return null;
 const driver=L[0].k==='scout';
 return {kind:'board',intent:board,action:'board-scout:'+board.para.i+':'+board.scout.i,label:driver?'Board nearby Paras':'Board scout',pic:driver?'para':'scout',note:board.ready?(driver?'Nearby Para group · one transport place available':'Nearby scout · one transport place available'):board.reason}
}
function scoutTransportHint(L){
 return L.length===1&&L[0].k==='scout'&&scoutTransportOpen()&&!scoutPassenger(L[0])?'Scout terrain · bring a Para group nearby to board.':''
}
function scoutTransportAction(v,a,b){
 if(!campaignActive()||!started||openingLocked()||dlg.open||S.won!=null||mode||boxMode||menuPage||powerGod>=0)return toast('Select a scout or nearby Para group first');
 const L=units(),d=scoutTransportDock(L);
 if(!d||d.action!==v+':'+a+':'+b){
  const i=v==='board-scout'?scoutBoardIntent(L):scoutDisembarkIntent(L);
  return toast(i?.reason||'Transport selection changed · select the unit again')
 }
 if(!d.intent.ready)return toast(d.intent.reason||'Transport unavailable');
 const {para,scout}=d.intent;
 const problem=d.kind==='board'?boardScout(para,scout):disembarkScout(scout,para);
 if(problem)return toast(problem);
 choose([d.kind==='board'?scout.i:para.i]);save();
 toast(d.kind==='board'?'Para group aboard · scout selected':'Para group disembarked · Paras selected');
}
function ui(force){''')
    rep("ropeUI=ropeDockIntent(L),m=mix(L)",
        "ropeUI=ropeDockIntent(L),transportUI=scoutTransportDock(L),m=mix(L)")
    rep("L.every(u=>u.fly?.rope)?'Rope deployment · selected groups ready to command after landing':L.every(waitingEngineer)",
        "transportUI?.kind==='leave'?transportUI.note:L.every(u=>u.fly?.rope)?'Rope deployment · selected groups ready to command after landing':L.every(waitingEngineer)")
    rep("workerDockNote(L)|| (m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11]),hp,",
        "workerDockNote(L)||transportUI?.note||scoutTransportHint(L)||(m.length>1?'Tap the ground to advance, an enemy to attack':U[k][11]),hp,")
    rep("else if(!L.every(u=>u.fly?.rope)){if(ropeUI)a+=btn('rope-deploy'",
        "else if(!L.every(u=>u.fly?.rope)){if(transportUI)a+=btn(transportUI.action,transportUI.label,transportUI.pic,{off:!transportUI.intent.ready,n:transportUI.kind==='leave'?1:null});if(ropeUI)a+=btn('rope-deploy'")
    rep(" if(v==='btab'){buildTab=+k||0;ui(true);return}",
        " if(v==='board-scout'||v==='disembark-scout')return scoutTransportAction(v,+k,+q);\n if(v==='btab'){buildTab=+k||0;ui(true);return}")
    return s
