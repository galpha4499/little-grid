const assert=require('node:assert/strict'),page=require('./page_stub.cjs');
(async()=>{
const p=page('.',{w:390,h:844,touch:true});await p.settle();
const E=p.E,d=p.q('#dlg'),key='akhandBharat711.world.v1';
E("act('begin')");
const frozen=E('pack()');
const gate=()=>{assert(d.open);assert.equal(d.dataset.k,'history-opening');assert(E('paused'));assert.equal(E('S.sc.opening'),3);assert.equal(E('S.t'),0);assert.equal(E('pack()'),frozen)};
const keypress=key=>{const e={key,target:d,preventDefault(){}};for(const f of p.st.listeners.keydown||[])f(e);d.fire('keydown',e)};
const resize=(w,h)=>{p.g.innerWidth=w;p.g.innerHeight=h;for(const f of p.st.listeners.resize||[])f()};
gate();for(const k of [' ','Enter','Escape','ArrowLeft','ArrowUp','a','l','.']){keypress(k);gate()}
E("document.hidden=true");p.g.document.fire('visibilitychange');p.frame(600000);gate();
resize(844,390);p.frame(20);gate();
for(const f of p.st.listeners.pagehide||[])f();assert.equal(p.st.store.get(key),frozen);
E("document.hidden=false");p.g.document.fire('visibilitychange');p.frame(600000);gate();
resize(390,844);p.frame(20);gate();
E("act('historycontinue');act('historycontinue')");assert(!d.open&&E('!paused'));assert.equal(E('S.sc.opening'),3);
p.frame(600000);assert.equal(E('S.t'),0);
E("act('storynext')");assert.equal(E('S.sc.opening'),2);E("document.hidden=true");p.g.document.fire('visibilitychange');p.frame(600000);assert.equal(E('S.sc.opening'),2);assert.equal(E('S.t'),0);
E("document.hidden=false");p.g.document.fire('visibilitychange');resize(844,390);p.frame(600000);assert.equal(E('S.sc.opening'),2);assert.equal(E('S.t'),0);
E("act('storynext');act('storynext')");assert.equal(E('S.sc.opening'),0);assert(E('!paused'));p.frame(200);assert(E('S.t')>0);
console.log('history hidden/suspension + 600s RAF gap, rotations, global keyboard, pagehide, and post-Continue visibility/remaining 3 cards PASS');
})().catch(e=>{console.error(e);process.exit(1)});
