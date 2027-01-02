// Actual controller and real async <dialog> close semantics, not DOM layout.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'../..'),KEY='akhandBharat711.world.v1';
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1363,936,false]]){
  for(const destination of ['begin','begin2']){
   const p=require('./page_stub.cjs')(root,{w,h,touch});await p.settle();
   const E=p.E,d=p.q('#dlg'),queued=[];
   d.close=function(){if(this.open){this.open=false;queued.push(()=>this.fire('close'))}};
   const flush=()=>{while(queued.length)queued.shift()()};
   // Actual menu sequence from Map1 Normal, initial narration dismissed.
   E("act('diff:1');act('begin');act('historycontinue')");flush();
   E("while(openingLocked())act('storynext');act('army');act('menu');act('new');act('diff:2')");
   E("act('"+destination+"')");
   assert.equal(d.dataset.k,'replace-campaign');assert(d.open);assert(E('paused'));
   assert.equal(d.dataset.replaceTarget,destination);
   const old=p.st.store.get(KEY),before=E('pack()');
   // A stale confirmation for the wrong map is never accepted.
   E("act('confirmbegin:"+(destination==='begin'?'begin2':'begin')+"')");
   assert.equal(E('pack()'),before);assert.equal(p.st.store.get(KEY),old);assert(d.open);
   const put=p.g.localStorage.setItem;let writes=0;
   p.g.localStorage.setItem=(k,v)=>{if(k===KEY)writes++;put(k,v)};
   E("act('confirmbegin:"+destination+"')");
   assert(E('started&&!paused'));assert(!d.open);assert.equal(queued.length,1);
   assert.equal(E('S.diff'),2);assert.equal(E('S.sc?.map===1?1:2'),destination==='begin'?1:2);
   assert.equal(writes,1);assert.equal(p.st.store.get(KEY),E('pack()'));
   const raw=p.st.store.get(KEY),fresh=E('pack()');
   // Replaying the old button before the real queued close event reproduced
   // the original modal reopening and an additional pause on both maps.
   E("act('confirmbegin:"+destination+"')");
   assert(!d.open,'Duplicate closed action must not reopen confirmation');
   assert(!E('paused'),'Duplicate action must not pause the newly started world');
   assert.equal(writes,1);assert.equal(p.st.store.get(KEY),raw);assert.equal(E('pack()'),fresh);
   flush();
   assert(!d.open);assert.equal(d.dataset.k,'');assert(!E('paused'));
   E("act('confirmbegin:"+destination+"')");assert(!d.open);assert.equal(writes,1);
   if(destination==='begin')E("while(openingLocked())act('storynext')");
   // If a genuinely new menu opens before an older real close event, do
   // not clear its identity or resume simulation behind that new dialog.
   E("act('menu');act('resume')");assert.equal(queued.length,1);E("act('menu')");
   assert(d.open&&E('paused'));assert.equal(d.dataset.k,'menu');flush();
   assert(d.open&&E('paused'));assert.equal(d.dataset.k,'menu');
   E("act('resume')");flush();assert(!d.open&&!E('paused'));
   console.log(w+'x'+h+' -> '+destination+': wrong/duplicate old confirm, exactly one durable start, delayed close and genuine reopened menu PASS');
  }
 }
 const patch=fs.readFileSync(path.join(root,'bharat/dev/patch.py'),'utf8');assert(patch.includes("run_path('bharat/dev/confirmed_reset_modal.py')['apply_confirmed_reset_modal']"));
 process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
