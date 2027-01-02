// Actual full-page campaign actions. This DOM fixture verifies UI labels and
// saved identity, not browser layout; the accompanying browser test checks layout.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const page=require('./page_stub.cjs');
const root=process.argv[2]||'.';
const initial='Para (Special Forces)',compact='Para (SF)';
const KEY='akhandBharat711.world.v1';
(async()=>{
 for(const [w,h] of [[390,844],[844,390],[1366,768]]){
  for(const map of [1,2]){
   const p=page(root,{w,h,touch:w<960}),E=p.E,dlg=p.q('#dlg');
   await p.settle();
   assert(dlg.innerHTML.includes(initial),'New campaign introduction uses full designation');
   E("act('"+(map===1?'begin':'begin2')+"');act('historycontinue')");
   E("while(openingLocked())dismissStory();");
   E("S.dialogue=[];paused=false;ui(true)");
   assert.equal(E('U.para[0]'),'Paras','Canonical simulation name/ID stays unchanged');
   assert.equal(E("campaignUnitLabel('para')"),compact);
   assert.equal(E("campaignUnitLabel('para',true)"),initial);
   for(const k of ['scout','truck','heli','atgm','citizen'])assert.equal(E("campaignUnitLabel('"+k+"')"),E("U['"+k+"'][0]"),'Other units stay clear and unchanged');
   const pId=E("S.u.find(u=>u.s===0&&u.k==='para'&&!u.leader).i"),sId=E("S.u.find(u=>u.s===0&&u.k==='scout').i"),lead=E("S.u.find(u=>u.s===0&&u.k==='para'&&u.leader)?.i||0");
   E('choose(['+pId+'])');assert(p.q('#head').innerHTML.includes('<strong>'+compact+'</strong>'));
   if(lead){E('choose(['+lead+'])');assert(p.q('#head').innerHTML.includes(E('byId.get('+lead+').leader')),'Named Meghnadh squad retained');}
   E('choose(['+pId+','+sId+'])');assert(p.q('#acts').innerHTML.includes('aria-label="Select '+initial+'"'));assert(p.q('#acts').innerHTML.includes('</canvas>'+compact));
   // Real paid training action: use existing barracks, no changed cost or ID.
   E('S.dialogue=[]; Object.keys(N(0).res).forEach(k=>N(0).res[k]=10000);');
   // Map 1's barracks is built only after the first village. Stage its existing
   // post-rebuild building in this UI fixture; the full campaign suite tests construction.
   if(map===1)E("S.sc.secured[0]=1;S.sc.worksPending=0;arrivalStartWorks();for(const b of mine(0,'barracks'))b.done=1;");
   const bId=E("built(0,'barracks')[0]?.i||0");
   assert(bId,'Campaign has its existing barracks at training milestone');
   E('choose(['+bId+'])');
   const acts=p.q('#acts').innerHTML;
   assert(acts.includes('data-a="q:u:para" aria-label="Train '+initial+'" title="Train '+initial+'"'));
   assert(acts.includes('</canvas>'+compact));
   const trainingCost=JSON.parse(E("JSON.stringify(cost(0,'u','para'))"));
   const before=JSON.parse(E("JSON.stringify(N(0).res)"));
   E("act('q:u:para')");
   assert.equal(E('byId.get('+bId+').q[0].k'),'para','Paid training uses unchanged action/ID');
   for(const k in trainingCost)assert.equal(E("N(0).res['"+k+"']"),before[k]-trainingCost[k]);
   assert(p.q('#acts').innerHTML.includes('aria-label="Cancel '+compact+'"'));
   assert(p.q('#head').innerHTML.includes('Queue 1/6 · '+compact));
   E('help()');assert(dlg.innerHTML.includes('<h3>'+initial+'</h3>'));
   assert(dlg.innerHTML.includes(compact+' squads'));
   E("dlg.close(); paused=false;save()");
   const pack=JSON.parse(p.st.store.get(KEY));
   assert(pack.u.some(u=>u.k==='para'),'Saved units retain para ID');
   assert(!JSON.stringify(pack).includes(initial)&&!JSON.stringify(pack).includes(compact),'Display strings do not enter save data');
   const q=page(root,{w,h,touch:w<960,store:new Map(p.st.store)});await q.settle();q.E("act('resume')");q.E('choose(['+bId+'])');
   assert(q.q('#head').innerHTML.includes('Queue 1/6 · '+compact));
   assert.equal(q.E('byId.get('+bId+').q[0].k'),'para');
   q.E('choose(['+pId+'])');assert(q.q('#head').innerHTML.includes('<strong>'+compact+'</strong>'));
   for(const flag of ['test','prac']){
    q.E('S.'+flag+'=1');assert.equal(q.E("campaignUnitLabel('para')"),'Paras');
    assert.equal(q.E("campaignUnitLabel('para',true)"),'Paras');q.E('help()');assert(!q.q('#dlg').innerHTML.includes(initial),'Legacy help retains its old name');q.E('dlg.close();delete S.'+flag);
   }
   console.log('Map '+map+' '+w+'×'+h+': title/help, compact unit card, named leader, mixed selector, paid training and queue, durable reload/legacy modes PASS');
  }
 }
})().catch(e=>{console.error(e);process.exit(1)});
