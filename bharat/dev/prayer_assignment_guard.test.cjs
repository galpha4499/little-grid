// Actual first village combat and actual phone UI prayer commands before/after the pledge.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
const root=process.argv[2]||'.',KEY='akhandBharat711.world.v1';
;(async()=>{
 const p=page(root,{w:390,h:844,touch:true});await p.settle();const E=p.E;
 E("let prayerTestSeed=1337;Math.random=()=>{prayerTestSeed=(prayerTestSeed+0x6D2B79F5)|0;let t=Math.imul(prayerTestSeed^prayerTestSeed>>>15,1|prayerTestSeed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}");
 E("act('begin');act('historycontinue');while(openingLocked())act('storynext');choose([S.sc.hq])");
 assert(p.q('#acts').innerHTML.includes('data-a="pray"'),'single Pray action visible');
 const before=E("JSON.stringify(S.u.map(u=>[u.i,u.o]))");
 E("act('pray')");
 assert.equal(E("JSON.stringify(S.u.map(u=>[u.i,u.o]))"),before);assert.equal(E('prayersAt(byId.get(S.sc.hq)).length'),0);
 assert(p.q('#toast').textContent.includes('Secure the first village'));
 E(`for(let i=0,last=-100;i<1200&&!S.sc.secured[0]&&S.won==null;i++){
  let v=arrivalVillages()[0],a=S.u.filter(u=>u.s===0&&u.hp>0&&armed(u.k)&&!royalUnit(u)&&u.k!=='citizen');
  if(S.t-last>=9){send(a,v.x,v.y+38,'attack');last=S.t}while(S.dialogue?.length&&!S.sc.secured[0])dismissStory();tick(.1)
 }`);
 assert(E('S.sc.secured[0]&&arrivalWorksPending()'));
 E("save()");
 const raw=p.st.store.get(KEY);assert(JSON.parse(raw).sc.worksPending);assert.equal(JSON.parse(raw).u.filter(u=>u.s===0&&u.k==='citizen'&&!u.villager).length,3);
 const q=page(root,{w:390,h:844,touch:true,store:new Map(p.st.store)});await q.settle();const F=q.E;
 assert(F('resumed&&arrivalWorksPending()'));F("act('resume');choose([arrivalVillages()[0].i])");
 assert(q.q('#acts').innerHTML.includes('data-a="pray"'));
 F("act('pray')");assert.equal(F('prayersAt(arrivalVillages()[0]).length'),1);
 assert(F('prayersAt(arrivalVillages()[0]).every(u=>u.villager)'));
 assert(F('S.u.filter(waitingEngineer).every(u=>u.o===null)'));
 F("act('district')");
 assert(q.q('#dlg').innerHTML.includes('data-a=pray4'));
 F("act('pray4')");
 assert.equal(F('prayersAt(arrivalVillages()[0]).length'),5);
 assert(F('prayersAt(arrivalVillages()[0]).every(u=>u.villager)'));
 assert.equal(F('new Set(prayersAt(arrivalVillages()[0]).map(u=>u.o.slot)).size'),5);
 assert(F('S.u.filter(waitingEngineer).length===3&&S.u.filter(waitingEngineer).every(u=>u.o===null)'));
 assert(q.q('#toast').textContent.includes('Assigned to prayer · 5/'));
 // Batch cap, Return, and ongoing faith count remain ordinary operations.
 F("act('pray4')");
 assert(F('prayersAt(arrivalVillages()[0]).length<=prayerLimit(arrivalVillages()[0])'));
 // All eligible local people are now committed, and remaining idle engineers
 // are still locked. A genuine zero-candidate single action must not claim success.
 assert.equal(F('S.u.filter(u=>u.s===0&&u.k==="citizen"&&u.villager&&u.hp>0&&(!u.o||u.o.a==="work")).length'),0);
 F("act('close');choose([S.sc.hq]);act('pray')");
 assert.equal(F('prayersAt(byId.get(S.sc.hq)).length'),0);
 assert(q.q('#toast').textContent.includes('Train a citizen or move one closer'));
 F("choose([arrivalVillages()[0].i]);act('district');act('return4')");const remaining=F('prayersAt(arrivalVillages()[0]).length');
 assert(remaining>=0&&remaining<=4);
 F("act('close');while(S.dialogue?.length)dismissStory()");
 assert(F('!arrivalWorksPending()&&S.sc.worksStarted'));
 assert(F('S.b.filter(b=>["well","mine","barracks"].includes(b.k)).length===3'));
 F("for(let i=0;i<60;i++)tick(.1);save()");
 assert(F('S.u.filter(waitingEngineer).length===0'));
 assert(F('S.faith.n<=prayerLimit(arrivalVillages()[0])'));
 const post=F('prayersAt(arrivalVillages()[0]).length');
 F("choose([arrivalVillages()[0].i]);act('pray')");
 assert.equal(F('prayersAt(arrivalVillages()[0]).length'),post+1,'actual single prayer still assigns after pledge');
 assert.equal(F('new Set(prayersAt(arrivalVillages()[0]).map(u=>u.o.slot)).size'),post+1);
 // Map 2 prayer is unaffected: +4 and return, slots and power capacity formula.
 const z=page(root,{w:390,h:844,touch:true});await z.settle();
 z.E("act('begin2');choose([royalHome().i]);act('pray')");
 assert.equal(z.E('prayersAt(royalHome()).length'),1);
 z.E("assignPrayer(royalHome(),true,4)");
 assert.equal(z.E('prayersAt(royalHome()).length'),5);
 assert.equal(z.E('new Set(prayersAt(royalHome()).map(u=>u.o.slot)).size'),5);
 z.E("assignPrayer(royalHome(),false,4)");assert.equal(z.E('prayersAt(royalHome()).length'),1);
 assert(z.E('faithCap()===60+10*S.faith.n&&faithRate()===.5*S.faith.n'));
 console.log('Prayer: zero eligible before/contact, real saved pending pledge, single and +4 villagers, locks, cap, Return, released commissioning, ordinary Map2 PASS');
})().catch(e=>{console.error(e);process.exit(1)});
