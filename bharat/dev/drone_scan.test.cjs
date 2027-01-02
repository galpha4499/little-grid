const assert=require('node:assert/strict'),page=require('./page_stub.cjs'),fs=require('node:fs');
(async()=>{
 for(const [w,h] of [[390,844],[1366,768]]){
  const p=page(process.argv[2]||'.',{w,h,touch:w<500});await p.settle();
  const E=p.E;
  for(const m of [1,2]){
   E(`newGame(0,1,0,${m},true);while(S.dialogue?.length)dismissStory();started=true;paused=false;dlg.open&&dlg.close();menuPage='';mode=null;boxMode=false;powerGod=-1;choose([cities(0).find(expeditionHQ).i]);ui(true)`);
   const proof=E(`(()=>{
    const b=cities(0).find(expeditionHQ),unchanged=()=>{const q=JSON.parse(pack());delete q.sc.droneScan;return JSON.stringify(q)};
    const snapshot=()=>JSON.stringify([Array.from(seen),Array.from(vis),unchanged()]);
    if(S.sc.map===1){
      S.sc.secured[0]=0;ui(true);
      if($('#acts').innerHTML.includes('Launch drone'))throw Error('Early action visible');
      const before=snapshot();act('droneScan:'+b.i);if(S.sc.droneScan||snapshot()!==before)throw Error('Early action mutated state');
      // Explicit test staging of the existing completed village rebuild flags.
      S.sc.secured[0]=1;S.sc.worksPending=1;S.sc.worksStarted=0;ui(true);
      if($('#acts').innerHTML.includes('Launch drone'))throw Error('Rebuild still pending');
      S.sc.worksStarted=1;S.sc.worksPending=0;ui(true)
    }
    if(!$('#acts').innerHTML.includes('Launch drone'))throw Error('Missing contextual fort control '+JSON.stringify({s:S.sc,b:[b.i,b.k,b.s,b.hp,b.done,b.as],sel,eligible:droneScanEligible(b),paused,menuPage,html:$('#acts').innerHTML.slice(0,200)}));
    // Actual HQ action; art already loaded in the usual atlas.
    if(!ART.space)throw Error('Existing satellite atlas missing');
    // Test-only placement of two existing hostile soldiers within a live sector.
    // The other map/story sectors remain out of scope.
    const foes=S.u.filter(v=>v.s===1&&v.hp>0&&armed(v.k)&&!civ(v.k)).slice(0,2);
    while(foes.length<2)foes.push(spawn(1,'uspear',230+foes.length*8,1000));
    for(let i=0;i<foes.length;i++){const v=foes[i],a=snap(4,230+i*8,1000);v.x=v.px=a[0];v.y=v.py=a[1]}
    // Additional staged future-wave pair in northern excluded region.
    spawn(1,'uspear',600,340);spawn(1,'uspear',610,342);
    rehash();const pre=snapshot(),cam=[cx,cy,z],oldTick=S.t;
    paused=true;act('droneScan:'+b.i);if(S.sc.droneScan)throw Error('Paused launch started');
    paused=false;act('droneScan:'+b.i);
    const n=S.sc.droneScan;
    if(!n||n.at!==oldTick||n.map!==droneScanMap()||!n.sectors.length||n.sectors.length>5||n.sectors.some(q=>q.length!==2||q.some(v=>!Number.isInteger(v))))throw Error('Missing coarse snapshot');
    if(n.sectors.some(q=>q[1]===2))throw Error('Revealed excluded northern sector');
    if(pre!==snapshot()||JSON.stringify(cam)!==JSON.stringify([cx,cy,z]))throw Error('Changed visibility, orders, resources, save state or camera');
    // Mock only the minimap context operations, verify actual coarse snapshot render.
    const marks=[],g={save(){},restore(){},fillRect(...q){marks.push(q)},set globalAlpha(v){},set fillStyle(v){}};
    drawDroneScanPings(g);
    if(marks.length!==n.sectors.length||marks.some(v=>v[2]!==3||v[3]!==3))throw Error('Wrong minimap points');
    const keep=JSON.stringify(n);act('droneScan:'+b.i);if(JSON.stringify(S.sc.droneScan)!==keep)throw Error('Cooldown duplicate');
    const packed=pack();if(!unpack(packed)||JSON.stringify(S.sc.droneScan)!==keep)throw Error('Scan state not durable');
    marks.length=0;S.t=oldTick+18;drawDroneScanPings(g);if(marks.length)throw Error('Expired minimap points');
    S.t=oldTick+75;
    return {map:droneScanMap(),cooldown:droneScanRemaining(),sectorCount:n.sectors.length}
   })()`);
   assert.equal(proof.cooldown,0);console.log(w,h,proof)
  }
 }
})().catch(e=>{console.error(e);process.exit(1)})
