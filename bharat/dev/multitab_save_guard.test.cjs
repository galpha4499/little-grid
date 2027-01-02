/* Exact v42 page and two independent tabs with shared localStorage. */
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',CP='akhandBharat711.arrival.complete';
;(async()=>{
 const root=process.argv[2]||'.',store=new Map();
 const a=page(root,{store,w:390,h:844,touch:true});await a.settle();
 a.E("act('begin');act('historycontinue');act('storynext');act('storynext');act('storynext')");
 const first=store.get(KEY);assert(first);
 // A second independent page intentionally starts Map 2.
 const b=page(root,{store,w:390,h:844,touch:true});await b.settle();
 b.E("act('begin2');act('confirmbegin:begin2');N(0).name='Second tab save';S.t=37;save()");
 let foreign=store.get(KEY);assert.equal(JSON.parse(foreign).n[0].name,'Second tab save');
 assert.notEqual(foreign,first);
 // Older page cannot autosave over the new world, or switch chapters on top of it.
 a.E("S.t=12;save()");assert.equal(store.get(KEY),foreign);assert(a.E('slotConflict&&!storageOK'));
 a.E("menu()");assert(a.q('#dlg').innerHTML.includes('Another tab changed the campaign save'));
 a.E("S.sc.complete=1;S.sc.secured=[1,1];arrivalCompletePage();act('chapter2')");
 assert.equal(a.E('S.sc.map'),1);assert.equal(store.get(KEY),foreign);assert(!store.has(CP));
 a.E("S.sc.complete=0;win(1,'village')");a.frame(300);
 assert.equal(a.q('#dlg').dataset.k,'over');assert.equal(store.get(KEY),foreign,'defeated stale tab deleted newer save');
 // Retry confirmation cannot authorize a different save arriving while open.
 a.E("act('retry')");assert.equal(a.q('#dlg').dataset.k,'retry-confirm');
 b.E("S.t=38;save()");foreign=store.get(KEY);assert.equal(JSON.parse(foreign).t,38);
 a.E("act('retryyes')");assert.equal(a.q('#dlg').dataset.k,'retry-confirm');assert.equal(a.E('S.won'),1);assert.equal(store.get(KEY),foreign);
 a.E("act('retrycancel')");assert.equal(a.q('#dlg').dataset.k,'over');assert.equal(store.get(KEY),foreign);
 a.E("act('retry');act('retryyes')");assert.equal(a.E('S.won'),null);assert.equal(a.E('S.sc.map'),1);assert(!a.E('slotConflict'));assert.equal(JSON.parse(store.get(KEY)).sc.map,1);
 // The now-stale Map2 tab cannot autosave over the deliberately restarted Map1.
 const restarted=store.get(KEY);b.E('save()');assert.equal(store.get(KEY),restarted);assert(b.E('slotConflict'));
 // Normal single-tab defeat still removes its own save and retries immediately.
 a.E("win(1,'village')");a.frame(300);assert(!store.has(KEY));
 a.E("act('retry')");assert.equal(a.E('S.won'),null);assert.equal(a.E('S.sc.map'),1);assert(store.has(KEY));
 console.log('Multi-tab save: newer world survives stale autosave/transition/defeat, fresh confirmation and cancel, single-tab defeat/retry PASS');
})().catch(e=>{console.error(e);process.exit(1)});
