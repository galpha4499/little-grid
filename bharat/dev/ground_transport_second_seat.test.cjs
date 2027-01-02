const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
  const p=page(process.argv[2]||'.',{w,h,touch});await p.settle();const E=p.E;
  for(const kind of ['scout','atgm']){
   const init=E(`(()=>{
    let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
    newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';dlg.open=false;layout();z=1.35;S.calm=1;N(0).autoLv=0;
    const c=byId.get(56),a=byId.get(55),b=byId.get(54);
    if('${kind}'==='atgm'){
     // Test-only legal missile carrier at the scout fixture location,
     // avoiding an overlapping actual unit in the normal hit-test.
     const m=S.u.find(u=>u.s===0&&u.k==='atgm');if(!m)throw Error('Missing existing missile vehicle');
     const [ox,oy]=[m.x,m.y];m.x=m.px=c.x;m.y=m.py=c.y;c.x=c.px=ox;c.y=c.py=oy;rehash();
     choose([m.i]);return {c:m.i,a:a.i,b:b.i}
    }
    look(c.x,c.y);tap((c.x-cx)*z+vw/2,(c.y-4-cy)*z+vh/2,false,false);
    if(sel.length!==1||sel[0]!==c.i)throw Error('Actual map tap failed');
    return {c:c.i,a:a.i,b:b.i}
   })()`);
   const board=()=>p.q('#acts').innerHTML.match(/data-a="(board-scout:\d+:\d+)"/)?.[1];
   const leave=()=>p.q('#acts').innerHTML.match(/data-a="(disembark-scout:\d+:\d+)"/)?.[1];
   const click=action=>{const button={dataset:{a:action},disabled:false};for(const fn of p.st.listeners.click||[])fn({detail:0,target:{closest:()=>button}})};
   const c=init.c;
   const first=board();assert(first);assert(!leave());const firstPara=+first.split(':')[1];
   click(first);assert.equal(E('groundPassengers(byId.get('+c+')).length'),1);assert.equal(leave(),'disembark-scout:'+c+':'+firstPara);
   const second=board();assert(second,'Missing contextual second-seat Board');
   const secondPara=+second.split(':')[1];assert.notEqual(secondPara,firstPara);
   assert.equal(second,E(`(()=>{const q=scoutBoardIntent(units());return 'board-scout:'+q.para.i+':'+q.scout.i})()`));
   assert(E("$('#head').innerHTML.includes('1 Para group aboard')"));
   const one=E('pack()');click(first);assert.equal(E('pack()'),one,'Stale first Board cannot add an existing rider');assert.equal(board(),second);
   // A previously offered action becomes invalid with a different selection.
   E('choose([])');const before=E('pack()');click(second);assert.equal(E('pack()'),before);
   E('choose(['+c+'])');assert.equal(board(),second);assert(leave());
   // Temporarily remove the proposed group from eligibility. A formerly
   // visible exact action must revalidate instead of boarding from a stale ID.
   const invalid=E(`(()=>{const p=byId.get(${secondPara}),old=[p.x,p.y];p.x=p.px=6;p.y=p.py=8;rehash();ui(true);return old})()`);
   const stale=E('pack()');click(second);assert.equal(E('pack()'),stale,'Stale distant second group rejected');
   E(`(()=>{const p=byId.get(${secondPara});p.x=p.px=${invalid[0]};p.y=p.py=${invalid[1]};rehash();ui(true)})()`);
   assert.equal(board(),second);click(second);
   assert.equal(E('groundPassengers(byId.get('+c+')).length'),2);assert(!board());assert(leave());
   assert(E("$('#head').innerHTML.includes('2 Para groups aboard')"));
   const full=E('pack()');click(second);assert.equal(E('pack()'),full,'Full carrier rejects stale Board');
   assert(E('unpack(pack())'));E('choose(['+c+'])');assert(!board());assert(leave());
   click(leave());assert.equal(E('groundPassengers(byId.get('+c+')).length'),1);
   E('choose(['+c+'])');assert(leave());click(leave());assert.equal(E('groundPassengers(byId.get('+c+')).length'),0);
   console.log(w+'x'+h,kind,'first/second real contextual presses; stale exact action, full/partial and reload PASS')
  }
 }
})().catch(e=>{console.error(e);process.exit(1)})
