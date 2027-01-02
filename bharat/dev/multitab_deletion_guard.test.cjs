/* A stale tab must not recreate a campaign ended in another tab. */
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',CP='akhandBharat711.arrival.complete';
;(async()=>{
 const root=process.argv[2]||'.',store=new Map();
 const a=page(root,{store,w:390,h:844,touch:true});await a.settle();
 a.E("act('begin');act('historycontinue');act('storynext');act('storynext');act('storynext')");
 assert(store.has(KEY));
 const b=page(root,{store,w:390,h:844,touch:true});await b.settle();
 assert.equal(b.E('S.sc.map'),1);assert(b.E('slotSeen!==null'));
 // Tab B ends the shared campaign through the ordinary outcome path.
 b.E("win(1,'village')");b.frame(300);
 assert.equal(b.q('#dlg').dataset.k,'over');assert(!store.has(KEY),'Ending tab did not clear its own save');assert.equal(b.E('slotSeen'),null);
 // Tab A is stale even though the newer storage value is now absent.
 a.E('S.t=25;save()');
 assert(!store.has(KEY),'Stale tab resurrected an ended campaign');
 assert(a.E('slotConflict&&!storageOK'),'Deleted slot not recognized as conflict');
 a.E("S.sc.complete=1;S.sc.secured=[1,1];arrivalCompletePage();act('chapter2')");
 assert.equal(a.E('S.sc.map'),1);assert(!store.has(KEY));assert(!store.has(CP),'Stale transition wrote checkpoint');
 a.E("S.sc.complete=0;win(1,'village')");a.frame(300);
 assert(!store.has(KEY));
 a.E("act('retry')");assert.equal(a.q('#dlg').dataset.k,'retry-confirm');assert(a.q('#dlg').innerHTML.includes('Another tab ended or removed this campaign'));
 a.E("act('retrycancel')");assert(!store.has(KEY));assert.equal(a.E('S.won'),1);
 a.E("act('retry');act('retryyes')");assert(store.has(KEY));assert.equal(a.E('S.won'),null);
 assert(!a.E('slotConflict'),'Explicit replacement should adopt absence');
 // Same tab's ordinary defeat still clears the save and retries immediately.
 a.E("win(1,'village')");a.frame(300);assert(!store.has(KEY));
 a.E("act('retry')");assert.equal(a.E('S.won'),null);assert(store.has(KEY));
 // New campaign reset after a different page ends also requires explicit consent.
 const c=page(root,{store,w:390,h:844,touch:true});await c.settle();
 a.E("win(1,'village')");a.frame(300);assert(!store.has(KEY));
 c.E("act('begin2')");assert.equal(c.q('#dlg').dataset.k,'replace-campaign');
 c.E("act('confirmcancel')");assert(!store.has(KEY));assert.equal(c.E('S.sc.map'),1);
 c.E("act('begin2');act('confirmbegin:begin2')");
 assert(store.has(KEY));assert(c.E('S.sc.royalIntro'));assert.equal(c.E('S.won'),null);assert(!c.E('slotConflict'));
 console.log('Cross-tab deletion is a conflict; stale autosave/transition blocked, deliberate retry confirmation safe, ordinary retry unchanged PASS');
})().catch(e=>{console.error(e);process.exit(1)});
