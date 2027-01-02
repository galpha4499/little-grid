// Deterministic page-stub regression: RAF timestamp predates the final Continue
// handler's performance.now after an expensive task. Not a browser timing claim.
const assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../..');
(async()=>{
 for(const [w,h,touch] of [[390,844,true],[1366,768,false]]){
  const p=require('./page_stub.cjs')(root,{w,h,touch,dpr:1});await p.settle();const E=p.E;
  E('act("begin")');
  if(E('dlg.open&&dlg.dataset.k==="history-opening"'))E('act("historycontinue")');
  assert(E('openingLocked()'),'actual opening must hold simulation');
  for(let n=0;n<8&&E('S.sc.opening>1');n++)E('act("storynext")');
  assert.equal(E('S.sc.opening'),1);
  // A queued frame receives a begin-frame timestamp; the real Continue
  // handler samples performance.now after a long task. New clock isn't stale.
  const oldStamp=p.st.now; p.st.now+=850;
  E('act("storynext")');
  assert(!E('openingLocked()')&&!E('paused'));assert.equal(E('last'),p.st.now);assert.equal(E('acc'),0);
  E('let auditF=null;const auditDraw=draw;draw=function(f){auditF=f;return auditDraw(f)}');
  const initialT=E('S.t'),initialLast=E('last');
  E('frame('+oldStamp+')');
  const stale={acc:E('acc'),f:E('auditF'),last:E('last'),tick:E('S.t')-initialT};
  let tickDelay=null,frames=[];
  for(let i=0;i<80;i++){
   p.st.now+=16.667;E('frame('+p.st.now+')');
   const q={acc:E('acc'),f:E('auditF'),tick:E('S.t')-initialT};frames.push(q);
   if(q.tick>0){tickDelay=(i+1)*16.667;break}
  }
  console.log(JSON.stringify({w,h,initialLast,oldStamp,stale,firstTickDelayMs:tickDelay,firstNormal:frames[0],lastNormal:frames.at(-1)}));
  assert.equal(stale.tick,0,'stale RAF must not advance simulation');
  assert(stale.acc>=0&&stale.f>=0&&stale.f<=1,'stale RAF must not create negative accumulator/interpolation');
  assert(stale.last>=initialLast,'clock must not regress');
  assert(frames.every(q=>q.acc>=0&&q.f>=0&&q.f<=1),'following RAF must remain finite non-negative');
  assert(tickDelay!==null&&tickDelay<=120,'first normal tick within ordinary 100ms step, not old timestamp debt');
 }
})().catch(e=>{console.error(e);process.exit(1)});
