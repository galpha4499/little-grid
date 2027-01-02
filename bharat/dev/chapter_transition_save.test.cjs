// Actual Map 1 orders and ticks, then a phone-page storage write failure between the two maps.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',CP='akhandBharat711.arrival.complete';
;(async()=>{
 const p=page(process.argv[2]||'.',{w:390,h:844,touch:true});await p.settle();const E=p.E,dlg=()=>p.q('#dlg');
 E("let chapterTestSeed=1337;Math.random=()=>{chapterTestSeed=(chapterTestSeed+0x6D2B79F5)|0;let t=Math.imul(chapterTestSeed^chapterTestSeed>>>15,1|chapterTestSeed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}");
 E("setup.diff=1;setup.name='Checkpoint Test';act('begin');act('historycontinue');while(openingLocked())act('storynext')");
 E(`for(let i=0,last=-100,phase=-1;i<10000&&S.won==null&&!S.sc.complete;i++){
   const a=S.u.filter(u=>u.s===0&&u.hp>0&&armed(u.k)&&!royalUnit(u)&&u.k!=='citizen'),v=arrivalVillages(),f=S.u.filter(u=>u.s===1&&u.hp>0),ph=S.sc.secured[0]?S.sc.resourceTime?2:1:0;
   while(S.dialogue?.length)dismissStory();
   if(ph!==phase||S.t-last>=9){phase=ph;let t=v[ph===2?1:0],near=f.slice().sort((a,b)=>gap(a,t)-gap(b,t))[0];if(near&&gap(near,t)<220)t=near;send(a,t.x,t.y+38,'attack');last=S.t}tick(.1)
 }`);
 assert(E('S.sc.complete'),'complete actual Map 1');
 E('arrivalCompletePage()');
 const old=p.st.store.get(KEY),checkpoint=JSON.parse(old);assert.equal(checkpoint.sc.map,1);assert(checkpoint.sc.complete);
 const orig=p.g.localStorage.setItem,used=()=>[...p.st.store.values()].reduce((n,v)=>n+v.length,0);
 let quota=used(),failed=[];
 p.g.localStorage.setItem=(k,v)=>{
   const bytes=used()-(p.st.store.get(k)?.length||0)+v.length;
   if(bytes>quota){failed.push([k,bytes,quota]);throw Error('QuotaExceededError')}
   orig(k,v)
 };
 // If the first write fails, must retain the current map and checkpoint dialog.
 E("act('chapter2')");assert(!p.st.store.has(CP));assert(E('S.sc.complete&&paused'));assert.equal(dlg().dataset.k,'chapter');assert.equal(p.st.store.get(KEY),old);
 assert.equal(failed.at(-1)[0],CP);quota=used()+old.length;
 // If the second write fails, the completed checkpoint exists, but the world must still be Map 1.
 E("act('chapter2')");
 assert.equal(failed.at(-1)[0],KEY);assert(failed.at(-1)[1]>quota);
 assert.equal(p.st.store.get(CP),old);assert.equal(p.st.store.get(KEY),old);
 assert.equal(E('S.sc.map'),1);assert(E('S.sc.complete&&paused'));assert(!E('storageOK'));
 assert.equal(E('S.t'),checkpoint.t);assert.equal(E('nameOf(0)'),'Checkpoint Test');assert.equal(E('S.diff'),1);
 assert.equal(dlg().dataset.k,'chapter');assert(dlg().open);assert(dlg().innerHTML.includes('Continue to Map 2'));
 assert(p.q('#toast').textContent.includes('Map 2 could not be saved'));
 p.frame(300);assert.equal(E('S.t'),checkpoint.t);
 const restored=JSON.parse(E('pack()'));
 for(const k of ['t','seq','sec','sc','u','dialogue','diff','belts'])assert.deepEqual(restored[k],checkpoint[k],'rollback preserved '+k);
 assert.deepEqual(restored.n.map(n=>n.res),checkpoint.n.map(n=>n.res));
 assert.deepEqual(restored.b.map(b=>[b.i,b.k,b.x,b.y,b.hp,b.q]),checkpoint.b.map(b=>[b.i,b.k,b.x,b.y,b.hp,b.q]));
 const reloaded=page(process.argv[2]||'.',{store:new Map(p.st.store),w:390,h:844,touch:true});await reloaded.settle();
 assert(reloaded.E('S.sc.complete&&paused'));assert.equal(reloaded.q('#dlg').dataset.k,'chapter');
 // The player can safely retry after freeing storage, without playing either stage twice.
 quota=Infinity;E("act('chapter2')");
 assert(E('S.sc.royalIntro&&S.sc.arrivalComplete&&!paused&&storageOK'));assert.equal(E('S.diff'),1);assert.equal(E('nameOf(0)'),'Checkpoint Test');
 assert.equal(p.st.store.get(CP),old);assert(JSON.parse(p.st.store.get(KEY)).sc.royalIntro);assert(!dlg().open);
 p.frame(300);assert(E('S.t')>0);
 // Late conflict between checkpoint write and active write: do not touch the newer world.
 const alternate=page(process.argv[2]||'.',{store:new Map([[KEY,old]]),w:390,h:844,touch:true});await alternate.settle();
 const newer=p.st.store.get(KEY),put=alternate.g.localStorage.setItem;
 alternate.g.localStorage.setItem=(k,v)=>{put(k,v);if(k===CP)alternate.st.store.set(KEY,newer)};
 alternate.E("act('chapter2')");
 assert.equal(alternate.st.store.get(KEY),newer);assert(alternate.E('S.sc.complete&&paused&&slotConflict&&!storageOK'));
 assert.equal(alternate.q('#dlg').dataset.k,'chapter');
 assert(alternate.q('#toast').textContent.includes('Another tab changed'));
 console.log('Chapter transition: actual completed Map 1, checkpoint failure, active Map 2 save failure, reload, successful retry and late conflict PASS');
})().catch(e=>{console.error(e);process.exit(1)});
