const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',root=process.argv[2]||'.';
async function make(store=new Map()){const p=page(root,{w:390,h:844,touch:true,store});await p.settle();return p}
(async()=>{
 // Transparent false-start: new player chooses Map2; no default Map1 should be persisted before intended map.
 const p=await make(),E=p.E,put=p.g.localStorage.setItem;
 assert(!p.st.store.has(KEY));let attempts=[];
 p.g.localStorage.setItem=(k,v)=>{if(k===KEY){const q=JSON.parse(v);attempts.push(q.sc?.map===1?1:2);if(q.sc?.map!==1)throw Error('QuotaExceeded')}put(k,v)};
 E("act('begin2')");
 assert.deepEqual(attempts,[2],'only intended Map2 must attempt save');
 assert(!p.st.store.has(KEY),'failed first Map2 must not invent a Map1 save');
 assert(E('S.sc.royalIntro&&started&&!paused&&!storageOK'));
 assert.match(p.q('#toast').textContent,/could not be saved|not saved/i);
 p.g.localStorage.setItem=put;E('save()');assert(JSON.parse(p.st.store.get(KEY)).sc.royalIntro);
 // Explicit reset doesn't overwrite another tab's active save with stale world first.
 const original=await make();original.E("setup.name='Other tab';act('begin');act('historycontinue');while(openingLocked())act('storynext');save()");
 const raw=original.st.store.get(KEY),q=await make(new Map([[KEY,raw]]));const F=q.E;
 F("N(0).name='Stale tab';menu();act('new');act('begin2')");
 assert.equal(q.q('#dlg').dataset.k,'replace-campaign');
 const write=q.g.localStorage.setItem;let writes=[];
 q.g.localStorage.setItem=(k,v)=>{if(k===KEY){const w=JSON.parse(v);writes.push(w.sc?.map===1?1:2);if(w.sc?.map!==1)throw Error('QuotaExceeded')}write(k,v)};
 F("act('confirmbegin:begin2')");
 assert.deepEqual(writes,[2]);
 assert.equal(q.st.store.get(KEY),raw,'failed replacement preserves prior durable save byte-for-byte');
 assert(F('S.sc.royalIntro&&started&&!paused&&!storageOK'));
 console.log('Campaign start saves only intended world, preserves previous durable save on write failure, storage recovery PASS');
})().catch(e=>{console.error(e);process.exit(1)});
