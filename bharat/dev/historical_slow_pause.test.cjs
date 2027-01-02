// Actual rendering functions extracted, synthetic slow visual route only.
// No simulation-state mutations, new geometry or packed sprite changes.
const fs=require('node:fs'),assert=require('node:assert/strict');const h=fs.readFileSync(process.argv[2]||'bharat/index.html','utf8');
function cut(a,b){const i=h.indexOf(a),j=h.indexOf(b,i);assert(i>=0&&j>i,a);return h.slice(i,j)}
const easing=cut('const eased=new WeakMap()','// BHARAT_PLAGUE_ON_DEMAND_V1');
const historical=cut('const HIST_STRIDE=','function drawFallenPast');
const people=cut('function drawPeople(u,a,b,f,citizen){','function vehicleAngle(');
const pastSteps=cut('const pastSteps=new WeakMap()','function mountedPositions(');
new Function('assert','pauseOnly',`
 const D=Math.floor,TAU=Math.PI*2,YK=1.3,SOLDIER=.65,min=Math.min,max=Math.max,clamp=(v,a,b)=>max(a,min(b,v)),x={};
 const faceStep=(from,to,limit)=>from+clamp(Math.atan2(Math.sin(to-from),Math.cos(to-from)),-limit,limit);
 const formation=[[0,8],[-4.5,-1],[5,-2],[-8,-12],[9,-11]],squadPositions=(u,a,b,line)=>formation.map(([dx,dy],j)=>({j,x:a+(Math.cos(line)*dx+Math.sin(line)*dy)*1.3*SOLDIER,y:b+.574*(Math.sin(line)*dx-Math.cos(line)*dy)*1.3*SOLDIER})).sort((p,q)=>p.y-q.y||p.j-q.j);
 const PAST=Object.fromEntries(['sspear','sbow','uspear','ubow','surya','parimal','village1','village2'].map(k=>[k,{i:[{}],r:{idle:[0,2],walk:[2,8],attack:[10,6]}}]));
 const VIPS=['surya','parimal'],ART={artisan:{},armoured:{}},poses=new WeakMap(),workerGroup=[[0,0,0],[-3,1,1],[3,1,2]];
 const speedOf=()=>1,U={troops:[0,0,0,0,0,0,0,0,3]},byId=new Map(),vehicleAngle=u=>u.a,drawPeriodIdle=()=>{},drawPeriodWorker=()=>{};
 let wall=0,paused=false,S={t:0,sc:{}};const performance={now:()=>wall};
 const calls=[],pastFrame=(...a)=>calls.push(a),drawHistoricalMotionOld=()=>{};
 `+easing+pastSteps+historical+people+`
 // 60/120/240 Hz equivalent visual steps narrower than the old .018
 // threshold. True rendered travel must advance every member's gait.
 if(!pauseOnly)for(const hz of [60,120,240])for(const k of ['sspear','uspear','sbow','ubow']){
  const u={k,i:13,s:0,mv:1,a:Math.PI/2};
  const original=JSON.stringify(u);calls.length=0;
  drawHistoricalFootMotion(u,25,25,u.a,0,9);
  const p=historicalFootMotion.get(u),initial=p.members[0].phase;
  for(let i=1;i<=hz*4;i++)drawHistoricalFootMotion(u,25+.5*i/hz,25,u.a,i/hz,9);
  const stride=HIST_STRIDE[k];
  assert(Math.abs(p.members[0].phase-(initial+2/stride)%1)<1e-6,'Slow motion lost distance at '+hz+'Hz '+k);
  assert(calls.slice(-5).every(a=>a[3]==='walk'),'Slow walkers froze idle');
  assert(p.members.every(m=>m.moving),'A member lost its gait at high refresh');
  const t=p.members[0].phase;drawHistoricalFootMotion(u,27,25,u.a,4,9);assert.equal(p.members[0].phase,t);
  assert.equal(JSON.stringify(u),original,'Rendering changed unit state')
 }
 for(const k of ['sspear','sbow','surya','parimal','citizen']){
  const u={k,i:21,s:0,mv:1,villager:k==='citizen'?1:0,a:Math.PI/2,px:0,py:0,x:1,y:0};
  const pick=f=>{
   const e=ease_(u,u.px+(u.x-u.px)*f,u.py+(u.y-u.py)*f);calls.length=0;
   if(k==='citizen')drawPeople(u,e.x,e.y,f,true);else drawPast(u,e.x,e.y,f);
   return {x:e.x,y:e.y,yaw:e.yaw,frames:calls.map(c=>c.slice(1))}
  };
  paused=false;wall=1000;S.t=10;
  pick(.2);wall+=16;pick(.4);wall+=16;const before=pick(.7);
  const state=JSON.stringify(u);
  paused=true;
  // Pan / pinch may redraw the same world thousands of milliseconds later.
  for(let i=0;i<5;i++){
   wall+=150;
   const after=pick(1);
   assert.equal(after.x,before.x,'Historical anchor glides while paused '+k);
   assert.equal(after.y,before.y);assert.equal(after.yaw,before.yaw);
   assert.deepEqual(after.frames,before.frames,'Paused foot phase reset '+k)
  }
  assert.equal(JSON.stringify(u),state);
  paused=false;wall+=16;S.t+=.1;u.px=u.x;u.x+=.1;let after=pick(.1);
  assert(after.x>=before.x&&after.x<=u.x,'Resume jumps');
  assert(after.x-before.x<.25,'Paused time accumulated');
 }
 // Ordinary modern figures and vehicles have precisely their old easing.
 const other={k:'para',i:2,a:0};paused=true;wall=1000;ease_(other,0,0);wall+=16;
 assert(ease_(other,1,0).x>0,'Changed nonhistorical easing');
 console.log('Actual historical foot/worker render extraction: slow distance at 60/120/240 Hz, frozen anchor/pose through pause redraw and bounded resume, nonhistorical untouched PASS')
`)(assert,!!process.env.PAUSE_ONLY);
