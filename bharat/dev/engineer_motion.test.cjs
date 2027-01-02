const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const src=fs.readFileSync(path.join(__dirname,'engineer_motion.js'),'utf8');
new Function('assert',`const TAU=Math.PI*2;`+src+`
 const u={i:31,s:0,k:'citizen'},snap=JSON.stringify(u),k=.6;
 assert(Math.abs(ENGINEER_CYCLE*k-9.6048)<1e-8);
 let p=engineerGait(u,0,0,0,k),initial=p.phase;
 // One eighth of a gait on the real atlas projection.
 p=engineerGait(u,0,-.574*ENGINEER_CYCLE*k/8,.1,k);
 assert(Math.abs(p.phase-(initial+.125)%1)<1e-8,'Incorrect projected footfall');
 assert(p.moving);
 let rows=[0,2,4].map(n=>engineerWalkRow(p,n,false));
 assert.equal(new Set(rows).size,3,'All engineers still walk in phase');
 assert(rows.every(r=>r>=4&&r<20));
 rows=[0,2,4].map(n=>engineerWalkRow(p,n,true));
 assert.equal(new Set(rows).size,3);assert(rows.every(r=>r>=4&&r<12));
 const phase=p.phase;engineerGait(u,0,-.574*ENGINEER_CYCLE*k/8,.1,k);assert.equal(p.phase,phase);
 p=engineerGait(u,p.x,p.y,.2,k);assert(!p.moving&&p.phase===phase);
 p=engineerGait(u,p.x+200,p.y,.3,k);assert(!p.moving&&p.phase===phase);
 for(let job=0;job<5;job++)for(let i=0;i<60;i++){
  let f=[0,2,4].map(n=>engineerWorkPhase(i/60,job,.27,n));
  assert.equal(new Set(f).size,3);assert(f.every(v=>v>=0&&v<10));
 }
 let f={yaw:0};assert.equal(engineerFacing(f),0);f.yaw=.55*TAU/16;assert.equal(engineerFacing(f),0);f.yaw=.65*TAU/16;assert.equal(engineerFacing(f),1);f.yaw=.45*TAU/16;assert.equal(engineerFacing(f),1);
 assert.equal(JSON.stringify(u),snap);
 console.log('Engineer source stride, projected travel, independent walk/work phases, compact/full row bounds, idle/repeated-time/teleport stability, facing hysteresis, no mutation PASS');
`)(assert);
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
assert(html.includes(src)&&html.includes('engineerArt?engineerGait(u,a,b,now,k):null')&&html.includes('engineerArt&&engineerMove.moving'),'Engineer render hook missing');
for(const m of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g))new Function(m[1]);
