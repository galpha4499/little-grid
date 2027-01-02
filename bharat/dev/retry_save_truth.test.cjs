const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const KEY='akhandBharat711.world.v1',CP='akhandBharat711.arrival.complete',root=process.argv[2]||'.';
async function defeat(stage){
 const p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("setup.diff=2;setup.name='Retry test';act("+JSON.stringify(stage===1?'begin':'begin2')+");act('historycontinue');while(openingLocked())act('storynext');win(1,'village')");p.frame(300);
 assert.equal(E('S.won'),1);assert(!p.st.store.has(KEY));assert.equal(p.q('#dlg').dataset.k,'over');
 return p;
}
(async()=>{
 for(const stage of [1,2]){
  const p=await defeat(stage),E=p.E;const put=p.g.localStorage.setItem;
  p.g.localStorage.setItem=(k,v)=>{if(k===KEY)throw Error('QuotaExceededError');put(k,v)};
  E("act('retry')");
  assert(E('S.won==null&&!paused&&!storageOK'));
  assert(!p.st.store.has(KEY));
  assert.match(p.q('#toast').textContent,/not saved.*storage/i);
  assert.equal(E('retryStage()'),stage);assert.equal(E('S.diff'),2);assert.equal(E('nameOf(0)'),'Retry test');
  // The retry remains playable offline; restoring storage can persist it.
  p.frame(300);p.g.localStorage.setItem=put;E('save()');
  assert(E('storageOK'));assert(JSON.parse(p.st.store.get(KEY)).won==null);
 }
 // A concurrent write after retry begins is diagnosed, never hidden by success.
 const p=await defeat(2),E=p.E;
 const other=E('pack()'),read=p.g.localStorage.getItem;let reads=0;
 p.g.localStorage.getItem=k=>{if(k===KEY&&++reads===3)p.st.store.set(KEY,other);return read(k)};
 // campaignSaveExists() and slotChanged() read first; actual save sees latest value.
 E("act('retry')");
 assert(E('slotConflict&&!storageOK'));assert.equal(p.st.store.get(KEY),other);
 assert.match(p.q('#toast').textContent,/another tab.*not saved/i);
 console.log('Retry save truth: two actual chapter retries with failed writes, storage recovery, and late conflict PASS');
})().catch(e=>{console.error(e);process.exit(1)});
