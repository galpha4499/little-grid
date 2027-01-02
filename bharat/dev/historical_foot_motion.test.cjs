const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const filename=path.join(__dirname,'../index.html');
const h=fs.readFileSync(filename,'utf8');
function cut(a,b){const i=h.indexOf(a),j=h.indexOf(b,i);assert(i>=0&&j>i);return h.slice(i,j)}
const helpers=cut('const HIST_STRIDE=','function drawHistoricalMotion(');
const foot=cut('const HIST_FOOT_MOTION_KEYS=','function drawPast(');
new Function('assert',`
 const D=Math.floor,TAU=Math.PI*2,SOLDIER=.65,min=Math.min,max=Math.max,clamp=(x,a,b)=>max(a,min(b,x)),x={save(){},restore(){},beginPath(){},ellipse(){},fill(){},globalAlpha:1,fillStyle:''};
 const faceStep=(from,to,limit)=>from+clamp(Math.atan2(Math.sin(to-from),Math.cos(to-from)),-limit,limit);
 const PAST={sspear:{r:{idle:[0,2],walk:[2,8],attack:[10,6]}},sbow:{r:{idle:[0,2],walk:[2,8],attack:[10,6]}},uspear:{r:{idle:[0,2],walk:[2,8],attack:[10,4]}},ubow:{r:{idle:[0,2],walk:[2,8],attack:[10,4]}}};
 const formation=[[0,8],[-4.5,-1],[5,-2],[-8,-12],[9,-11]];
 const squadPositions=(u,a,b,line)=>formation.map(([dx,dy],j)=>({j,x:a+(Math.cos(line)*dx+Math.sin(line)*dy)*1.3*SOLDIER,y:b+.574*(Math.sin(line)*dx-Math.cos(line)*dy)*1.3*SOLDIER})).sort((p,q)=>p.y-q.y||p.j-q.j);
 const calls=[];const pastFrame=(...args)=>calls.push(args);
 `+helpers+foot+`
 const u={i:13,k:'sspear',s:0};const snapshot=JSON.stringify(u);
 drawHistoricalFootMotion(u,25,25,Math.PI/2,0,9);
 const init=calls.splice(0),positions=init.map(c=>c.slice(6,8));
 for(let i=1;i<=20;i++)drawHistoricalFootMotion(u,25,25,0,i/60,9);
 const stopped=calls.splice(0),end=stopped.slice(-5);
 assert.deepEqual(end.map(c=>c.slice(6,8)),positions,'Stationary target-facing change rotated formation');
 assert(end.every(c=>c[3]==='idle'),'Standing soldiers march in place');
 assert(end.some((c,i)=>c[5]!==init[i][5]),'Standing soldiers did not turn to new facing');
 // Move east and then north on the rendered plane, not simulation tick flags.
 let p=historicalFootMotion.get(u),oldPhase=p.members[0].phase;
 for(let i=21;i<=45;i++)drawHistoricalFootMotion(u,25+(i-20)*.25,25,Math.PI/2,i/60,9);
 assert(calls.some(c=>c[3]==='walk'));assert.notEqual(p.members[0].phase,oldPhase);
 let prev=p.members[0].phase;
 drawHistoricalFootMotion(u,31.25,25,Math.PI/2,.75,9);assert.equal(p.members[0].phase,prev,'Repeated timestamp advanced animation');
 // A halted unit can still finish all its original attack frames and stagger.
 for(let i=0;i<20;i++){
  const now=.8+i*.04,e=i*.04;calls.length=0;drawHistoricalFootMotion(u,31.25,25,0,now,e);
  const expected=[0,1,2,3,4].map(j=>e-j*.07).filter(v=>v>=0&&v<.6).map(v=>D(v/.6*6)).sort((a,b)=>a-b);
  assert.deepEqual(calls.filter(c=>c[3]==='attack').map(c=>c[4]).sort((a,b)=>a-b),expected,'Original attack timing changed');
 }
 // Distinct unit caches and no state written onto simulation unit objects.
 for(const k of ['sbow','uspear','ubow']){let v={i:19,k,s:1};calls.length=0;drawHistoricalFootMotion(v,0,0,0,0,9);drawHistoricalFootMotion(v,0,-.574,0,.1,9);assert(calls.slice(-5).every(c=>c[1]===k&&c[2]===1&&c[3]==='walk'))}
 assert.equal(JSON.stringify(u),snapshot);
 assert.equal(HIST_STRIDE.sspear,10);assert.equal(HIST_STRIDE.sbow,8.5);assert.equal(HIST_STRIDE.uhorse,14);
 console.log('Historical foot motion: stationary rank anchors, individual turns, projected travel, stable pause, original attack timing, four exact atlas keys and no unit mutation PASS');
 `)(assert);
