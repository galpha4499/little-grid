const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),KEY='akhandBharat711.world.v1';
const action=(p,name)=>p.q('#acts').innerHTML.match(new RegExp('data-a="('+name+':\\d+:\\d+)"'))?.[1];
const click=(p,a)=>{const button={dataset:{a},disabled:false};for(const fn of p.st.listeners.click||[])fn({detail:0,target:{closest:()=>button}})};
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
 const store=new Map(),a=page('.',{store,w,h,touch});await a.settle();
 a.E("let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};act('begin2');while(S.dialogue?.length)act('storynext');");
 const carrier=a.E("S.u.find(c=>c.s===0&&c.k==='scout'&&S.u.filter(p=>p.k==='para'&&p.s===0&&!scoutBoardReason(p,c)).length>=2)?.i");
 assert(carrier,'actual existing initial carrier with two eligible close groups');
 a.E('choose(['+carrier+']);ui(true)');const first=action(a,'board-scout');assert(first);
 click(a,first);assert.equal(a.E('groundPassengers(byId.get('+carrier+')).length'),1);
 const one=store.get(KEY),firstPara=+first.split(':')[1],oldLeave=action(a,'disembark-scout'),oldSecond=action(a,'board-scout');
 assert(oldLeave&&oldSecond);const otherPara=+oldSecond.split(':')[1];
 const b=page('.',{store,w,h,touch});await b.settle();b.E("act('resume');choose(["+carrier+"]);ui(true)");
 assert.equal(action(b,'board-scout'),oldSecond);click(b,oldSecond);
 const foreign=store.get(KEY);assert.notEqual(foreign,one);
 const riders=JSON.parse(foreign).u.filter(u=>u.ride===carrier).map(u=>u.i).sort((x,y)=>x-y);
 assert.deepEqual(riders,[firstPara,otherPara].sort((x,y)=>x-y));
 // The stale older page still has one passenger. A stale exact action for
 // that carrier must not act while a different Para squad is selected.
 a.E('choose(['+otherPara+']);ui(true)');
 const stale=a.E('pack()');click(a,oldLeave);assert.equal(a.E('pack()'),stale);assert.equal(store.get(KEY),foreign);
 assert.equal(a.E('JSON.stringify(sel)'),JSON.stringify([otherPara]));
 // Returning to the original vehicle makes the same old action locally
 // valid, but not durable: the newer tab's two-passenger save must survive.
 a.E('choose(['+carrier+']);ui(true)');click(a,oldLeave);
 assert.equal(a.E('groundPassengers(byId.get('+carrier+')).length'),0);
 assert.equal(a.E('JSON.stringify(sel)'),JSON.stringify([firstPara]));assert(a.E('slotConflict&&!storageOK'));
 assert(a.q('#toast').textContent.includes('not saved'));assert(a.q('#toast').textContent.includes('another tab'));
 assert.equal(store.get(KEY),foreign);a.E('save()');assert.equal(store.get(KEY),foreign);
 // Fresh page gets exact newer slot, no prior selection. Stale Board and
 // Disembark clicks cannot target anything until explicit selection.
 const c=page('.',{store,w,h,touch});await c.settle();c.E("act('resume')");
 assert.equal(c.E('groundPassengers(byId.get('+carrier+')).length'),2);assert.equal(c.E('sel.length'),0);
 const fresh=c.E('pack()');click(c,oldSecond);click(c,oldLeave);assert.equal(c.E('pack()'),fresh);assert.equal(store.get(KEY),foreign);
 c.E('choose(['+carrier+']);ui(true)');assert(!action(c,'board-scout'));
 const full=c.E('pack()');click(c,oldSecond);assert.equal(c.E('pack()'),full);assert.equal(store.get(KEY),foreign);
 const newLeave=action(c,'disembark-scout');assert(newLeave);const expected=+newLeave.split(':')[2];click(c,newLeave);
 assert.equal(c.E('groundPassengers(byId.get('+carrier+')).length'),1);
 assert.equal(c.E('JSON.stringify(sel)'),JSON.stringify([expected]));assert(c.E('storageOK&&!slotConflict'));
 assert.notEqual(store.get(KEY),foreign);assert.equal(JSON.parse(store.get(KEY)).u.filter(u=>u.ride===carrier).length,1);
 console.log(w+'×'+h+': independent shared-storage tabs, stale selection/action rejects, old valid local unload marked not saved, newer 2-seat state preserved, fresh unselected stale controls no-op, new explicit unload saved PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
