const page=require('./page_stub.cjs'),assert=require('node:assert/strict');
// Executable against the whole game entry with stand-in DOM, through the same
// delegated button event as Chrome. No real browser or physical device claim.
(async()=>{
 const issues=[];
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
  const p=page(process.argv[2]||'.',{w,h,touch});await p.settle();const E=p.E;
  for(const kind of ['scout','atgm']){
   const init=E(`(()=>{
    let seed=1337;Math.random=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
    newGame(0,1,0,2,true);while(S.dialogue?.length)dismissStory();started=true;paused=false;sel=[];mode=null;boxMode=false;menuPage='';dlg.open=false;layout();z=1.35;S.calm=1;N(0).autoLv=0;
    const c=byId.get(56);
    let carrier=c;
    if('${kind}'==='atgm'){
     // Fixture only: stage the existing missile transport at the legal scout site.
     const m=S.u.find(u=>u.s===0&&u.k==='atgm'),[ox,oy]=[m.x,m.y];
     m.x=m.px=c.x;m.y=m.py=c.y;c.x=c.px=ox;c.y=c.py=oy;rehash();carrier=m;
    }
    choose([carrier.i]);ui(true);return {c:carrier.i,a:55,b:54,other:57};
   })()`);
   const {c,a,b,other}=init;
   const board=()=>p.q('#acts').innerHTML.match(/data-a="(board-scout:\d+:\d+)"/)?.[1];
   const leave=()=>p.q('#acts').innerHTML.match(/data-a="(disembark-scout:\d+:\d+)"/)?.[1];
   const click=action=>{const button={dataset:{a:action},disabled:false};for(const fn of p.st.listeners.click||[])fn({detail:0,target:{closest:()=>button}})};
   const action=(id,carrier=c)=>'board-scout:'+id+':'+carrier;
   const state=()=>JSON.stringify([E('pack()'),E('sel.slice()')]);
   const selection=/Transport selection changed · select the unit again/i;
   const moved=/Bring the Para group closer to the vehicle/i;
   const full=/Vehicle full · disembark a group first/i;
   const already=/This Para group is already aboard/i;
   const reject=(why,act,re)=>{
    const before=state();p.q('#toast').textContent='';p.q('#toast').hidden=true;
    click(act);assert(state()===before,why+' changed game or selection');
    const msg=p.q('#toast').textContent;
    if(p.q('#toast').hidden||!re.test(msg))issues.push(`${w}x${h} ${kind} ${why}: ${JSON.stringify(msg)}`);
   };
   const first=board();assert(first);
   const id1=+first.split(':')[1],id2=id1===a?b:a;
   assert.equal(E(`scoutBoardReason(byId.get(${id2}),byId.get(${c}))`),'','Alternative pair really eligible');
   reject('wrong eligible Para',action(id2),selection);
   reject('wrong carrier ID',action(id1,other),selection);
   click(first);assert.equal(E(`groundPassengers(byId.get(${c})).length`),1);
   const second=board(),exit=leave();assert.equal(second,action(id2));assert(exit);
   reject('already aboard',first,already);
   E('choose(['+other+'])'); reject('changed to different carrier',second,selection);
   E('choose([])'); reject('changed to empty selection',second,selection);
   E('choose(['+other+','+c+'])');reject('changed to multiple selection',second,selection);
   E('choose(['+c+'])');
   const old=E(`(()=>{const q=byId.get(${id2}),o=[q.x,q.y],d=byId.get(${other});q.x=q.px=d.x;q.y=q.py=d.y;rehash();ui(true);return o})()`);
   assert(!board(),'Distant second action not offered');
   assert(E(`scoutTransportGround(byId.get(${id2}))&&gap(byId.get(${id2}),byId.get(${c}))>SCOUT_BOARD_NEAR`),'Moved group is grounded yet out of range');
   reject('second moved away (not first rider)',second,moved);
   E(`(()=>{const q=byId.get(${id2});q.x=q.px=${old[0]};q.y=q.py=${old[1]};rehash();ui(true)})()`);
   assert.equal(board(),second);click(second);
   assert.equal(E(`groundPassengers(byId.get(${c})).length`),2);
   assert(!board());assert(leave());
   reject('stale second now aboard/full',second,/Vehicle full · disembark a group first|This Para group is already aboard/i);
   const third=E(`S.u.find(q=>q.k==='para'&&q.s===0&&q.i!==${id1}&&q.i!==${id2}).i`);
   reject('third against full carrier',action(third),full);
   const fullExit=leave(); E('choose(['+other+'])');reject('stale Disembark selected other',fullExit,selection);
   E('choose(['+c+'])');click(leave());
   assert.equal(E(`groundPassengers(byId.get(${c})).length`),1);
   E('choose(['+c+'])');reject('stale exact released rider',fullExit,/This group is no longer aboard/i);
   assert(leave());click(leave());assert.equal(E(`groundPassengers(byId.get(${c})).length`),0);
   console.log(w+'x'+h,kind,'exact valid actions and rejected-state identity verified');
  }
 }
 if(issues.length){console.error(issues.join('\n'));process.exitCode=1}
})().catch(e=>{console.error(e);process.exit(1)})
