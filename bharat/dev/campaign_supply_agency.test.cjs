// Real campaign simulation + actual resource tap/controller through full-page DOM model.
// No physical device/layout claim. The rate forecast shares the current burn sum.
const page=require('./page_stub.cjs');
const assert=require('node:assert/strict'),root=process.argv[2]||'.';
const round=n=>Math.round(n);
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]])for(const map of [1,2]){
  const p=page(root,{w,h,touch:w<960}),E=p.E;await p.settle();
  E("act('"+(map===1?'begin':'begin2')+"');act('historycontinue');while(openingLocked())dismissStory();started=true;paused=false;S.dialogue=[];S.calm=1;N(0).auto=0");
  E("const sample=S.u.filter(u=>!u.s&&u.k==='scout').slice(0,2);for(const u of sample){const [x,y]=snap(4,u.x+80,u.y-30);send([u],x,y,'move')}");
  for(let i=0;i<30&&!E("sample.some(u=>u.mv)");i++)E('tick(.1)');
  assert(E("sample.some(u=>u.mv)"),'At least one existing scout actually moves');
  if(map===2){
   E("const testHeli63=S.u.find(u=>u.s===0&&u.k==='heli');send([testHeli63],testHeli63.x+75,testHeli63.y+60,'move');");
   for(let i=0;i<30&&!E("testHeli63.mv");i++)E('tick(.1)');
   assert(E('testHeli63.mv'),'Actual helicopter moving on Map2');
  }
  const independent=E("S.u.reduce((v,u)=>v+(!u.s&&(u.mv||u.show>0)?SCEN.fuel[cls(u.k)]||0:0),0)");
  assert(independent>0,'Actual activity draws oil');
  assert.equal(E("currentVehicleFuelUse()"),independent,'Same activity-based fuel sum');
  const supply=E('N(0).rate.oil'),draw=30*independent,net=round(supply-draw);
  const before=E('pack()');
  E("act('res:oil')");
  assert.equal(E('pack()'),before,'Oil inspection is read-only');
  const msg=p.q('#toast').textContent;
  assert(msg.includes('Oil/30s now: +'+round(supply)+' in · ~'+round(draw)+' used · ~'+(net>=0?'+':'')+net+' net'),msg);
  // Direct existing one-second burn mirrors the independent observed movement demand.
  const oil=E('N(0).res.oil');
  E('burn()');assert(Math.abs(E('N(0).res.oil')-Math.max(0,oil-independent))<1e-8);
  // On reload labels derive from current simulated state, rather than saved estimates.
  E('save()');const q=page(root,{w,h,touch:w<960,store:new Map(p.st.store)});await q.settle();q.E("act('resume')");
  q.E("act('res:oil')");assert(q.q('#toast').textContent.includes('Oil/30s now:'));
  // Low-stock supply advice is still available; the exact selected resource
  // diagnostic takes precedence over unrelated mission messages.
  q.E("N(0).res.oil=0;act('res:oil')");
  if(map===2){const supplyAdvice=q.E("campaignSupplyAdvice('oil')?.[0]||''");assert(supplyAdvice);assert(q.q('#toast').textContent.includes(supplyAdvice));}
  for(const flag of ['test','prac']){
   q.E('S.'+flag+"=1;act('res:oil')");assert(q.q('#toast').textContent.includes('every 30s'));assert(!q.q('#toast').textContent.includes('used'));
   q.E('delete S.'+flag);
  }
  console.log('Map '+map+' '+w+'x'+h+' actual movement draw '+independent.toFixed(2)+'/s, production '+supply+'/30s, oil tap nonmutating, true burn, save/legacy PASS');
 }

 // Actual complete initial defence at seed 1337, existing rebuilding sequence.
 const p=page(root,{w:390,h:844,touch:true}),E=p.E;await p.settle();
 E("act('begin');act('historycontinue');while(openingLocked())dismissStory();let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};newGame(0,1,0,1);while(openingLocked())dismissStory();const testV63=arrivalVillages()[0],testA63=S.u.filter(u=>u.s===0&&!ANCIENT.has(u.k)&&!civ(u.k)&&armed(u.k)&&u.hp>0);send(testA63,testV63.x+20,testV63.y+45,'attack')");
 E("for(let i=0;i<1400&&!S.sc.secured[0];i++)tick(.1)");
 assert(E('S.sc.secured[0]'),'Actual first defence completed');
 const secured=E('S.t');
 E("while(arrivalWorksPending()&&S.dialogue?.length)dismissStory()");
 let bId=E("mine(0,'barracks')[0].i"),uId=E("S.u.find(u=>u.s===0&&u.o?.a==='build'&&u.o.id==="+bId+").i");
 // Player takes the sole commissioned engineer away deliberately; allow other
 // workers to finish the real mine and well under ordinary engine ticks.
 E("N(0).auto=0;give(byId.get("+uId+"),null)");
 E("for(let i=0;i<1400&&(!arrivalResourceReady('well')||!arrivalResourceReady('mine'));i++)tick(.1)");
 assert(E("arrivalResourceReady('well')&&arrivalResourceReady('mine')&&!arrivalResourceReady('barracks')"));
 const stuckTime=E('S.t'),pending=E('pack()'),message=E("campaignSupplyAdvice()[0]");
 assert(message.includes('unfinished · select an engineer'));assert(E("campaignSupplyAdvice()[1]")==='see:'+bId);
 assert(E("campaignAdvice()[0]").includes(message),'Existing visible objective directs a novice to stalled work');
 assert.equal(E('pack()'),pending);
 E("unpack("+JSON.stringify(pending)+")");assert.equal(E("campaignSupplyAdvice()[0]"),message);
 E("ui(true);act('tips')");
 // Existing act('tips') only focuses the site, preserving explicit orders.
 assert(E("Math.abs(cx-byId.get("+bId+").x)<35"));
 E("choose(["+uId+"]);look(byId.get("+bId+").x,byId.get("+bId+").y);const B0=byId.get("+bId+");tap((B0.x-cx)*z+vw/2,(B0.y-cy)*z+vh/2,false,false)");
 assert.equal(E("byId.get("+uId+").o?.a"),'build');
 assert.equal(E("byId.get("+uId+").o?.id"),bId);
 assert(E("campaignSupplyAdvice()[0]").includes('let the crew finish'));
 E("for(let i=0;i<1400&&!S.sc.resourceTime;i++)tick(.1)");
 assert(E("arrivalResourcesReady()&&S.sc.resourceTime"),'Real construction resumes and original milestone unlocks');
 assert.equal(E("S.u.filter(u=>u.s===0&&u.k==='heli').length"),1,'Existing reward exactly once');
 assert(Math.abs(E('S.sc.next-S.t')-35)<1,'Original 35s commitment unchanged');
 console.log('Actual first defence '+secured.toFixed(1)+'s; stopped barracks at '+stuckTime.toFixed(1)+'s, advice→actual reassign→milestone '+E('S.t').toFixed(1)+'s, reload, single reward/35s gate PASS');
})().catch(e=>{console.error(e);process.exit(1)});
