const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',CP='akhandBharat711.arrival.complete';
;(async()=>{
 const store=new Map(),p=page(process.argv[2]||'.',{store,w:390,h:844,touch:true});await p.settle();
 const E=p.E,dlg=()=>p.q('#dlg'),defeat=(why)=>{E("win(1,"+JSON.stringify(why)+")");p.frame(300);assert.equal(E('S.won'),1);assert.equal(dlg().dataset.k,'over');assert(dlg().innerHTML.includes('Try again'))};
 assert(dlg().innerHTML.includes('Play Map 1'));
 E("setup.diff=2;setup.name='Expedition Test';act('begin');act('historycontinue')");
 assert.equal(E('S.sc.map'),1);assert.equal(E('S.diff'),2);assert(E('openingLocked()'));
 E("act('storynext');act('storynext');act('storynext')");
 defeat('village');assert(!store.has(KEY));assert(dlg().innerHTML.includes('Map 1'));
 E("act('retry')");
 assert.equal(E('S.sc.map'),1);assert.equal(E('S.diff'),2);assert.equal(E('nameOf(0)'),'Expedition Test');
 assert.equal(E('S.t'),0);assert(!E('openingLocked()'));assert.equal(E('S.dialogue.length'),0);assert.equal(E('S.won'),null);assert.equal(E('paused'),false);
 // When the portrait opening handoff is installed, retry uses the same
 // battle camera and selects the ready Paras without ordering them.
 if(E("typeof firstPhoneBattle==='function'")){
  assert(E("firstPhoneBattle()&&sel.length===openingBattleParas().length&&sel.every(i=>openingBattleParas().includes(i))"));
  assert(E("Math.abs(cx-openingBattleShot(arrivalVillages()[0]).x)<1&&Math.abs(cy-openingBattleShot(arrivalVillages()[0]).y)<1"));
  assert(E("S.u.filter(u=>sel.includes(u.i)).every(u=>!u.o)"));
 }
 assert.equal(JSON.parse(store.get(KEY)).sc.opening,0);p.frame(300);assert(E('S.t')>0);

 // Finish existing Map 1 and advance by the original checkpoint path.
 E("S.sc.complete=1;S.sc.secured=[1,1];arrivalCompletePage();act('chapter2')");
 const cp=store.get(CP);assert(cp);assert(JSON.parse(cp).sc.complete);
 assert(E('S.sc.royalIntro'));assert(E('S.sc.arrivalComplete'));assert.equal(E('S.diff'),2);
 defeat('daughters');assert(!store.has(KEY));assert(dlg().innerHTML.includes('Map 2'));
 E("act('retry')");
 assert(E('S.sc.royalIntro'));assert(E('S.sc.arrivalComplete'));assert.equal(E('S.diff'),2);assert.equal(E('S.won'),null);assert.equal(E('S.dialogue.length'),0);assert.equal(store.get(CP),cp);assert.equal(E('S.t'),0);
 
 // A different valid save exists (e.g. another tab): explicit confirmation, cancel safe.
 const active=store.get(KEY);defeat('dahir');store.set(KEY,active);
 E("act('retry')");assert.equal(dlg().dataset.k,'retry-confirm');assert.equal(E('S.won'),1);assert.equal(store.get(KEY),active);
 E("act('retrycancel')");assert.equal(dlg().dataset.k,'over');assert.equal(store.get(KEY),active);
 E("act('retry')");E("act('retryyes')");assert.equal(E('S.won'),null);assert(E('S.sc.royalIntro'));assert.equal(store.get(CP),cp);

 // Older direct-rescue Map 2 saves remain compatible, no forced new scenario.
 E("newGame(0,0,0,2,false);N(0).name='Legacy';save()");defeat('daughters');E("act('retry')");
 assert.equal(E('retryStage()'),2);assert(!E('S.sc.royalIntro'));assert.equal(E('S.diff'),0);assert.equal(E('nameOf(0)'),'Legacy');assert.equal(store.get(CP),cp);
 
 // Victories retain the ordinary title flow and never show retry.
 E("win(0,'sindh')");p.frame(300);assert.equal(dlg().dataset.k,'over');assert(!dlg().innerHTML.includes('Try again'));assert(dlg().innerHTML.includes('New game'));
 E("act('new')");assert.equal(dlg().dataset.k,'start');assert(dlg().innerHTML.includes('Review completed Map 1'));assert.equal(store.get(CP),cp);
 console.log('Retry: actual page at phone size, both maps, same name/difficulty, opening skip, checkpoint, confirm/cancel, old save and victory PASS');
})().catch(e=>{console.error(e);process.exit(1)});
