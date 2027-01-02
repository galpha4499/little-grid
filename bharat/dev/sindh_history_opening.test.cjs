const assert=require('node:assert/strict'),page=require('./page_stub.cjs');
const KEY='akhandBharat711.world.v1';
(async()=>{
 for(const [w,h] of [[320,568],[390,844],[844,390]]){
  const p=page('.',{w,h,touch:true});await p.settle();const E=p.E,d=p.q('#dlg');
  assert(d.innerHTML.includes('Play Map 1'));
  E("act('begin')");assert(E('started&&paused&&openingLocked()&&dlg.open'));assert.equal(d.dataset.k,'history-opening');
  assert(d.innerHTML.includes('SINDH · 711–712 CE')&&d.innerHTML.includes('HISTORICAL BACKGROUND'));assert(d.innerHTML.includes('FICTIONAL EXPEDITION LOG'));assert(d.innerHTML.includes('For 1,200 years, India fought back against the barbarians. We went back to Sindh to change how that war began.'));
  assert(!d.innerHTML.includes('data-a=close'));assert(!d.innerHTML.includes('slavery'));
  const frozen=E('pack()'),saved=p.st.store.get(KEY),speaker=E('S.dialogue[0].speaker');assert.equal(speaker,'Major Meghnadh');assert.equal(E('S.sc.opening'),3);
  E("act('storynext');act('resume');act('pause');act('menu');act('begin2');tick(2)");
  assert.equal(E('pack()'),frozen);assert.equal(p.st.store.get(KEY),saved);assert.equal(E('S.t'),0);assert(d.open);
  let cancelled=false;d.fire('cancel',{preventDefault(){cancelled=true}});assert(cancelled&&d.open);
  E("act('historycontinue');act('historycontinue')");assert(!d.open);assert.equal(E('S.sc.opening'),3);assert.equal(E('pack()'),frozen);
  for(let i=0;i<3;i++){E("act('storynext')");assert.equal(E('S.sc.opening'),2-i);assert.equal(E('S.t'),0)}
  assert(!E('openingLocked()'));E('tick(.1)');assert(E('S.t')>0);E('help()');assert(/Further reading: Sandeep Balakrishna/.test(d.innerHTML));
  const returning=page('.',{store:new Map([[KEY,saved]]),w,h,touch:true});await returning.settle();returning.E("act('resume')");assert(!returning.E('dlg.open'));assert.equal(returning.E('S.sc.opening'),3);
  const map2=page('.',{w,h,touch:true});await map2.settle();map2.E("act('begin2')");assert(!map2.E('dlg.open'));assert(map2.E('S.sc.royalIntro&&S.sc.map!==1'));
  console.log(w+'×'+h+': true start, blocked controls/escape, double click, 3 unchanged cards, returning and Map2 PASS');
 }
})().catch(e=>{console.error(e);process.exit(1)});
