const fs=require('node:fs'),assert=require('node:assert/strict');
const file=process.argv[2]||'bharat/index.html',dir=process.argv[3]||'checkpoints',e=fs.readFileSync(file,'utf8').split('<script id=engine>')[1].split('</script>')[0];
const read=n=>fs.readFileSync(dir+'/'+n+'-1.json','utf8');
new Function('assert','occupied','secured','pre',e+`
 const seed=1337;Math.random=(()=>{let s=seed;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}})();
 assert(unpack(occupied));const ids=S.sc.eastOccupation.slice(),count=S.u.length;assert.equal(eastGuardAlive(),6);
 for(const bad of [undefined,null,{},[],[ids[0],ids[0]],'invalid']){
  const q=JSON.parse(occupied);if(bad===undefined)delete q.sc.eastOccupation;else q.sc.eastOccupation=bad;
  assert(unpack(JSON.stringify(q)));assert.equal(eastGuardAlive(),6);assert.deepEqual(S.sc.eastOccupation.slice().sort((a,b)=>a-b),ids.slice().sort((a,b)=>a-b));assert.equal(S.u.length,count);
  assert(!investigateEast(S.u.filter(u=>!u.s&&u.k==='para')));assert(!secureEast(S.u.filter(u=>!u.s&&u.k==='para')));
  assert(unpack(pack()));assert.equal(eastGuardAlive(),6);
 }
 assert(unpack(secured));const eId=S.sc.eastLiberated;
 const q=JSON.parse(secured);delete q.sc.eastLiberated;
 assert(unpack(JSON.stringify(q)));assert.equal(S.sc.eastLiberated,eId);
 assert(riversideCivic(byId.get(eId)));assert(q.b.some(b=>b.riversideCivic===eId&&b.k==='farm'));
 assert(!eastAvailable());const n=S.b.length;assert(unpack(pack()));assert.equal(S.b.length,n);
 assert(unpack(pre));assert(!S.sc.eastOccupation&&!S.sc.eastOccupationInvalid&&eastAvailable());
 // A corrupted occupation record with no actual tagged soldiers must not grant instant liberation or respawn soldiers.
 const unknown=JSON.parse(pre);unknown.sc.eastOccupation={unknown:1};assert(unpack(JSON.stringify(unknown)));assert(!eastAvailable());
 console.log('settlement save guard: normal and corrupt occupation metadata, civilian town identity, no duplicate city or guard respawn PASS');
`)(assert,read('occupied'),read('secured'),read('pre'));
