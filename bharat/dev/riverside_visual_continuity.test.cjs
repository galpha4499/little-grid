// Actual grounded ordinary Para contact and explicit Secure village; no
// fabricated city, terrain, roster, resource or ownership fixtures.
const page=require('./page_stub.cjs'),assert=require('node:assert/strict'),fs=require('fs');
;(async()=>{
 const root=process.argv[2]||'.',h=fs.readFileSync(root+'/bharat/index.html','utf8');
 assert(h.includes('BHARAT_RIVERSIDE_VISUAL_CONTINUITY_V1')&&h.includes('BHARAT_RIVERSIDE_LIBERATION_V1'));
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  const p=page(root,{w,h,touch:w!==1366});await p.settle();const E=p.E;
  E(`let seedArt=1337;Math.random=()=>{seedArt=(seedArt*1664525+1013904223)>>>0;return seedArt/4294967296};
    newGame(0,1,0,2,true);started=true;paused=false;sel=[];mode=null;dlg.open=false;layout();while(S.dialogue?.length)dismissStory();
    globalThis.testPara=S.u.find(u=>u.s===0&&u.k==='para');send([testPara],590,910,'move');
    function artCanSecure(){return typeof riversideIntent==='function'?riversideIntent([testPara]):riversideVisible()&&!riversideReason(testPara)}
    for(let i=0;i<600&&!artCanSecure();i++){tick(.1);while(S.dialogue?.length)dismissStory()}
    choose([testPara.i]);z=1.7;look(590,875);fog();paintFog();ui(true)`);
  assert(E('artCanSecure()'));
  const inspect=`(()=>{const before=pack(),siteCount=S.b.length,core=villageCore,goods=marketCourtyardGoods,past=drawPastCity,oldText=x.fillText,home=drawHome;
    let coreCalls=[],cityCalls=[],goodsCalls=0,labels=[],homes=[];
    villageCore=function(g,a,b,k,tier){if(a===590&&b===875)coreCalls.push([k,tier??0]);return core(g,a,b,k,tier)};
    drawPastCity=function(b){if(b.x===590&&b.y===875)cityCalls.push(b.i);return past(b)};
    marketCourtyardGoods=function(){goodsCalls++;return goods()};
    x.fillText=function(t,...a){if(String(t).startsWith('Riverside village'))labels.push(t);return oldText.call(x,t,...a)};
    drawHome=function(o){homes.push([o.a,o.b]);return home(o)};
    try{draw(1)}finally{villageCore=core;marketCourtyardGoods=goods;drawPastCity=past;x.fillText=oldText;drawHome=home}
    const id=S.sc.riversideLiberated,v=byId.get(id),blocks=v?district(v).blocks:[],realHomes=blocks.filter(o=>homes.some(([a,b])=>a===o.a&&b===o.b)).length;
    const homeDraws=blocks.reduce((s,o)=>s+homes.filter(([a,b])=>a===o.a&&b===o.b).length,0);
    return JSON.stringify({coreCalls,cityCalls,goodsCalls,labels,realHomes,homeDraws,homes:blocks.length,exact:before===pack()&&siteCount===S.b.length,id,side:v?.s})
  })()`;
  let before=JSON.parse(E(inspect));assert.deepEqual(before.coreCalls,[[.95,0]],'One original decorative core');assert.equal(before.cityCalls.length,0);assert.equal(before.goodsCalls,0);assert.equal(before.labels.length,1);assert(before.exact);
  E("act(typeof riversideIntent==='function'?'secure-riverside':'liberate-riverside:'+testPara.i);fog();paintFog()");
  assert(E(`(()=>{const b=byId.get(S.sc.riversideLiberated);return b?.s===0&&b.x===590&&b.y===875&&riversideVillageArt(b)})()`),'Actual liberated city same centre');
  let after=JSON.parse(E(inspect));assert.deepEqual(after.coreCalls,[[.95,0]],'Exactly same one compact central core, no duplicated pseudo village');assert.deepEqual(after.cityCalls,[after.id]);
  assert.equal(after.goodsCalls,1,'One existing reopened market decorative stamp only on true allied city');assert.deepEqual(after.labels,['Riverside village']);assert(after.exact);
  assert(after.homes>0&&after.realHomes===after.homeDraws&&after.realHomes>0,'Actual visible district homes drawn once, not duplicated');
  E("const villageRaw=pack();if(!unpack(villageRaw))throw Error('reload');fog();paintFog()");
  const reload=JSON.parse(E(inspect));assert.deepEqual(reload.coreCalls,after.coreCalls);assert.deepEqual(reload.cityCalls,after.cityCalls);assert.equal(reload.goodsCalls,1);assert(reload.exact);
  assert(E(`(()=>{const v=byId.get(S.sc.riversideLiberated);capture(v,1);return v.s===0&&riversideVillageArt(v)})()`),'Existing protected noncombatant remains genuinely allied');
  E('newGame(0,1,0,1);started=true;S.reveal=1;layout()');
  assert(E("arrivalVillages().every(v=>!riversideVillageArt(v))"),'Original required Map1 villages unaffected');
  assert(!p.st.bad.length,'No invalid draw call');
 }
 console.log('Riverside visual continuity: actual grounded contact/explicit secure, exact one existing compact core before and after, real city/real homes, one existing market stamp, durable reload and original Map1 across 3 viewports PASS');
})().catch(e=>{console.error(e);process.exit(1)});
