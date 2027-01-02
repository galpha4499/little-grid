// Actual campaign/full-page controller: one existing plant for vehicles and
// new helicopters, old paid airbase queues preserve completion/refund/identity.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),root=process.argv[2]||'.';
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]])for(const map of [1,2]){
  const p=page(root,{w,h,touch:w<960}),E=p.E;
  await p.settle();
  E("act('"+(map===1?'begin':'begin2')+"');act('historycontinue');while(openingLocked())dismissStory();S.dialogue=[];started=true;paused=false;N(0).auto=0;");
  assert.equal(E("campaignUnitProducer(0,'heli')"),'plant');
  assert.equal(E("U.heli[1]"),'airbase','Legacy producer definition retained');
  assert(E("cut('b','airbase')&&!cut('b','plant')"));
  assert.equal(E("LOAD.plant"),E("LOAD.airbase"));
  assert(E("!ORDERB.filter(offered).includes('airbase')"));
  // Actual action cannot begin another airbase. No order/stock/state mutation.
  const beforeBuild=E('pack()');E("act('build:airbase')");
  assert.equal(E('pack()'),beforeBuild);
  assert(p.q('#toast').textContent.includes('Not available'));
  if(map===1){
   // Stage post-defence only for this controller matrix; separate existing
   // arrival_helicopter_milestone.test.cjs completes the actual initial battle,
   // legal build, live oil/metal, normal reward and exact 35-second gate.
   E("S.sc.secured[0]=1;S.sc.worksStarted=1;S.sc.worksPending=0;const qHQ64=royalHome(),fixturePlant64=erect(0,'plant',qHQ64.x+100,qHQ64.y+80,1);fixturePlant64.pw=1");
   const locked=E("built(0,'plant')[0].i");E('choose(['+locked+'])');
   assert(p.q('#head').innerHTML.includes('oil and metal are flowing'));
   assert(p.q('#acts').innerHTML.includes('class="act off" data-a="q:u:heli"'));
   const lockedPack=E('pack()');E("act('q:u:heli')");assert.equal(E('pack()'),lockedPack);
   assert(p.q('#toast').textContent.includes('Get oil and metal flowing first'));
   // Existing completed-milestone save shape, not another gift.
   E('S.sc.resourceTime=1;S.sc.wave=2;');
  }else {
   assert.equal(E("built(0,'plant').length"),1,'Fresh Map2 uses one plant instead of initial airbase');
   assert.equal(E("built(0,'airbase').length"),0);
   assert.equal(E("built(0,'plant')[0].pw"),1,'Original initial electricity load unchanged');
   assert(E('arrivalHelicopterUnlocked()&&N(0).rate.oil>0&&N(0).rate.metal>0'));
  }
  E("Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);");
  const pid=E("built(0,'plant')[0].i");
  E("choose([]);act('menu:train')");
  assert(p.q('#acts').innerHTML.includes('data-a="open:plant"'));
  assert(!p.q('#acts').innerHTML.includes('data-a="open:airbase"'));
  E("act('open:plant')");assert.equal(E('sel[0]'),pid);
  assert(p.q('#acts').innerHTML.includes('data-a="q:u:heli"'));
  assert(p.q('#acts').innerHTML.includes('data-a="q:u:scout"'));
  const actualCost=JSON.parse(E("JSON.stringify(cost(0,'u','heli'))")),stock=JSON.parse(E("JSON.stringify(N(0).res)"));
  E("act('q:u:heli')");assert.equal(E('byId.get('+pid+').q[0].k'),'heli');
  assert.equal(E('byId.get('+pid+').q[0].T'),16);
  for(const k in actualCost)assert.equal(E("N(0).res['"+k+"']"),stock[k]-actualCost[k]);
  // Construct a representative legacy already-paid airbase queue in a saved
  // world exactly as older editions stored it. Old queues can finish, never
  // accept another helicopter, and still count against every plant's cap.
  E("const legacyHQ64=royalHome(),old64=erect(0,'airbase',legacyHQ64.x+190,legacyHQ64.y+155,1);old64.pw=1;const oldCost64={metal:62,oil:57};pay(N(0),oldCost64);old64.q.push({ty:'u',k:'heli',c:oldCost64,t:5,T:16});");
  const aid=E('old64.i'),legacyPaid=E('JSON.stringify(old64.q)');
  const oldTotal=E('helicopterCount(0)');
  assert(oldTotal<=3);
  E('save()');const r=page(root,{w,h,touch:w<960,store:new Map(p.st.store)});await r.settle();r.E("act('resume')");
  assert.equal(r.E("JSON.stringify(byId.get("+aid+").q)"),legacyPaid,'Paid old queue retained verbatim');
  assert.equal(r.E('helicopterCount(0)'),oldTotal);
  r.E("choose([]);act('menu:train')");
  assert(r.q('#acts').innerHTML.includes('data-a="open:airbase"'));
  assert(r.q('#acts').innerHTML.includes('Legacy airbase'));
  r.E("act('open:airbase')");assert.equal(r.E('sel[0]'),aid);
  assert(r.q('#acts').innerHTML.includes('aria-label="Cancel Attack helicopter"'));
  assert(!r.q('#acts').innerHTML.includes('data-a="q:u:heli"'),'Old site offers no new train action');
  const rejected= r.E('pack()');r.E("act('q:u:heli')");assert.equal(r.E('pack()'),rejected);
  assert(!r.E("order(byId.get("+aid+"),'u','heli')"));
  assert(!r.E("order(royalHome(),'u','heli')"),'Fort cannot bypass chosen producer');
  // Exact old-progress completion uses established powered queue logic.
  r.E("byId.get("+aid+").pw=1;structure(byId.get("+aid+"),11)");
  assert.equal(r.E("byId.get("+aid+").q.length"),0);
  assert.equal(r.E('helicopterCount(0)'),oldTotal,'Queue becomes one actual unit, not a duplicate');
  r.E("choose([]);act('menu:train')");assert(!r.q('#acts').innerHTML.includes('data-a="open:airbase"'));
  // Old airbase still exists/inspectable and now explains the new producer.
  r.E('choose(['+aid+'])');
  assert(r.q('#head').innerHTML.includes('new helicopters from Auto plant'));
  // New orders share the same cap regardless of original old paid queue source.
  r.E("while(helicopterCount(0)<3){if(!order(byId.get("+pid+"),'u','heli'))throw Error('new plant order rejected')}");
  assert.equal(r.E('helicopterCount(0)'),3);
  assert(!r.E("order(byId.get("+pid+"),'u','heli')")&&!r.E("order(byId.get("+aid+"),'u','heli')"));
  // Complete a real new plant queue. Same global count and ordinary Army
  // selection, including the newly produced vehicle but excluding royals.
  const activeBefore=r.E("S.u.filter(u=>u.s===0&&u.k==='heli'&&u.hp>0).length");
  r.E("byId.get("+pid+").pw=1;structure(byId.get("+pid+"),16)");
  assert.equal(r.E("S.u.filter(u=>u.s===0&&u.k==='heli'&&u.hp>0).length"),activeBefore+1);
  assert.equal(r.E('helicopterCount(0)'),3);
  r.E("choose([]);act('army')");
  assert(r.E("S.u.filter(u=>u.s===0&&u.k==='heli'&&u.hp>0).every(u=>sel.includes(u.i))"));
  assert(r.E("S.u.filter(u=>u.s===0&&royalUnit(u)).every(u=>!sel.includes(u.i))"));

  // Restore the original paid old queue again and cancel via actual UI.
  r.E("unpack("+JSON.stringify(p.st.store.get('akhandBharat711.world.v1'))+");choose(["+aid+"])");
  const preCancel=JSON.parse(r.E("JSON.stringify(N(0).res)")),cancel=r.q('#acts').innerHTML.match(/data-a="(cancel:0:[^"]+)"/)[1];
  r.E("act("+JSON.stringify(cancel)+")");assert.equal(r.E("byId.get("+aid+").q.length"),0);
  assert.equal(r.E('N(0).res.metal'),preCancel.metal+62);
  assert.equal(r.E('N(0).res.oil'),preCancel.oil+57);
  assert.equal(r.E('N(0).res.food'),preCancel.food,'Old paid refund must not invent a new food debit/refund');
  assert.equal(r.E('helicopterCount(0)'),oldTotal-1);
  assert(r.E("order(byId.get("+pid+"),'u','heli')"),'Cancelled old slot is available at new producer');
  r.E("help()");assert(r.q('#dlg').innerHTML.includes('Train more helicopters at an Auto plant; three total'));
  for(const flag of ['test','prac']){
   r.E('S.'+flag+'=1');assert.equal(r.E("campaignUnitProducer(0,'heli')"),'airbase');
   assert(!r.E("cut('b','airbase')"));assert(r.E("order(byId.get("+aid+"),'u','heli')"),'Non-campaign airbase training remains available');
   r.E('delete S.'+flag);
  }
  console.log('Map '+map+' '+w+'×'+h+': new plant production, costs/timing, hidden airbase build, legacy paid queue completion and refund, total cap, navigation and practice PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
