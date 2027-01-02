const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const file=fs.existsSync(path.join(__dirname,'../index.html'))?path.join(__dirname,'../index.html'):'/tmp/para-recovery-v50/after.html',h=fs.readFileSync(file,'utf8');
assert(h.includes('if(paraArt){const r=paraRecoveryFrame(pose,p,age,now,idle,facing);(u.leader&&p.j===0?meghnadhFrame:infantryFrame)'));
assert(h.includes('if(p.j===pose.member&&age<1.1)')&&h.includes('const row=44+clamp(D(min(age,1.1-age)*17),0,7)'));
const a=h.indexOf('const PARA_ATLAS_WALK='),b=h.indexOf('// One tenth of a bearing',a);
const gait=h.slice(a,b),recovery=fs.readFileSync(path.join(__dirname,'para_recovery.js'),'utf8');
new Function('assert',`const SOLDIER=.65,TAU=Math.PI*2,D=Math.floor,max=Math.max,min=Math.min,clamp=(v,a,b)=>max(a,min(b,v));
 const faceStep=(from,to,limit)=>from+clamp(Math.atan2(Math.sin(to-from),Math.cos(to-from)),-limit,limit);
 `+gait+recovery+`
 const pose={hitX:12,hitY:20,bearing:4,step:.25},positions=[];
 let running=0,walk=0;
 for(let i=0;i<=65;i++){
  const age=i/60,rank={j:0,x:12+32*age,y:20},r=paraRecoveryFrame(pose,rank,age,age,.35,4);
  assert(r.row>=0&&r.row<52);positions.push(r);
  if(age<.62){assert.equal(r.x,12);assert.equal(r.y,20);assert(r.row>=44,'Fall art replaced')}
  else {assert(r.row<36,'Prone pose translated during recovery');if(r.row>=20)running++;else if(r.row>=4)walk++}
  assert.deepEqual(rank,{j:0,x:12+32*age,y:20})
 }
 assert(running>0&&walk>0,'No native walk→run recovery');
 const end=paraRecoveryFrame(pose,{j:0,x:12+32*1.1,y:20},1.1,1.1,.35,4);
 assert(Math.abs(end.x-(12+32*1.1))<1e-8&&end.y===20,'Visual member did not rejoin rank');
 const paused=JSON.stringify(end);assert.equal(JSON.stringify(paraRecoveryFrame(pose,{j:0,x:12+32*1.1,y:20},1.1,1.1,.35,4)),paused);
 const stationary={hitX:12,hitY:20,bearing:4,step:.7};
 for(let i=0;i<=66;i++){const age=i/60,r=paraRecoveryFrame(stationary,{j:2,x:12,y:20},age,age,.35,4);assert.equal(r.x,12);assert.equal(r.y,20);if(age>=.62)assert(r.row<4,'Stationary soldier ran in place')}
 console.log('Native Para recovery: anchored fall/rise, actual calibrated catch-up steps, original 1.1s end point, stable pause and stationary recovery, exact rank + leader draw hook PASS');
 `)(assert);
