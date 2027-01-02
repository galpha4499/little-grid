// Actual phone page actions and a legal order/tick, with storage failure then retry.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1';
const root=process.argv[2]||'.';
const fresh=async(store=new Map())=>{const p=page(root,{w:390,h:844,touch:true,store});await p.settle();return p};
;(async()=>{
 for(const action of ['test','teach']){
  const p=await fresh(),E=p.E,dlg=()=>p.q('#dlg');
  E("setup.name='Preserve practice';setup.diff=2;act('begin');act('historycontinue');while(openingLocked())act('storynext');save()");
  const original=p.st.store.get(KEY);
  E("send(S.u.filter(u=>u.k==='para'),550,905,'attack');for(let i=0;i<100;i++)tick(.1)");
  const live=E('pack()'),t=E('S.t');assert(t>9&&JSON.parse(original).t===0);
  const put=p.g.localStorage.setItem;let quota=original.length,attempts=0;
  p.g.localStorage.setItem=(k,v)=>{if(k===KEY&&v.length>quota){attempts++;throw Error('QuotaExceededError')}put(k,v)};
  // A finite quota fixture must reliably reject this active save.
  quota=live.length-1;
  E("menu()");if(action==='test')E("act('new')");
  const kind=dlg().dataset.k;
  E("act("+JSON.stringify(action)+")");
  assert(attempts>0);assert.equal(E('pack()'),live,'live world unchanged');
  assert.equal(p.st.store.get(KEY),original);assert(E('paused&&!storageOK&&!S.prac&&!S.test'));
  assert.equal(dlg().dataset.k,kind);assert(dlg().open);
  assert(p.q('#toast').textContent.includes('Current campaign could not be saved'));
  // Free storage and choose the same action; save must precede world replacement.
  quota=Infinity;E("act("+JSON.stringify(action)+")");
  assert.equal(p.st.store.get(KEY),live);assert(E('storageOK'));
  if(action==='test'){assert(E('S.test'));E("act('leave')")}
  else{assert(E('S.prac&&S.tut===0'));E("act('tutend')")}
  assert(p.st.reload);assert.equal(p.st.store.get(KEY),live);
  const returned=await fresh(p.st.store);
  assert(returned.E('resumed'));assert.equal(returned.E('S.diff'),2);
  assert.equal(returned.E('nameOf(0)'),'Preserve practice');assert.equal(returned.E('S.t'),JSON.parse(live).t);
 }
 // Newer active slot appearing after the excursion menu opened is not consent.
 for(const action of ['test','teach']){
  const tab=await fresh(),E=tab.E;
  E("act('begin');act('historycontinue');while(openingLocked())act('storynext');save();for(let i=0;i<20;i++)tick(.1);menu()");
  if(action==='test')E("act('new')");
  const current=E('pack()'),raw=tab.st.store.get(KEY),other=JSON.parse(raw);other.n[0].name='Other tab';
  const newer=JSON.stringify(other);tab.st.store.set(KEY,newer);
  E("act("+JSON.stringify(action)+")");
  assert.equal(E('pack()'),current);assert.equal(tab.st.store.get(KEY),newer);
  assert(E('slotConflict&&!storageOK&&paused'));assert(tab.q('#toast').textContent.includes('Another tab changed'));
 }
 // An existing sandbox/practice excursion remains unsaved and may open tutorial.
 const base=await fresh();base.E("act('begin');act('historycontinue');while(openingLocked())act('storynext');save();menu();act('new');act('test')");
 const durable=base.st.store.get(KEY);
 base.g.localStorage.setItem=()=>{throw Error('No practice writes allowed')};
 base.E("menu();act('teach')");assert(base.E('S.prac&&S.tut===0'));assert.equal(base.st.store.get(KEY),durable);
 // New players with no campaign may still enter Testing ground without storage.
 const p=await fresh();p.g.localStorage.setItem=()=>{throw Error('Unavailable')};
 p.E("act('test')");assert(p.E('S.test'));assert(!p.st.store.has(KEY));
 // A lost first save (no durable campaign yet) must not be discarded for tutorial.
 const q=await fresh();q.g.localStorage.setItem=()=>{throw Error('Unavailable')};
 q.E("act('begin');act('historycontinue');while(openingLocked())act('storynext');for(let i=0;i<20;i++)tick(.1);menu()");
 const before=q.E('pack()');q.E("act('teach')");assert.equal(q.E('pack()'),before);assert(!q.st.store.has(KEY));
 assert(q.q('#toast').textContent.includes('Current campaign could not be saved'));
 console.log('Testing/tutorial excursions: actual active progress, quota failure, safe retry/return, fresh sandbox, absent save and late conflict protection PASS');
})().catch(e=>{console.error(e);process.exit(1)});
